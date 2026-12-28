# webpack — plugin and loader catalog (detail)

Open this when choosing a webpack plugin or loader for a file type or task. What webpack is, how loaders and plugins work, and how this copy is installed in the cartoon_world engine are in `~/workspace/custom-skills/cartoon_world/engine/node_modules/webpack/README.md`.

This catalog comes from the webpack 5.96.1 README; it is a starting point, not a complete or current list. Full lists: https://webpack.js.org/plugins/ and https://webpack.js.org/loaders/

## Plugins

- [mini-css-extract-plugin](https://github.com/webpack-contrib/mini-css-extract-plugin) — Extracts CSS into separate files, one CSS file per JS file that contains CSS.
- [compression-webpack-plugin](https://github.com/webpack-contrib/compression-webpack-plugin) — Prepares compressed versions of assets to serve with Content-Encoding.
- [html-webpack-plugin](https://github.com/jantimon/html-webpack-plugin) — Simplifies creation of HTML files (`index.html`) to serve your bundles.
- [pug-plugin](https://github.com/webdiscus/pug-plugin) — Renders Pug files to HTML, extracts JS and CSS from sources specified directly in Pug.

## Loaders

### Files

- [val-loader](https://github.com/webpack-contrib/val-loader) — Executes code as a module and considers exports as JS code.

### JSON

- [cson-loader](https://github.com/awnist/cson-loader) — Loads and transpiles a CSON file.

### Transpiling

- [babel-loader](https://github.com/babel/babel-loader) — Loads ES2015+ code and transpiles to ES5 using Babel.
- [ts-loader](https://github.com/TypeStrong/ts-loader) — Loads TypeScript like JavaScript.
- [coffee-loader](https://github.com/webpack-contrib/coffee-loader) — Loads CoffeeScript like JavaScript.

### Templating

- [html-loader](https://github.com/webpack-contrib/html-loader) — Exports HTML as a string, requires references to static resources.
- [pug-loader](https://github.com/pugjs/pug-loader) — Loads Pug templates and returns a function.
- [@webdiscus/pug-loader](https://github.com/webdiscus/pug-loader) — Compiles Pug to a function or HTML string, useful with Vue, React, Angular.
- [markdown-loader](https://github.com/peerigon/markdown-loader) — Compiles Markdown to HTML.
- [posthtml-loader](https://github.com/posthtml/posthtml-loader) — Loads and transforms an HTML file using PostHTML.
- [handlebars-loader](https://github.com/pcardune/handlebars-loader) — Compiles Handlebars to HTML.

### Styling

- [style-loader](https://github.com/webpack-contrib/style-loader) — Adds exports of a module as style to the DOM.
- [css-loader](https://github.com/webpack-contrib/css-loader) — Loads a CSS file with resolved imports and returns CSS code.
- [less-loader](https://github.com/webpack-contrib/less-loader) — Loads and compiles a LESS file.
- [sass-loader](https://github.com/webpack-contrib/sass-loader) — Loads and compiles a Sass/SCSS file.
- [stylus-loader](https://github.com/shama/stylus-loader) — Loads and compiles a Stylus file.
- [postcss-loader](https://github.com/postcss/postcss-loader) — Loads and transforms a CSS/SSS file using PostCSS.

### Frameworks

- [vue-loader](https://github.com/vuejs/vue-loader) — Loads and compiles Vue components.
- [polymer-webpack-loader](https://github.com/webpack-contrib/polymer-webpack-loader) — Processes HTML and CSS with the preprocessor of choice and `require()`s Web Components like first-class modules.
- [angular2-template-loader](https://github.com/TheLarkInn/angular2-template-loader) — Loads and compiles Angular 2 components.
- [riot-tag-loader](https://github.com/riot/webpack-loader) — Riot's official webpack loader.
- [svelte-loader](https://github.com/sveltejs/svelte-loader) — Official Svelte loader.
