# enhanced-resolve — plugins and hooks detail

Detail for `code/node_modules/enhanced-resolve/README.md`. Open when writing a plugin, tapping a hook, or tracing why a request resolved the way it did. Most built-in plugins are wired automatically by `ResolverFactory` from the resolver options; the exported ones (`TsconfigPathsPlugin`, `CloneBasenamePlugin`, `LogInfoPlugin`) are the ones used explicitly. Exact wiring is in `lib/ResolverFactory.js` under `//// pipeline ////`.

A plugin is a `class` (or ES5 equivalent) with `apply(resolver)`. Plugins register the pipeline event they run on (`source`) and the event they fire (`target`), which continues the pipeline.

## Built-in plugins: purpose and default wiring

"User-wired" = no fixed wiring, added via `plugins`.

- `AliasPlugin` — redirect requests matching a configured key to an alternative target; powers `alias`/`fallback`. `raw-resolve` → `internal-resolve` (alias); `file` → `internal-resolve` (last-chance remap); `described-resolve` → `internal-resolve` (fallback).
- `AliasFieldPlugin` — aliases from a description-file field like `browser`; powers `aliasFields`. `raw-resolve` / `file` → `internal-resolve`.
- `AppendPlugin` — append a fixed string (usually an extension); powers `extensions`. `raw-file` → `file`, one instance per extension.
- `CloneBasenamePlugin` — join the directory's basename onto the path (`/foo/bar` → `/foo/bar/bar`) for directory-named-main layouts. User-wired.
- `ConditionalPlugin` — forward only when the request matches a partial shape (e.g. `{ module: true }`); fans out at branching hooks. Tapped on `after-normal-resolve`, `resolve-as-module`, `described-relative`, `raw-file`.
- `DescriptionFilePlugin` — locate and attach the nearest description file (usually `package.json`); powers `descriptionFiles`. `parsed-resolve` → `described-resolve`, `relative` → `described-relative`, `undescribed-resolve-in-package` → `resolve-in-package`, `undescribed-existing-directory` → `existing-directory`, `undescribed-raw-file` → `raw-file`.
- `DirectoryExistsPlugin` — continue only if the path is an existing directory. `resolve-as-module` → `undescribed-resolve-in-package`, `directory` → `undescribed-existing-directory`.
- `ExportsFieldPlugin` — resolve through the `exports` field, with `conditionNames`; powers `exportsFields`/`conditionNames`. `resolve-in-package` → `relative`.
- `ExtensionAliasPlugin` — rewrite an extension to candidate extensions (`.js` → `.ts`, `.js`); powers `extensionAlias`. `raw-resolve` → `normal-resolve`; also `imports-field-relative` → `relative` so it applies to `imports`-field targets.
- `FileExistsPlugin` — confirm the candidate exists as a file and record it as a file dependency. `final-file` → `existing-file`.
- `ImportsFieldPlugin` — resolve `#name` through the enclosing package's `imports` field. `internal` → `imports-field-relative` (relative target) or `imports-resolve` (bare target).
- `JoinRequestPlugin` — join current path with current request into one concrete path. `after-normal-resolve` → `relative` (three stage-offset copies for `preferRelative`, `preferAbsolute`, default), `resolve-in-existing-directory` → `relative`.
- `JoinRequestPartPlugin` — split a module request into module name + inner request, joining the inner part onto the path. `module` → `resolve-as-module`.
- `LogInfoPlugin` — verbose log at a chosen hook; enable with a `log` function on `resolveContext`. User-wired.
- `MainFieldPlugin` — follow a description-file field (`main`, `module`, `browser`) to the package entry; powers `mainFields`. `existing-directory` → `resolve-in-existing-directory`, one instance per field.
- `ModulesInHierarchicalDirectoriesPlugin` — walk up parent directories (standard `node_modules` lookup); powers `modules`. `raw-module` → `module`; with PnP also `alternate-raw-module` → `module`.
- `ModulesInRootPlugin` — search one absolute directory; powers absolute-path `modules` entries. `raw-module` → `module`.
- `NextPlugin` — forward unchanged from one hook to another; glue across the pipeline.
- `PackageMapPlugin` — resolve bare specifiers through a Node.js package map instead of `node_modules`; powers experimental `packageMap`. `raw-module` → `undescribed-resolve-in-package`.
- `ParsePlugin` — split the raw request into path/query/fragment/`module`/`directory`/`internal` flags. `resolve` → `parsed-resolve`; also on `internal-resolve` and `imports-resolve`.
- `PnpPlugin` — resolve bare modules through Yarn PnP when available. `raw-module` → `undescribed-resolve-in-package` on hit, `alternate-raw-module` on miss.
- `RestrictionsPlugin` — reject paths matching no string prefix or RegExp; powers `restrictions`. Tapped on `resolved`.
- `ResultPlugin` — terminal; fires the `result` lifecycle hook, signals success. Tapped on `resolved`.
- `RootsPlugin` — resolve server-relative URLs (`/…`) against root directories; powers `roots`. `after-normal-resolve` → `relative`.
- `SelfReferencePlugin` — package self-reference (`my-pkg/foo` inside `my-pkg`) via its own `exports`. `raw-module` → `resolve-as-module`.
- `SymlinkPlugin` — real-path the resolved file following symlinks; off with `symlinks: false`. `existing-file` → `existing-file` (stage offset on same hook).
- `TryNextPlugin` — forward to another hook with a log message, for trying an alternative. `raw-file` → `file` (the "no extension" attempt) and user-wired.
- `TsconfigPathsPlugin` — rewrite via `tsconfig.json` `paths`/`baseUrl`, including project references; powers `tsconfig`. Taps `described-resolve`, forwards to `internal-resolve`; also exported for direct use.
- `UnsafeCachePlugin` — cache successful resolves in memory; powers `unsafeCache`. `described-resolve` → `raw-resolve`, only when enabled.
- `UseFilePlugin` — join a fixed filename (e.g. `index`) onto the path; powers `mainFiles`. `existing-directory` / `undescribed-existing-directory` → `undescribed-raw-file`, one instance per main file.

## Hooks

Two kinds of `tapable` hooks: **lifecycle hooks** on `resolver.hooks` (fired by the resolver around each `resolve` call; observe, don't transform) and **pipeline hooks** (the named steps plugins tap as `source` and forward to as `target`). Every pipeline hook is an `AsyncSeriesBailHook<[request, resolveContext], request | null>`: `callback()` passes on, `callback(err)` fails, `callback(null, request)` short-circuits with a result. Get them with `resolver.ensureHook(name)` (creates if missing) or `resolver.getHook(name)` (throws if missing); kebab-case and camelCase names are interchangeable. `ensureHook("before-foo")`/`getHook("before-foo")` return `foo` at `stage: -10`, `after-foo` at `stage: 10` — tap earlier/later than default without a separate hook. `ResolverFactory` uses `after-parsed-resolve`, `after-normal-resolve`, `after-relative`, `after-undescribed-resolve-in-package` this way.

### Lifecycle hooks

- `resolveStep` (`SyncHook`) — every time a request is handed to a pipeline hook; args `(hook, request)`. Ideal for tracing.
- `noResolve` (`SyncHook`) — a top-level `resolve()` produced no result; args `(request, error)`.
- `resolve` (`AsyncSeriesBailHook`) — pipeline entry point; tap to intercept before parsing.
- `result` (`AsyncSeriesHook`) — after a successful resolve, with the final request; fired by `ResultPlugin`. Tap to observe/record without short-circuiting.

### Pipeline hooks, roughly in visit order

- `resolve` — entry; `ParsePlugin` parses, forwards to `parsed-resolve`.
- `internal-resolve` — re-entry for internal rewrites (e.g. after `alias`); like `resolve` but `fullySpecified` forced off.
- `imports-resolve` — re-entry for an `imports`-field target; prevents recursive `#` resolution per Node.js ESM spec.
- `parsed-resolve` — parsed; `DescriptionFilePlugin` attaches nearest `package.json`, forwards to `described-resolve`.
- `described-resolve` — description attached; where `unsafeCache`, `fallback`, and most user plugins hook in.
- `raw-resolve` — after description; `alias`, `aliasFields`, `tsconfig` paths, `extensionAlias` rewrites fire here.
- `normal-resolve` — default resolution; branches to `relative` (`./`, `../`, absolute), `raw-module` (bare), or `internal` (`#imports`).
- `internal` — `#name` entry; `ImportsFieldPlugin` forwards to `imports-field-relative` or `imports-resolve`.
- `imports-field-relative` — concrete path from an `imports` match, before `relative`; `ExtensionAliasPlugin` taps here.
- `raw-module` — bare-module lookup; `SelfReferencePlugin`, hierarchical/root module plugins, `PackageMapPlugin`, `PnpPlugin` tap here.
- `alternate-raw-module` — fallback module lookup when PnP misses and `node_modules` should be tried.
- `module` — candidate module directory built; `JoinRequestPartPlugin` splits inner request, forwards to `resolve-as-module`.
- `resolve-as-module` — treat candidate as a package; `DirectoryExistsPlugin` gates existence; short single-file modules may re-enter via `undescribed-raw-file`.
- `undescribed-resolve-in-package` — inside a located package, before its `package.json` is read; loads it, forwards to `resolve-in-package`.
- `resolve-in-package` — description loaded; `ExportsFieldPlugin` matches `exports`, else forwards to `resolve-in-existing-directory`.
- `resolve-in-existing-directory` — package directory confirmed; join remaining request, continue at `relative`.
- `relative` — concrete path on disk; loads nearest `package.json`, forwards to `described-relative`.
- `described-relative` — branches to `raw-file` (file) and `directory`; `resolveToContext` skips the file branch.
- `directory` — candidate directory; existence gate, forwards to `undescribed-existing-directory`.
- `undescribed-existing-directory` — existing directory, description not yet read; `UseFilePlugin` tries `mainFiles` via `undescribed-raw-file`.
- `existing-directory` — description loaded; `MainFieldPlugin` tries `mainFields`, `UseFilePlugin` falls back to `mainFiles`.
- `undescribed-raw-file` — candidate file, description not yet read; loads it, forwards to `raw-file`.
- `raw-file` — extension handling: `ConditionalPlugin` short-circuits when `fullySpecified`; `TryNextPlugin` + `AppendPlugin` try each extension.
- `file` — specific file path; last place `alias`/`aliasFields` can redirect; forwards to `final-file`.
- `final-file` — `FileExistsPlugin` verifies and records dependency, forwards to `existing-file`.
- `existing-file` — real file; `SymlinkPlugin` real-paths it (unless `symlinks: false`), forwards to `resolved`.
- `resolved` — terminal; `RestrictionsPlugin` enforces `restrictions`, `ResultPlugin` fires `result`.

## Request flow by request type

The same pipeline hooks serve every request; shapes take different paths. Each `➝` is one `doResolve` / `NextPlugin` / plugin forward, and `resolveStep` fires on every arrow.

Relative (`./utils` from `/src/index.js`):

```text
resolve ➝ parsed-resolve ➝ described-resolve ➝ raw-resolve
  ➝ normal-resolve (JoinRequestPlugin: path=/src/utils, request="")
  ➝ relative ➝ described-relative
        ├─ ➝ raw-file ➝ file (AppendPlugin tried extensions) ➝ final-file
        │     ➝ existing-file ➝ resolved
        └─ ➝ directory ➝ undescribed-existing-directory ➝ existing-directory
              (MainFieldPlugin "main", UseFilePlugin "index")
              ➝ undescribed-raw-file ➝ raw-file ➝ …
```

Bare module (`lodash/merge`): `resolve ➝ parsed-resolve ➝ described-resolve ➝ raw-resolve ➝ normal-resolve ➝ raw-module` (ConditionalPlugin `{module:true}`) `➝ module` (walks `/src/node_modules`, `/node_modules`, …) `➝ resolve-as-module` (splits `lodash` / `./merge`) `➝ undescribed-resolve-in-package ➝ resolve-in-package`, then either `➝ relative` (ExportsFieldPlugin, if `exports` matches) or `➝ resolve-in-existing-directory` (joins `./merge`) `➝ relative ➝ …` (same tail as relative).

Internal import (`#util`): `… ➝ normal-resolve ➝ internal ➝ imports-resolve` (bare target; fresh pipeline run, `internal:false` so `#` isn't remapped) `➝ parsed-resolve ➝ …`. For a relative target instead: `internal ➝ imports-field-relative` (ExtensionAliasPlugin can swap `.js` → `.ts`) `➝ relative ➝ …`.

Alias hit (`@/button`, `alias: { "@": "/src" }`): `resolve ➝ parsed-resolve ➝ described-resolve ➝ raw-resolve ➝ internal-resolve` (rewritten to `/src/button`) `➝ parsed-resolve ➝ …` (`fullySpecified` forced off; AliasPlugin won't re-fire for the rewritten form).

`exports` hit (`pkg/feature` matching `"./feature"`): `… ➝ raw-module ➝ module ➝ resolve-as-module ➝ undescribed-resolve-in-package ➝ resolve-in-package ➝ relative` (main-field/main-file logic skipped) `➝ described-relative ➝ raw-file ➝ file ➝ final-file ➝ existing-file ➝ resolved`.

Failure: every candidate opts out (`callback()`) and nothing short-circuits — e.g. `final-file` ✗ FileExistsPlugin ENOENT with no extension candidates left; bail hooks unwind, top-level `resolve()` returns no result, `resolver.hooks.noResolve(request, error)` fires once, `ResultPlugin` never fires.

## Hook examples

Trace steps and failures:

```js
resolver.hooks.resolveStep.tap("Trace", (hook, request) => {
	console.log(`[step] ${hook.name}: ${request.request} @ ${request.path}`);
});
resolver.hooks.noResolve.tap("Trace", (request, error) => {
	console.log(`[fail] ${request.request}: ${error.message}`);
});
resolver.hooks.result.tapAsync("Trace", (request, _ctx, callback) => {
	console.log(`[done] ${request.path}`);
	callback();
});
```

Short-circuit at `file` to stub `.css` requests:

```js
class StubCssPlugin {
	apply(resolver) {
		resolver
			.getHook("file")
			.tapAsync("StubCssPlugin", (request, _ctx, callback) => {
				if (!request.path || !request.path.endsWith(".css")) return callback();
				callback(null, { ...request, path: require.resolve("./empty.css") });
			});
	}
}
```

To restart resolution with a rewritten request, forward with `doResolve` — see `MyLibSrcPlugin` below (`getHook("described-resolve")` → `doResolve(ensureHook("resolve"), …)`).

## Writing a custom plugin

Rewrites `my-lib/…` to `my-lib/src/…`, tapping `described-resolve` and forwarding to `resolve` so the pipeline restarts:

```js
const fs = require("fs");
const { CachedInputFileSystem, ResolverFactory } = require("enhanced-resolve");

class MyLibSrcPlugin {
	apply(resolver) {
		const target = resolver.ensureHook("resolve");
		resolver
			.getHook("described-resolve")
			.tapAsync("MyLibSrcPlugin", (request, resolveContext, callback) => {
				if (!request.request || !request.request.startsWith("my-lib/")) {
					return callback();
				}
				const newRequest = {
					...request,
					request: request.request.replace(/^my-lib\//, "my-lib/src/"),
				};
				resolver.doResolve(
					target,
					newRequest,
					"rewrote my-lib → my-lib/src",
					resolveContext,
					callback,
				);
			});
	}
}

const myResolver = ResolverFactory.createResolver({
	fileSystem: new CachedInputFileSystem(fs, 4000),
	extensions: [".js", ".json"],
	plugins: [new MyLibSrcPlugin()],
});
```

- `callback()` with no arguments passes to the next handler at the same hook — how you opt out.
- `resolver.doResolve(target, newRequest, message, resolveContext, callback)` continues at a different hook with a possibly modified request.
- `callback(null, result)` short-circuits with a result; `callback(err)` fails the resolve.
