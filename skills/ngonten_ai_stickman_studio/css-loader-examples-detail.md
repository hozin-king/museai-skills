# css-loader — configuration examples detail

Detail for `code/node_modules/css-loader/README.md` (css-loader 7.1.4, upstream https://github.com/webpack/css-loader). Open when wiring webpack rules beyond the basic setup in the main README.

## Recommended: extract in production, inject in development

Production: extract CSS to separate files with `mini-css-extract-plugin` so CSS/JS load in parallel. Development (including `webpack-dev-server`): `style-loader` injects `<style>` tags and is faster. Never use both together. `extract-css-chunks-webpack-plugin` is an alternative extractor with HMR in dev.

```js
const MiniCssExtractPlugin = require("mini-css-extract-plugin");
const devMode = process.env.NODE_ENV !== "production";
module.exports = {
  module: { rules: [{
    // If experiments.css / experiments.futureDefaults is on, add: type: "javascript/auto",
    test: /\.(sa|sc|c)ss$/i,
    use: [devMode ? "style-loader" : MiniCssExtractPlugin.loader,
          "css-loader", "postcss-loader", "sass-loader"],
  }]},
  plugins: [].concat(devMode ? [] : [new MiniCssExtractPlugin()]),
};
```

## Assets (webpack 5)

Embed small images/fonts as Data URLs, copy larger ones out, via asset modules:

```js
module.exports = { module: { rules: [
  { test: /\.css$/i, use: ["style-loader", "css-loader"] },
  { test: /\.(png|jpe?g|gif|svg|eot|ttf|woff|woff2)$/i, type: "asset" },
]}};
```

## Pure CSS + CSS Modules + PostCSS

`importLoaders: 1` runs `postcss-loader` on each CSS `@import` and CSS Modules/ICSS import (sass-loader already compiles non-CSS `@import`s into one file; use `2` to run both sass and postcss per import). Less: swap `sass-loader` for `less-loader` and adjust the test regex.

```js
{ test: /\.((c|sa|sc)ss)$/i, use: [
  "style-loader",
  { loader: "css-loader", options: { importLoaders: 1 } },
  { loader: "postcss-loader", options: { plugins: () => [postcssPresetEnv({ stage: 0 })] } },
  "sass-loader",
]}
```
Plus the asset rule above. `importLoaders` may change if webpack gains loader matching by origin.

## Disable handling with `/* webpackIgnore: true */`

Works per `@import` rule, per declaration (all its `url()`s), or per single `url()`/`image-set()` entry:

```css
/* webpackIgnore: true */
@import url(./basic.css);
@import /* webpackIgnore: true */ url(./imported.css);
.class {
  /* webpackIgnore: true */
  background: url("./url/img.png"), url("./url/img.png"); /* both ignored */
}
.class {
  background: /* webpackIgnore: true */ url("./url/img.png"), url("./url/img.png"); /* first only */
}
```

## Resolve an unresolved URL with an alias

```css
.class { background: url(/assets/unresolved/img.png); }
```
```js
module.exports = {
  module: { rules: [{ test: /\.css$/i, use: ["style-loader", "css-loader"] }] },
  resolve: { alias: {
    "/assets/unresolved/img.png": path.resolve(__dirname, "assets/real-path-to-img/img.png"),
  }},
};
```

## Named exports with custom names

```js
{ test: /\.css$/i, loader: "css-loader", options: { modules: {
  namedExport: true,
  exportLocalsConvention: (name) => name.replace(/-/g, "_"),
}}}
```

## Separating ICSS-only from CSS Modules

Reference setup (ICSS on all files was the pre-v4 default): non-module `.scss` files get `modules: { mode: "icss" }` so only `:import`/`:export` work; `*.module.scss` files get `mode: "local"`. Both rules use `style-loader`, css-loader with `importLoaders: 1`, then `sass-loader`; the ICSS rule excludes `/\.module\.scss$/i`.

Use case: share values between CSS and JS/canvas —

```scss
/* variables.scss (ICSS-only) */
$colorBackground: red;
:export { colorBackgroundCanvas: $colorBackground; }
```
```scss
/* Component.module.scss */
@import "variables.scss";
.componentClass { background-color: $colorBackground; }
```
```js
import * as svars from "variables.scss";
import * as styles from "Component.module.scss";
ctx.fillStyle = `${svars.colorBackgroundCanvas}`; // same color as styles.componentClass background
```

## `exportType: "string"` and `"css-style-sheet"`

`string`: rule is `test: /\.(sa|sc|c)ss$/i, use: ["css-loader", "postcss-loader", "sass-loader"]`; `import sheet from "./styles.css"` gives the CSS text. No `style-loader`/`mini-css-extract-plugin`.

`css-style-sheet`: rule carries `assert: { type: "css" }` and `options: { exportType: "css-style-sheet" }` (add `sass-loader` after css-loader for Sass; CSS Modules locals come as named exports, e.g. `import sheet, { myClass } from "./styles.scss" assert { type: "css" }`).

```js
import sheet from "./styles.css" assert { type: "css" };
document.adoptedStyleSheets = [sheet];
shadowRoot.adoptedStyleSheets = [sheet];
```

Migration: one rule with `oneOf` — first branch `assert: { type: "css" }` + css-loader `exportType: "css-style-sheet"`, second branch the normal `style-loader` + css-loader chain. Background: https://web.dev/css-module-scripts/ and https://developers.google.com/web/updates/2019/02/constructable-stylesheets
