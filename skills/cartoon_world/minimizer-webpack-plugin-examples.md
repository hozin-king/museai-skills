# minimizer-webpack-plugin — per-minimizer examples and TypeScript (detail)

Open this for a worked config for a specific minimizer, HTML whitespace differences, or the TypeScript option types. Summary, defaults and the minimizer catalog (including which optional peer dependency to install) are in `engine/node_modules/terser-webpack-plugin/README.md` (installed package `terser-webpack-plugin` 5.6.1).

In the `minimizer` array, `"..."` keeps webpack's default Terser plugin for JS files alongside the extra instance. Multiple `MinimizerPlugin` instances can be stacked to compress different file types with different `minify` functions in the same build (e.g. JS with `terserMinify`, HTML with `htmlMinifierTerser`, JSON with `jsonMinify`).

## Preserve or remove comments

Extract all legal comments (`/^\**!|@preserve|@license|@cc_on/i`) and preserve `/@license/i` comments in the output:

```js
new MinimizerPlugin({
  minimizerOptions: { format: { comments: /@license/i } },
  extractComments: true,
});
```

Build with no comments at all:

```js
new MinimizerPlugin({
  minimizerOptions: { format: { comments: false } },
  extractComments: false,
});
```

## JavaScript minimizers

`minimizerOptions` is passed through to the chosen minimizer in each case.

### `uglify-js`

UglifyJS is a JavaScript parser, minifier, compressor and beautifier toolkit. Options: https://github.com/mishoo/UglifyJS#minify-options

```js
new MinimizerPlugin({
  minify: MinimizerPlugin.uglifyJsMinify,
  minimizerOptions: {},
});
```

### `swc`

swc is a super-fast compiler written in Rust, producing widely supported JavaScript from modern standards and TypeScript. Options: https://swc.rs/docs/config-js-minify

`extractComments` is supported with `@swc/core >= 1.15.30`, and only serializable extract conditions: booleans, `"some"`, `"all"`, string patterns, `RegExp` values without flags, or object conditions that resolve to those forms. Function conditions and flagged regular expressions are not supported.

```js
new MinimizerPlugin({
  minify: MinimizerPlugin.swcMinify,
  minimizerOptions: {},
});
```

### `esbuild`

esbuild is an extremely fast JavaScript bundler and minifier. Options: https://esbuild.github.io/api/#minify

`extractComments` is not supported, and all legal comments (copyright, licenses etc.) are preserved. The `minify` option is `true` by default and overrides the other `minify*` options, so to disable e.g. `minifyIdentifiers` use `minimizerOptions: { minify: false, minifyWhitespace: true, minifyIdentifiers: false, minifySyntax: true }`.

```js
new MinimizerPlugin({
  minify: MinimizerPlugin.esbuildMinify,
  minimizerOptions: {},
});
```

## JSON

JSON assets can come from copy-webpack-plugin or webpack asset modules; `space` and `replacer` go in `minimizerOptions`.

```js
minimizer: [
  "...",
  new MinimizerPlugin({
    test: /\.json$/,
    minify: MinimizerPlugin.jsonMinify,
    minimizerOptions: {},
  }),
];
```

## HTML

Set `test` to match the HTML files. HTML assets typically come from copy-webpack-plugin, html-webpack-plugin, or webpack asset modules.

Whitespace handling differs between tools (defaults):

- `@swc/html` — removes/collapses whitespace only in safe places (around `html`/`body`, inside `<head>`, between `<meta>`/`<script>`/`<link>` etc.).
- `html-minifier-terser` — always collapses multiple whitespaces to a single space (never removes entirely); configurable via its options.
- `@minify-html/node` — see https://github.com/wilsonzlin/minify-html#whitespace

### `html-minifier-terser`

Options: https://github.com/terser/html-minifier-terser#options-quick-reference

```js
new MinimizerPlugin({
  test: /\.html(\?.*)?$/i,
  minify: MinimizerPlugin.htmlMinifierTerser,
  minimizerOptions: {
    collapseWhitespace: true,
    removeComments: true,
  },
});
```

### `@swc/html` — documents and fragments

`swcMinifyHtml` is for complete HTML documents (doctype plus `<html>`/`<head>`/`<body>`); `swcMinifyHtmlFragment` is for partial HTML, e.g. content of `<template></template>` tags or HTML strings injected into another document. The difference between them is the error reporting — invalid or broken syntax is reported at build time. Options: https://github.com/swc-project/bindings/blob/main/packages/html/index.ts

```js
new MinimizerPlugin({
  test: /\.html(\?.*)?$/i,
  minify: MinimizerPlugin.swcMinifyHtml,
  minimizerOptions: {},
});

new MinimizerPlugin({
  test: /\.template\.html$/i,
  minify: MinimizerPlugin.swcMinifyHtmlFragment,
  minimizerOptions: {},
});
```

### `@minify-html/node`

Options: https://github.com/wilsonzlin/minify-html#minification

```js
new MinimizerPlugin({
  test: /\.html(\?.*)?$/i,
  minify: MinimizerPlugin.minifyHtmlNode,
  minimizerOptions: {},
});
```

## CSS

Set `test` to match the CSS files. CSS assets typically come from mini-css-extract-plugin or webpack asset modules. Each instance below goes in the `minimizer` array after `"..."`.

### `cssnano`

Runs as a PostCSS plugin. Options: https://cssnano.github.io/cssnano/docs/config-file/

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.cssnanoMinify,
  minimizerOptions: { preset: "default" },
});
```

### `csso`

Options: https://github.com/css/csso#minifysource-options

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.cssoMinify,
  minimizerOptions: {},
});
```

### `clean-css`

Options: https://github.com/clean-css/clean-css#constructor-options

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.cleanCssMinify,
  minimizerOptions: {},
});
```

### `esbuild` (CSS)

Options: https://esbuild.github.io/api/#transform-api

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.esbuildMinifyCss,
  minimizerOptions: {},
});
```

### `lightningcss`

Options: https://lightningcss.dev/transpilation.html

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.lightningCssMinify,
  minimizerOptions: {},
});
```

### `@swc/css`

Options: https://github.com/swc-project/bindings/blob/main/packages/css/index.ts

```js
new MinimizerPlugin({
  test: /\.css(\?.*)?$/i,
  minify: MinimizerPlugin.swcMinifyCss,
  minimizerOptions: {},
});
```

## TypeScript

With the default Terser minify function no type argument is needed:

```ts
new MinimizerPlugin({
  minimizerOptions: { compress: true },
});
```

With built-in minify functions, pass the minimizer's options type as the generic:

```ts
import { type JsMinifyOptions as SwcOptions } from "@swc/core";
import { type MinifyOptions as SwcCssOptions } from "@swc/css";
import {
  type FragmentOptions as SwcHtmlFragmentOptions,
  type Options as SwcHtmlOptions,
} from "@swc/html";
import { type OptionsOutput as CleanCssOptions } from "clean-css";
import { type Options as CssnanoOptions } from "cssnano";
import { type CompressOptions as CssoOptions } from "csso";
import { type TransformOptions as EsbuildOptions } from "esbuild";
import { type Options as HtmlMinifierTerserOptions } from "html-minifier-terser";
import { type TransformOptions as LightningCssOptions } from "lightningcss";
import { type MinifyOptions as TerserOptions } from "terser";
import { type MinifyOptions as UglifyJSOptions } from "uglify-js";
```

Pairings (each with `minimizerOptions: { /* that minimizer's options */ }`):

- `MinimizerPlugin<SwcOptions>` — `minify: MinimizerPlugin.swcMinify`
- `MinimizerPlugin<UglifyJSOptions>` — `minify: MinimizerPlugin.uglifyJsMinify`
- `MinimizerPlugin<EsbuildOptions>` — `minify: MinimizerPlugin.esbuildMinify`, and again with `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.esbuildMinifyCss` (CSS loader)
- `MinimizerPlugin<TerserOptions>` — `minify: MinimizerPlugin.terserMinify` (alternative to the untyped default)
- `MinimizerPlugin<HtmlMinifierTerserOptions>` — `test: /\.html(\?.*)?$/i`, `minify: MinimizerPlugin.htmlMinifierTerser`
- `MinimizerPlugin<SwcHtmlOptions>` — `test: /\.html(\?.*)?$/i`, `minify: MinimizerPlugin.swcMinifyHtml`
- `MinimizerPlugin<SwcHtmlFragmentOptions>` — `test: /\.template\.html$/i`, `minify: MinimizerPlugin.swcMinifyHtmlFragment`
- `MinimizerPlugin<CssnanoOptions>` — `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.cssnanoMinify`
- `MinimizerPlugin<CssoOptions>` — `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.cssoMinify`
- `MinimizerPlugin<CleanCssOptions>` — `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.cleanCssMinify`
- `MinimizerPlugin<LightningCssOptions>` — `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.lightningCssMinify`
- `MinimizerPlugin<SwcCssOptions>` — `test: /\.css(\?.*)?$/i`, `minify: MinimizerPlugin.swcMinifyCss`
