# css-loader — CSS Modules / ICSS detail

Detail for `code/node_modules/css-loader/README.md` (css-loader 7.1.4, upstream https://github.com/webpack/css-loader). Open when configuring `modules` beyond the defaults in the main README.

## Scope

- `local` mode: selectors are local by default; mark globals with `:global`.
- `global` mode: selectors are global by default; mark locals with `:local`.
- `pure` mode: every selector must contain at least one local class or ID.
- `icss` mode: only the low-level Interoperable CSS `:import` / `:export` dependencies are compiled; no class/ID scoping or `@value`. ICSS underpins CSS Modules.

`:local(.className)` declares a local class; bare `:local` switches local mode on for that selector. `:global(.className)` and bare `:global` do the same for global. The loader replaces local selectors with unique scoped identifiers and exports them as locals:

```css
:local(.className) { background: red; }
:local .className .subClass :global(.global-class-name) { color: blue; }
```
```js
exports.locals = { className: "_23_aKvs-b8bW2Vg3fwHozO", subClass: "_13LGdX8RMStbBE9w-t0gZ1" };
```

CamelCase local names are recommended (easier JS imports). `:local(#someId)` works but classes are preferred over IDs.

## Composing and importing

```css
:local(.className) { background: red; color: yellow; }
:local(.subClass) { composes: className; background: blue; }
```
`composes` does not change the emitted CSS; the exported `subClass` value contains both generated class names.

Import from other files (include the file extension — any extension is possible):

```css
:local(.continueButton) { composes: button from "library/button.css"; background: red; }
:local(.nameEdit) { composes: edit highlight from "./edit.css"; background: red; }
```
Multiple sources: one comma-separated `composes:` or several `composes:` rules, mixing imported and same-module classes.

## Values

`@value` defines reusable values. Recommended prefixes: `v-` values, `s-` selectors, `m-` media queries.

```css
@value v-primary: #BF4040;
@value s-black: black-selector;
@value m-large: (min-width: 960px);
.header { color: v-primary; padding: 0 10px; }
.s-black { color: black; }
@media m-large { .header { padding: 0 20px; } }
```

## `modules` sub-options

All are set inside `options: { modules: { ... } }` on the css-loader rule.

- `auto`: `boolean | RegExp | (resourcePath, resourceQuery, resourceFragment) => boolean`, default `undefined` (modules for all files). `true`: `local` for `/\.module(s)?\.\w+$/i`, `icss` for `/\.icss\.\w+$/i`. `false`: none. RegExp/function: enable where the filename (or query/fragment) matches, e.g. `auto: /\.custom-module\.\w+$/i` or `auto: (p) => p.endsWith(".custom-module.css")`.
- `mode`: `"local" | "global" | "pure" | "icss" | (resourcePath, resourceQuery, resourceFragment) => mode`, default `"local"`. Function form can pick per file, e.g. `pure` for `pure.css`, `global` for `global.css`, else `local`.
- `localIdentName`: string, default `'[hash:base64]'`. Template strings: `[name]` basename, `[folder]` folder relative to `compiler.context`/`localIdentContext`, `[path]` path relative to same, `[file]` filename+path, `[ext]` extension with dot, `[hash]`, `[<hashFunction>:hash:<hashDigest>:<hashDigestLength>]`, `[local]` original class. Recommended: `'[path][name]__[local]'` development, `'[hash:base64]'` production. Reserved/control characters (`<>:"/\|?*`, except inside `[local]`) become `-`. Hash inputs: salt, function, digest, digest length, context, resource path, export name. See webpack docs for template strings and `output.hash*`.
- `localIdentContext`: string, default `compiler.context`; redefines the base for local ident names, e.g. `path.resolve(__dirname, "src")`.
- `localIdentHashSalt`: string, default `undefined`; custom salt for more unique classes.
- `localIdentHashFunction`: string, default `md4`.
- `localIdentHashDigest`: string, default `hex` (e.g. `"base64"`).
- `localIdentHashDigestLength`: number, default `20`.
- `hashStrategy`: `'resource-path-and-local-name'` (default; path + local name hashed, every identifier gets its own digest) or `'minimal-subset'` (omits identifier names from hashing when possible, better GZIP/Brotli).
- `localIdentRegExp`: `string | RegExp`, default `undefined`, e.g. `/page-(.*)\.css/i`.
- `getLocalIdent`: `(context, localIdentName, localName, options) => string`, default `undefined` (built-in generator). Returning `null`/`undefined` falls back to the built-in generator.
- `namedExport`: boolean, default follows `esModule` (`true` if `esModule: true`, else `false`). Enables ES named exports for locals. A `.default` class is renamed `_default` (reserved word), so read it as `styles["_default"]`. With `exportLocalsConvention: "as-is"`, `.foo-baz` is `styles["foo-baz"]`; with `"camel-case-only"` it is `styles.fooBaz`.
- `exportGlobals`: boolean, default `false`; also export global class/ID names so they can be used as local names.
- `exportLocalsConvention`: `"as-is" | "camel-case" | "camel-case-only" | "dashes" | "dashes-only" | (name) => string | string[]`. Default: `"as-is"` when `namedExport` is true, else `"camel-case-only"`. `camel-case`/`dashes` keep the original name in locals; the `-only` variants remove it. `dashes` camelCases only dashes. Function form can rename arbitrarily, e.g. `name.replace(/-/g, "_")`, or return an array of aliases (underscored + dashes-camelCased). Note: with named export off, locals are camelCased by default; non-identifier selectors may break module implementations if you change this back.
- `exportOnlyLocals`: boolean, default `false`. Exports only the identifier mappings, embeds no CSS. For pre-rendering/SSR; with `mini-css-extract-plugin`, use it in the pre-rendering bundle instead of `style-loader!css-loader`.
- `getJSON`: `({ resourcePath, imports, exports, replacements }) => void | Promise<void>`, default `undefined`. Callback to output the CSS Modules mapping JSON. `resourcePath` is the absolute source path; `imports` lists all imports (not only CSS Modules ones) with `type`, `importName`, `url`, `icss`, `index`; `exports` is `[{ name, value }]`; `replacements` links imports to exports via `replacementName`/`importName`/`localName`. The full upstream example caches canonical mappings, adds `___REPLACEMENT[<path>][<local>]___` stand-ins for composed values, resolves them recursively in a custom webpack plugin on `compiler.hooks.emit`, and writes a consolidated `output.css.json` keyed by path relative to `compiler.context`, e.g. `{ "foo/bar/baz.module.css": { "main": "D2Oy" } }`.
