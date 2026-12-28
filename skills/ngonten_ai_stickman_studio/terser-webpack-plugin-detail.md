# minimizer-webpack-plugin — detail

Upstream: https://github.com/webpack/minimizer-webpack-plugin · npm: https://npmjs.com/package/minimizer-webpack-plugin

## `minify` function signature

```ts
type minifyFn = (
  input: Record<string, string>,
  sourceMap: import("@jridgewell/trace-mapping").SourceMapInput | undefined,
  minifyOptions: { module?: boolean; ecma?: import("terser").ECMA },
  extractComments:
    | boolean | "all" | "some" | RegExp
    | ((astNode: any, comment: { value: string; type: "comment1"|"comment2"|"comment3"|"comment4"; pos: number; line: number; col: number }) => boolean)
    | { condition?: boolean | "all" | "some" | RegExp | ((astNode: any, comment: { value: string; type: "comment1"|"comment2"|"comment3"|"comment4"; pos: number; line: number; col: number }) => boolean);
        filename?: string | ((fileData: any) => string);
        banner?: string | boolean | ((commentsFile: string) => string) }
    | undefined,
) => Promise<{
  code: string;
  map?: import("@jridgewell/trace-mapping").SourceMapInput;
  errors?: (string | Error)[];
  warnings?: (string | Error)[];
  extractedComments?: string[];
}>;
type minify = minifyFn | minifyFn[];
```

Custom function notes:

- The third argument carries `minimizerOptions` (e.g. `minimizerOptions.myCustomOption`).
- Return `{ map, code, warnings: [], errors: [], extractedComments: [] }`.
- `minify.getMinimizerVersion = () => packageJson?.version` regenerates `fullhash`/`chunkhash` when a custom minimizer changes; not needed with only `contenthash`.
- `minify.filter = (name) => /\.[cm]?js(\?.*)?$/i.test(name)` restricts which assets it handles.
- Simple custom example (uglify-js): `minify: (file, sourceMap) => { const opts = {}; if (sourceMap) opts.sourceMap = { content: sourceMap }; return require("uglify-js").minify(file, opts); }`

Array example (chain + index-paired options):

```js
new MinimizerPlugin({
  minify: [MinimizerPlugin.terserMinify, MinimizerPlugin.swcMinify],
  minimizerOptions: [{ mangle: false }, {}],
});
```

Single instance, multiple asset types (built-ins ship extension filters; widen `test`):

```js
new MinimizerPlugin({
  test: /\.(?:[cm]?js|css|html?|json)(\?.*)?$/i,
  minify: [
    MinimizerPlugin.terserMinify,
    MinimizerPlugin.cssnanoMinify,
    MinimizerPlugin.htmlMinifierTerser,
    MinimizerPlugin.jsonMinify,
  ],
});
```

## `minimizerOptions` (Terser shape)

```ts
interface minimizerOptions {
  compress?: boolean | CompressOptions;
  ecma?: ECMA;
  enclose?: boolean | string;
  ie8?: boolean;
  keep_classnames?: boolean | RegExp;
  keep_fnames?: boolean | RegExp;
  mangle?: boolean | MangleOptions; // mangle.properties is false by default
  module?: boolean;
  nameCache?: object;
  format?: FormatOptions;
  /** @deprecated */ output?: FormatOptions;
  parse?: ParseOptions;
  safari10?: boolean;
  sourceMap?: boolean | SourceMapOptions;
  toplevel?: boolean;
}
type options = minimizerOptions | minimizerOptions[];
```

Defaults are Terser's: https://github.com/terser/terser#minify-options. Example values shown upstream: `ecma: undefined, parse: {}, compress: {}, mangle: true, module: false, output: null, format: null, toplevel: false, nameCache: null, ie8: false, keep_classnames: undefined, keep_fnames: false, safari10: false`.

## `extractComments` forms

Background: https://github.com/webpack/webpack/commit/71933e979e51c533b432658d5e37917f9e71595a

- `true`/`false`: enable/disable. `"all"` extracts all; `"some"` uses the default RegExp. A RegExp or `(astNode, comment) => /@extract/i.test(comment.value)` extracts matches.
- Object: `condition` as above; `filename` string or `(fileData) => \`${fileData.filename}.LICENSE.txt${fileData.query}\`` (fileData has `filename`, `basename`, `query`, `hash`), default `[file].LICENSE.txt[query]`, placeholders `[file]`, `[query]`, `[filebase]` (`[base]` for webpack 5) — strongly prefer `.txt`; `.js`/`.cjs`/`.mjs` can conflict with existing assets and break code. `banner` false/string/`(commentsFile) => string`, default `/*! For license information please see ${commentsFile} */`, wrapped in a comment.
- `minimizerOptions.format.comments` controls preservation independently, so some comments can be preserved while others are extracted (even already-extracted ones).
- Preserve legal + keep `@license`: `minimizerOptions: { format: { comments: /@license/i } }, extractComments: true`.
- No comments at all: `minimizerOptions: { format: { comments: false } }, extractComments: false`.

## Per-minimizer examples

All sit inside `optimization: { minimize: true, minimizer: [ ... ] }`.

- uglify-js: `{ minify: MinimizerPlugin.uglifyJsMinify, minimizerOptions: {} }` — options https://github.com/mishoo/UglifyJS#minify-options
- swc: `{ minify: MinimizerPlugin.swcMinify, minimizerOptions: {} }` — options https://swc.rs/docs/config-js-minify. `extractComments` needs `@swc/core >= 1.15.30` and only serializable conditions: booleans, `"some"`, `"all"`, string patterns, RegExp without flags, or object conditions resolving to those. Function conditions and flagged RegExps are unsupported.
- esbuild JS: `{ minify: MinimizerPlugin.esbuildMinify, minimizerOptions: {} }` — options https://esbuild.github.io/api/#minify. `extractComments` unsupported; all legal comments preserved. `minify: true` is the default and overrides other `minify*` options; to disable identifier minification use `minimizerOptions: { minify: false, minifyWhitespace: true, minifyIdentifiers: false, minifySyntax: true }`.
- JSON: `["...", new MinimizerPlugin({ test: /\.json$/, minify: MinimizerPlugin.jsonMinify, minimizerOptions: {} })]` — supports `space` and `replacer`; JSON assets typically come from copy-webpack-plugin or asset modules.
- HTML (assets from copy-webpack-plugin, html-webpack-plugin, or asset modules; `test: /\.html(\?.*)?$/i` unless noted):
  - `htmlMinifierTerser` with e.g. `{ collapseWhitespace: true, removeComments: true }` — options https://github.com/terser/html-minifier-terser#options-quick-reference. Whitespace: always collapses multiples to a single space, never removes entirely.
  - `swcMinifyHtml` for full documents (doctype + html/head/body); `swcMinifyHtmlFragment` (`test: /\.template\.html$/i`) for fragments such as `<template>` content or partial HTML strings injected into another document. The difference is error reporting of invalid/broken syntax at build time. Options https://github.com/swc-project/bindings/blob/main/packages/html/index.ts. Whitespace removed/collapsed only in safe places (around html/body, inside head, between meta/script/link).
  - `minifyHtmlNode` — options https://github.com/wilsonzlin/minify-html#minification, whitespace https://github.com/wilsonzlin/minify-html#whitespace.
- CSS (assets from mini-css-extract-plugin or asset modules; `test: /\.css(\?.*)?$/i`):
  - `cssnanoMinify` with e.g. `{ preset: "default" }` — https://cssnano.github.io/cssnano/docs/config-file/
  - `cssoMinify` — https://github.com/css/csso#minifysource-options
  - `cleanCssMinify` — https://github.com/clean-css/clean-css#constructor-options
  - `esbuildMinifyCss` — https://esbuild.github.io/api/#transform-api
  - `lightningCssMinify` — https://lightningcss.dev/transpilation.html
  - `swcMinifyCss` — https://github.com/swc-project/bindings/blob/main/packages/css/index.ts

## TypeScript generics

`new MinimizerPlugin<OptionsType>({ minify, minimizerOptions })` with option types imported per minimizer:

```ts
import { type JsMinifyOptions as SwcOptions } from "@swc/core";
import { type MinifyOptions as SwcCssOptions } from "@swc/css";
import { type FragmentOptions as SwcHtmlFragmentOptions, type Options as SwcHtmlOptions } from "@swc/html";
import { type OptionsOutput as CleanCssOptions } from "clean-css";
import { type Options as CssnanoOptions } from "cssnano";
import { type CompressOptions as CssoOptions } from "csso";
import { type TransformOptions as EsbuildOptions } from "esbuild";
import { type Options as HtmlMinifierTerserOptions } from "html-minifier-terser";
import { type TransformOptions as LightningCssOptions } from "lightningcss";
import { type MinifyOptions as TerserOptions } from "terser";
import { type MinifyOptions as UglifyJSOptions } from "uglify-js";
```

Pairings: SwcOptions→swcMinify, UglifyJSOptions→uglifyJsMinify, EsbuildOptions→esbuildMinify and esbuildMinifyCss, TerserOptions→terserMinify, HtmlMinifierTerserOptions→htmlMinifierTerser, SwcHtmlOptions→swcMinifyHtml, SwcHtmlFragmentOptions→swcMinifyHtmlFragment (`test: /\.template\.html$/i`), CssnanoOptions→cssnanoMinify, CssoOptions→cssoMinify, CleanCssOptions→cleanCssMinify, LightningCssOptions→lightningCssMinify, SwcCssOptions→swcMinifyCss. With default Terser, plain `new MinimizerPlugin({ minimizerOptions: { compress: true } })` also works.
