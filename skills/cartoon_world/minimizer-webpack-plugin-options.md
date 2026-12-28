# minimizer-webpack-plugin — full option types and custom minify (detail)

Open this for exact TypeScript signatures, every `extractComments` form, or writing a custom `minify` function. Summary, defaults and the minimizer catalog are in `engine/node_modules/terser-webpack-plugin/README.md` (installed package `terser-webpack-plugin` 5.6.1).

All snippets below are the object passed to `new MinimizerPlugin({ ... })` inside `optimization: { minimize: true, minimizer: [ ... ] }`, with `const MinimizerPlugin = require("minimizer-webpack-plugin");`.

## `test` / `include` / `exclude`

```ts
type test = string | RegExp | (string | RegExp)[];
type include = string | RegExp | (string | RegExp)[];
type exclude = string | RegExp | (string | RegExp)[];
```

Defaults and the contradictory statements of the `test` default are in the README's Options section.

```js
{ test: /\.js(\?.*)?$/i }
{ include: /\/includes/ }
{ exclude: /\/excludes/ }
```

## `parallel`

```ts
type parallel = boolean | number; // default true
```

A number sets the concurrent runs explicitly, e.g. `{ parallel: 4 }` — needed on Circle CI and similar environments that do not report the real CPU count, to avoid `Error: Call retries were exceeded` (webpack/minimizer-webpack-plugin issues #143 and #202).

## `minify`

```ts
type minifyFn = (
  input: Record<string, string>,
  sourceMap: import("@jridgewell/trace-mapping").SourceMapInput | undefined,
  minifyOptions: {
    module?: boolean | undefined;
    ecma?: import("terser").ECMA | undefined;
  },
  extractComments:
    | boolean
    | "all"
    | "some"
    | RegExp
    | ((
        astNode: any,
        comment: {
          value: string;
          type: "comment1" | "comment2" | "comment3" | "comment4";
          pos: number;
          line: number;
          col: number;
        },
      ) => boolean)
    | {
        condition?:
          | boolean
          | "all"
          | "some"
          | RegExp
          | ((
              astNode: any,
              comment: {
                value: string;
                type: "comment1" | "comment2" | "comment3" | "comment4";
                pos: number;
                line: number;
                col: number;
              },
            ) => boolean)
          | undefined;
        filename?: string | ((fileData: any) => string) | undefined;
        banner?:
          | string
          | boolean
          | ((commentsFile: string) => string)
          | undefined;
      }
    | undefined,
) => Promise<{
  code: string;
  map?: import("@jridgewell/trace-mapping").SourceMapInput | undefined;
  errors?: (string | Error)[] | undefined;
  warnings?: (string | Error)[] | undefined;
  extractedComments?: string[] | undefined;
}>;

type minify = minifyFn | minifyFn[];
```

Default: `MinimizerPlugin.terserMinify`. Overriding it is useful for unpublished versions or forks. **Always use `require` inside the `minify` function when the `parallel` option is enabled.**

### Custom function

The function may be async. The third argument carries the plugin's `minimizerOptions` (e.g. `minimizerOptions.myCustomOption`).

```js
const minify = (input, sourceMap, minimizerOptions, extractsComments) => {
  const { map, code } = require("uglify-module") // Or require('./path/to/uglify-module')
    .minify(input, {
      /* Your options for minification */
    });

  return { map, code, warnings: [], errors: [], extractedComments: [] };
};

// Used to regenerate `fullhash`/`chunkhash` between different implementation.
// Example: you fix a bug in custom minimizer/custom function, but unfortunately
// webpack doesn't know about it, so you will get the same fullhash/chunkhash.
// To avoid this you can provide version of your custom minimizer.
// You don't need it if you use only `contenthash`.
minify.getMinimizerVersion = () => {
  let packageJson;

  try {
    packageJson = require("uglify-module/package.json");
  } catch (error) {
    // Ignore
  }

  return packageJson && packageJson.version;
};

// Restrict the minimizer to the assets it can actually handle. The plugin
// skips assets for which `filter` returns `false` and (when an array of
// minimizers is used) dispatches each asset only to the minimizers that
// accept it. Returning `undefined` is treated as accept.
minify.filter = (name) => /\.[cm]?js(\?.*)?$/i.test(name);
```

Used as `{ minimizerOptions: { myCustomOption: true }, minify }`.

A shorter custom-minify example wrapping `uglify-js` directly:

```js
{
  minify: (file, sourceMap) => {
    // https://github.com/mishoo/UglifyJS2#minify-options
    const uglifyJsOptions = {
      /* your `uglify-js` package options */
    };

    if (sourceMap) {
      uglifyJsOptions.sourceMap = {
        content: sourceMap,
      };
    }

    return require("uglify-js").minify(file, uglifyJsOptions);
  },
}
```

### Array of minimizers

One instance can handle JS, CSS, HTML and JSON together — widen `test` (which still defaults to JS only) so non-JS assets reach the dispatcher:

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

Warnings, errors and extracted comments from all running minimizers are merged. Index-paired `minimizerOptions`:

```js
{
  minify: [MinimizerPlugin.terserMinify, MinimizerPlugin.swcMinify],
  minimizerOptions: [
    { mangle: false }, // for terserMinify
    {}, // for swcMinify
  ],
}
```

## `minimizerOptions`

```ts
interface minimizerOptions {
  compress?: boolean | CompressOptions;
  ecma?: ECMA;
  enclose?: boolean | string;
  ie8?: boolean;
  keep_classnames?: boolean | RegExp;
  keep_fnames?: boolean | RegExp;
  mangle?: boolean | MangleOptions;
  module?: boolean;
  nameCache?: object;
  format?: FormatOptions;
  /** @deprecated */
  output?: FormatOptions;
  parse?: ParseOptions;
  safari10?: boolean;
  sourceMap?: boolean | SourceMapOptions;
  toplevel?: boolean;
}

type options = minimizerOptions | minimizerOptions[];
```

Terser's own defaults and option meanings: https://github.com/terser/terser#minify-options. Prefer `minimizerOptions` over the deprecated `terserOptions` alias in new code.

Example showing the usual values:

```js
{
  minimizerOptions: {
    ecma: undefined,
    parse: {},
    compress: {},
    mangle: true, // Note `mangle.properties` is `false` by default.
    module: false,
    // Deprecated
    output: null,
    format: null,
    toplevel: false,
    nameCache: null,
    ie8: false,
    keep_classnames: undefined,
    keep_fnames: false,
    safari10: false,
  },
}
```

## `extractComments`

```ts
type extractComments =
  | boolean
  | string
  | RegExp
  | ((
      astNode: any,
      comment: {
        value: string;
        type: "comment1" | "comment2" | "comment3" | "comment4";
        pos: number;
        line: number;
        col: number;
      },
    ) => boolean)
  | {
      condition?:
        | boolean
        | "all"
        | "some"
        | RegExp
        | ((
            astNode: any,
            comment: {
              value: string;
              type: "comment1" | "comment2" | "comment3" | "comment4";
              pos: number;
              line: number;
              col: number;
            },
          ) => boolean)
        | undefined;
      filename?: string | ((fileData: any) => string) | undefined;
      banner?:
        | string
        | boolean
        | ((commentsFile: string) => string)
        | undefined;
    };
```

`minimizerOptions.format.comments` can preserve comments (e.g. annotations) in the output while others are extracted, or even preserve comments that have already been extracted.

Forms:

- `boolean` — enable/disable extracting: `{ extractComments: true }`.
- `string` — `"all"`, or `"some"` for the `/^\**!|@preserve|@license|@cc_on/i` condition: `{ extractComments: "all" }`.
- `RegExp` — comments matching it are extracted: `{ extractComments: /@extract/i }`.
- `function` — `(astNode, comment) => /@extract/i.test(comment.value)`.
- `object` — customize `condition`, `filename` and `banner`:

```js
{
  extractComments: {
    condition: /^\**!|@preserve|@license|@cc_on/i,
    filename: (fileData) =>
      // The "fileData" argument contains object with "filename", "basename", "query" and "hash"
      `${fileData.filename}.LICENSE.txt${fileData.query}`,
    banner: (licenseFile) =>
      `License information can be found in ${licenseFile}`,
  },
}
```

### `condition`

```ts
type condition =
  | boolean
  | "all"
  | "some"
  | RegExp
  | ((
      astNode: any,
      comment: {
        value: string;
        type: "comment1" | "comment2" | "comment3" | "comment4";
        pos: number;
        line: number;
        col: number;
      },
    ) => boolean)
  | undefined;
```

Determines which comments are extracted, e.g. `condition: "some"` in the object form above.

### `filename`

```ts
type filename = string | ((fileData: any) => string) | undefined;
```

Default: `[file].LICENSE.txt[query]` — appends `.LICENSE.txt` to the original filename. Placeholders: `[file]`, `[query]` and `[filebase]` (`[base]` for webpack 5). A plain string is also accepted, e.g. `filename: "extracted-comments.js"`. The `.txt` extension is highly recommended: `.js`/`.cjs`/`.mjs` may conflict with existing assets and lead to broken code.

### `banner`

```ts
type banner = string | boolean | ((commentsFile: string) => string) | undefined;
```

Default: `/*! For license information please see ${commentsFile} */`. The banner points to the extracted file and is added, wrapped in a comment, at the top of the original file. `false` means no banner; a string is used as-is; a function is called with the filename where the extracted comments were stored, e.g. `banner: (commentsFile) => \`My custom banner about license information ${commentsFile}\`` with `condition: true`.
