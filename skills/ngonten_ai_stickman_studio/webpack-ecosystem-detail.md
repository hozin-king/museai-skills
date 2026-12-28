# webpack — ecosystem and project detail

Moved out of `code/node_modules/webpack/README.md` during curation: the featured plugin/loader catalog, contributing and support routes, project members, sponsoring, and special thanks. Open this when choosing a plugin or loader, or when you need who maintains webpack and how to contribute or sponsor it. Upstream: https://github.com/webpack/webpack · docs: https://webpack.js.org/

## Featured plugins

Full list: https://webpack.js.org/plugins/

- [mini-css-extract-plugin](https://github.com/webpack-contrib/mini-css-extract-plugin) — extracts CSS into separate files, one CSS file per JS file containing CSS.
- [compression-webpack-plugin](https://github.com/webpack-contrib/compression-webpack-plugin) — prepares compressed versions of assets to serve with Content-Encoding.
- [html-bundler-webpack-plugin](https://github.com/webdiscus/html-bundler-webpack-plugin) — renders a template (EJS, Handlebars, Pug) with referenced source asset files into HTML.
- [html-webpack-plugin](https://github.com/jantimon/html-webpack-plugin) — simplifies creation of HTML files (`index.html`) to serve your bundles.
- [pug-plugin](https://github.com/webdiscus/pug-plugin) — renders Pug files to HTML, extracts JS and CSS from sources specified directly in Pug.

## Loaders by category

Full list: https://webpack.js.org/loaders/ · writing your own: https://webpack.js.org/api/loaders/

### JSON

- [cson-loader](https://github.com/awnist/cson-loader) — loads and transpiles a CSON file.

### Transpiling

- [babel-loader](https://github.com/babel/babel-loader) — loads ES2015+ code and transpiles to ES5 using Babel.
- [ts-loader](https://github.com/TypeStrong/ts-loader) — loads TypeScript like JavaScript.
- [coffee-loader](https://github.com/webpack-contrib/coffee-loader) — loads CoffeeScript like JavaScript.

### Templating

- [html-loader](https://github.com/webpack-contrib/html-loader) — exports HTML as string, requires references to static resources.
- [pug-loader](https://github.com/pugjs/pug-loader) — loads Pug templates and returns a function.
- [@webdiscus/pug-loader](https://github.com/webdiscus/pug-loader) — compiles Pug to a function or HTML string, useful with Vue, React, Angular.
- [markdown-loader](https://github.com/peerigon/markdown-loader) — compiles Markdown to HTML.
- [posthtml-loader](https://github.com/posthtml/posthtml-loader) — loads and transforms an HTML file using PostHTML.
- [handlebars-loader](https://github.com/pcardune/handlebars-loader) — compiles Handlebars to HTML.

### Styling

- [style-loader](https://github.com/webpack-contrib/style-loader) — adds exports of a module as style to DOM.
- [css-loader](https://github.com/webpack-contrib/css-loader) — loads a CSS file with resolved imports and returns CSS code.
- [less-loader](https://github.com/webpack-contrib/less-loader) — loads and compiles a LESS file.
- [sass-loader](https://github.com/webpack-contrib/sass-loader) — loads and compiles a Sass/SCSS file.
- [stylus-loader](https://github.com/shama/stylus-loader) — loads and compiles a Stylus file.
- [postcss-loader](https://github.com/postcss/postcss-loader) — loads and transforms a CSS/SSS file using PostCSS.

### Frameworks

- [vue-loader](https://github.com/vuejs/vue-loader) — loads and compiles Vue components.
- [polymer-webpack-loader](https://github.com/webpack-contrib/polymer-webpack-loader) — processes HTML and CSS with the preprocessor of choice and `require()`s Web Components like first-class modules.
- [angular2-template-loader](https://github.com/TheLarkInn/angular2-template-loader) — loads and compiles Angular 2 components.
- [riot-tag-loader](https://github.com/riot/webpack-loader) — Riot official webpack loader.
- [svelte-loader](https://github.com/sveltejs/svelte-loader) — official Svelte loader.

### Developer tools

- [tapable-tracer](https://github.com/ertgl/tapable-tracer) — traces tapable hook execution in real time and collects structured stack frames; can export to UML for visualizations. For working on webpack itself or building advanced plugins/integrations.

## Contributing

Start with [CONTRIBUTING.md](https://github.com/webpack/webpack/blob/main/CONTRIBUTING.md) and [The Contributor's Guide to webpack](https://medium.com/webpack/contributors-guide/home). Repos live in the [webpack](https://github.com/webpack) and [webpack-contrib](https://github.com/webpack-contrib) organizations; webpack-contrib houses the loaders and plugins.

Contributions beyond pull requests: documentation updates in [webpack.js.org](https://github.com/webpack/webpack.js.org), spelling/grammar and README fixes, unit or functional tests, triaging GitHub issues (especially whether an issue still reproduces), helping people searching #webpack, teaching others to contribute, blogging/speaking/tutorials via [awesome-webpack](https://github.com/webpack-contrib/awesome-webpack), and helping in the [gitter channel](https://gitter.im/webpack/webpack).

If you create a loader or plugin, open-source it on npm following the `x-loader` / `x-webpack-plugin` naming convention.

## Support

Webpack is a low-level tool used individually and layered beneath other tools; its flexibility means it is not always the easiest entry-level solution. Beginners: [concepts page](https://webpack.js.org/concepts/). Bugs and feature suggestions: create an issue on GitHub.

## Current project members

Governance: `GOVERNANCE.md` in the webpack repo. The repository is maintained by the Core Working Group (`WORKING_GROUP.md`).

TSC (Technical Steering Committee):

- [alexander-akait](https://github.com/alexander-akait) — Alexander Akait <sheo13666q@gmail.com> (he/him)
- [evenstensberg](https://github.com/evenstensberg) — Even Stensberg <evenstensberg@gmail.com> (he/him)
- [ovflowd](https://github.com/ovflowd) — Claudio Wunder <cwunder@gnome.org> (he/they)
- [snitin315](https://github.com/snitin315) — Nitin Kumar <snitin315@gmail.com> (he/him)
- [thelarkinn](https://github.com/thelarkinn) — Sean Larkin <selarkin@microsoft.com> (he/him)

## Sponsoring

Most core team members and ecosystem contributors do this work in their free time. Donations via [OpenCollective](https://opencollective.com/webpack) (backer, bronze, silver, and gold tiers) fund: core team time on webpack, thanking large contributors, ecosystem projects of great value, voted projects (work in progress), infrastructure, and money-handling fees.

Premium Partner: [AG Grid](https://www.ag-grid.com/?utm_source=webpack&utm_medium=banner&utm_campaign=sponsorship). Pre-OpenCollective sponsors acknowledged in the README: [Angular](https://angular.io/), [MoonMail](https://moonmail.io), [MONEI](https://monei.net).

## Special thanks

In chronological order:

- [@google](https://github.com/google) for [Google Web Toolkit (GWT)](http://www.gwtproject.org/), which compiles Java to JavaScript and features similar code splitting.
- [@medikoo](https://github.com/medikoo) for [modules-webmake](https://github.com/medikoo/modules-webmake); webpack was born from the desire for code splitting for modules such as Webmake.
- [@substack](https://github.com/substack) for [browserify](https://browserify.org/), a similar project and source for many ideas.
- [@jrburke](https://github.com/jrburke) for [require.js](https://requirejs.org/), a similar project and source for many ideas.
- [@defunctzombie](https://github.com/defunctzombie) for the [browser-field spec](https://github.com/defunctzombie/package-browser-field-spec), which makes modules available for Node.js, browserify, and webpack.
- [@sokra](https://github.com/sokra) for creating webpack.
- Every early webpack user who wrote issues or PRs, all past and current maintainers and collaborators, everyone who has written a loader, and everyone not mentioned who influenced webpack.
