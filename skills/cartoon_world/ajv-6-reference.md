# Ajv 6 reference (vendored copy)

Detail for `engine/node_modules/ajv/README.md`, which covers what this copy is, the quick start, draft-04/06 setup, and the headline security notes. Author: Evgeny Poberezkin; TypeScript declarations at `lib/ajv.d.ts`. Upstream FAQ: https://github.com/ajv-validator/ajv/blob/master/FAQ.md

Historical note: the upstream v6 README announced a v7 beta (JSON Schema draft-2019-09, strict mode, rewritten code generation, new keyword API, ES6 output, TypeScript codebase, draft-04 support removed, formats split into `ajv-formats`, v6 support stated until 2021-02-28). None of that describes this v6.15.0 copy; do not apply v7+ behavior here.

Code generation uses doT templates tuned for V8. Beyond the README summary: i18n error messages via `ajv-i18n`; draft-06/07 `const`/`contains`/`propertyNames`/`if`/`then`/`else` and boolean schemas; with `ajv-keywords`, extension-proposal keywords `switch`, `patternRequired`, `formatMaximum`/`formatMinimum`, `formatExclusiveMaximum`/`formatExclusiveMinimum`. The upstream README claimed it was the fastest and most standard-compliant validator in the benchmarks it linked (json-schema-benchmark, jsck, z-schema, themis); that is a dated upstream claim, not verified here. It originally listed browser support and Node.js 0.10–14.x. Install (upstream): `npm install ajv`.

## Browser and CSP

Require Ajv through browserify to include it in a bundle, or build a separate UMD bundle with `npm run bundle` and load `ajv.min.js` (creates a global `Ajv` if no module system is found; also on cdnjs). Some frameworks (e.g. Dojo) redefine global `require` incompatibly; load the Ajv bundle before the framework and use global `Ajv`.

Compiling a schema at runtime in a browser under a Content Security Policy requires `script-src 'unsafe-eval'`, which is not recommended (XSS risk). To avoid easing the CSP, pre-compile schemas with the CLI (`ajv-cli`, using `ajv-pack`); a successfully pre-compiled schema is equivalent to the runtime-compiled one, subject to `ajv-pack` limitations.

## Command line interface

Separate package `ajv-cli`: compile schemas to test validity; beta standalone-module generation via `ajv-pack`; migrate schemas to draft-07 (`json-schema-migrate`); validate data files; test expected validity; referenced schemas; custom meta-schemas; JSON, JSON5, YAML, and JavaScript files; all Ajv options; report data changes after validation in JSON Patch format.

## Validation keywords

All draft-07 keywords: `type`; numbers `maximum`, `minimum`, `exclusiveMaximum`, `exclusiveMinimum`, `multipleOf`; strings `maxLength`, `minLength`, `pattern`, `format`; arrays `maxItems`, `minItems`, `uniqueItems`, `items`, `additionalItems`, `contains`; objects `maxProperties`, `minProperties`, `required`, `properties`, `patternProperties`, `additionalProperties`, `dependencies`, `propertyNames`; all types `enum`, `const`; compound `not`, `oneOf`, `anyOf`, `allOf`, `if`/`then`/`else`. Via `ajv-keywords`: `patternRequired` (like `required` with patterns) and `formatMaximum`/`formatMinimum`/`formatExclusiveMaximum`/`formatExclusiveMinimum` (limits for date, time, etc.). See upstream `KEYWORDS.md` for per-keyword detail.

Annotation keywords (no validation): `title`, `description`, `$comment` (with the `$comment` option Ajv logs it or passes it to a function), `default` (see defaults below), `examples` (not checked), `readOnly`/`writeOnly`, `contentEncoding`, `contentMediaType`. Ajv does not validate `examples`, `contentEncoding`, or `contentMediaType` but reserves them; a plugin implementing them should remove them from the instance.

## Formats

Implemented string formats: `date`, `time`, `date-time` (time-zone mandatory), `uri`, `uri-reference`, `uri-template`, `url` (deprecated), `email`, `hostname`, `ipv4`, `ipv6`, `regex`, `uuid`, `json-pointer`, `relative-json-pointer`. Draft-07 `iri`, `iri-reference`, `idn-hostname`, and `idn-email` are **not** implemented. `fast` vs `full` mode (option `format`) affects `date`, `time`, `date-time`, `uri`, `uri-reference`, and `email`: `full` validates ranges, `fast` only the regexp. Add or replace formats with `addFormat`. Unknown formats fail compilation by default; `unknownFormats` can ignore specific names or all. Format regexes live in `lib/compile/formats.js`. Do not use `format` on untrusted data without assessing ReDoS risk (see Security).

## Combining schemas with $ref

```javascript
var schema = {
  "$id": "http://example.com/schemas/schema.json",
  "type": "object",
  "properties": {
    "foo": { "$ref": "defs.json#/definitions/int" },
    "bar": { "$ref": "defs.json#/definitions/str" }
  }
};
var defsSchema = {
  "$id": "http://example.com/schemas/defs.json",
  "definitions": { "int": { "type": "integer" }, "str": { "type": "string" } }
};
var ajv = new Ajv({schemas: [schema, defsSchema]});
var validate = ajv.getSchema('http://example.com/schemas/schema.json');
// or: var validate = new Ajv().addSchema(defsSchema).compile(schema);
```

`$ref` resolves as a URI-reference against the schema `$id` base. References can be recursive and mutually recursive. `$id` URIs only identify schemas; they need not be hosted or downloadable, and the schema file's filesystem location is not used. The second `addSchema` parameter (or property name in the `schemas` option) can serve as identifier instead of or in addition to `$id`. Reusing the same `$id`/identifier for two schemas throws. `compileAsync` resolves referenced schemas dynamically.

## $data reference

With option `$data: true`, keyword values can come from the validated data. Supported in: `const`, `enum`, `format`, `maximum`/`minimum`, `exclusiveMaximum`/`exclusiveMinimum`, `maxLength`/`minLength`, `maxItems`/`minItems`, `maxProperties`/`minProperties`, `formatMaximum`/`formatMinimum`, `formatExclusiveMaximum`/`formatExclusiveMinimum`, `multipleOf`, `pattern`, `required`, `uniqueItems`. The value is a JSON Pointer (root is always the top-level data object, even inside a referenced subschema) or a relative JSON Pointer (relative to the current data point; inside a referenced subschema it cannot point outside that subschema's root).

```javascript
var ajv = new Ajv({$data: true});
var schema = { "properties": {
  "smaller": { "type": "number", "maximum": { "$data": "1/larger" } },
  "larger": { "type": "number" } } };
ajv.validate(schema, {smaller: 5, larger: 7}); // true
```

A second upstream example requires each property's value to match the format named by its field name: `{ "additionalProperties": { "type": "string", "format": { "$data": "0#" } } }` accepts `{'date-time': '1963-06-19T08:30:06.283185Z', email: 'joe.bloggs@example.com'}`. Resolution never throws on undefined properties: `$data` resolving to `undefined` passes validation (except `const`); resolving to the wrong type (e.g. non-number for `maximum`) fails.

## $merge and $patch

Via `ajv-merge-patch` (`require('ajv-merge-patch')(ajv)`): `$merge` extends a schema with a JSON Merge Patch (RFC 7396) and `$patch` with a JSON Patch (RFC 6902). E.g. merging `{type:"object", properties:{p:{type:"string"}}, additionalProperties:false}` with `{properties:{q:{type:"number"}}}` — or patching in `/properties/q` — both equal the schema with properties `p` and `q` and `additionalProperties: false`. `source` and `with` may use absolute or relative `$ref` to previously added schemas or fragments of the current schema.

## Custom keywords

Custom keywords express validation JSON Schema cannot, simplify schemas, and can process data or cause side effects (`modifying` must be set if they modify data). For side-effect-only keywords with a predefined result, `valid: true/false` simplifies generated code and the function. Trade-off: portability — other platforms must support and document the keywords. Define with `addKeyword` on the instance (new instances do not inherit them), using a validation function, compilation function, macro function, or inline compilation function returning code to inline.

```javascript
ajv.addKeyword('range', {
  type: 'number',
  compile: function (sch, parentSchema) {
    var min = sch[0], max = sch[1];
    return parentSchema.exclusiveRange === true
      ? function (data) { return data > min && data < max; }
      : function (data) { return data >= min && data <= max; };
  }
});
var validate = ajv.compile({ "range": [2, 4], "exclusiveRange": true });
validate(2.01); // true   validate(3.99); // true
validate(2);    // false  validate(4);    // false
```

`ajv-keywords` defines `typeof`, `instanceof`, `range`, `propertyNames` as starting points. See upstream `CUSTOM.md`.

## Asynchronous compilation and validation

Async compilation loads missing remote schemas via the `loadSchema` option function (returns a Promise of the schema); `missingRefs` must not be `"ignore"` or `"fail"`.

```javascript
var ajv = new Ajv({ loadSchema: loadSchema });
ajv.compileAsync(schema).then(function (validate) { /* validate(data) */ });
function loadSchema(uri) {
  return request.json(uri).then(function (res) {
    if (res.statusCode >= 400) throw new Error('Loading error: ' + res.statusCode);
    return res.body;
  });
}
```

Async validation: define custom formats/keywords with `async: true`; any schema using them (including referenced async subschemas) must carry `"$async": true`, otherwise compilation throws. The validation function returns a promise resolving `true`/`false`, or rejecting with `new Ajv.ValidationError(errors)` for custom errors. Compiled async schemas are ES7 async functions (Node.js 7+, modern browsers), optionally transpiled via `ajv-async`/nodent or a `processCode` function; the compiled function has `$async: true`. The validation result is a promise resolving with the validated data or rejecting with `Ajv.ValidationError` whose `errors` holds the errors.

```javascript
var ajv = new Ajv;
ajv.addKeyword('idExists', { async: true, type: 'number', validate: checkIdExists });
function checkIdExists(schema, data) {
  return knex(schema.table).select('id').where('id', data)
    .then(function (rows) { return !!rows.length; });
}
var schema = { "$async": true, "properties": {
  "userId": { "type": "integer", "idExists": { "table": "users" } },
  "postId": { "type": "integer", "idExists": { "table": "posts" } } } };
ajv.compile(schema)({ userId: 1, postId: 19 })
  .then(function (data) { console.log('Data is valid', data); })
  .catch(function (err) {
    if (!(err instanceof Ajv.ValidationError)) throw err;
    console.log('Validation errors:', err.errors);
  });
```

Transpiling: `require('ajv-async')(ajv)` uses nodent; or pass any transpiler as `processCode`.

## Security

JSON Schema can replace data sanitisation but not other API security. Report vulnerabilities via the Tidelift security contact, not GitHub issues.

Schemas are treated as trusted, like application code. Untrusted schemas risk stack overflow (too deep), slow compilation, and slow validation; at minimum limit schema size and object depth, and mitigate slow regexes in `pattern`/`patternProperties`. Circular references in schema or data objects are unsupported and cause stack overflow (or non-completion for async validation); untrusted parsers can produce them.

Even trusted schemas can validate very slowly: `pattern`/`format` on large strings (mitigate with `maxLength`), `patternProperties` on large property names (mitigate with `propertyNames`), `uniqueItems` on large non-scalar arrays (mitigate with `maxItems`). These mitigations fail if `allErrors: true` is used in production. Check schemas against `ajv/lib/refs/json-schema-secure.json`:

```javascript
const isSchemaSecure = ajv.compile(require('ajv/lib/refs/json-schema-secure.json'));
isSchemaSecure({format: 'email'});                        // false
isSchemaSecure({format: 'email', maxLength: MAX_LENGTH}); // true
```

Following the recommendations is not a guarantee of safety.

ReDoS: some regexes take exponential time on short strings, including some built-in format regexes. Assess schema regexes (e.g. with `safe-regex`); consider `format: 'fast'`, replacing format implementations via `addFormat`, or disabling formats with `format: false`. Assume all built-in formats are potentially unsafe for untrusted data. For CSP, see Browser above.

## Modifying data during validation

All three options below modify the original data.

**Filtering** (`removeAdditional`): `true` removes additional properties only where `additionalProperties` is `false`; `"all"` removes all additional properties regardless; `"failing"` removes additional properties that fail their `additionalProperties` schema (and all where it is `false`). Pitfall: with `removeAdditional: true` and `additionalProperties: false` inside `oneOf` branches, validating the first branch removes the other branch's property, so `{bar: 1}` fails a schema meant to allow either `foo` or `bar`. Refactor: put `properties` and `additionalProperties: false` at the top level and keep only `required` in the `oneOf` branches — also faster.

**Defaults** (`useDefaults`): assigns `default` values from `properties` and array-form `items` subschemas to missing properties/items; `"empty"` also treats `null` and `""` as missing. The inserted value is a deep clone (the default is a literal in generated code). Ignored elsewhere: outside `properties`/`items`, inside `anyOf`/`oneOf`/`not`, in `switch`'s `if`, and in macro-generated schemas. `strictDefaults` reports ignored defaults (`true` throws, `"log"` warns).

**Coercion** (`coerceTypes`): coerces data to schema `type`s, e.g. `{foo: "1", bar: "false"}` becomes `{foo: 1, bar: false}`; `"array"` also coerces scalar↔single-element array (`{foo: "1", bar: ["false"]}` with array/boolean types becomes `{foo: [1], bar: false}`). A coerced scalar argument passes validation but the caller's variable is unchanged (pass by value). Rules differ from JavaScript so coercion is reversible across `anyOf` etc.; see upstream `COERCION.md`.

## API

- `new Ajv(options)` — create instance.
- `.compile(schema)` → validating function; caches the schema. The function returns boolean and has `errors` (null if none) and `schema` properties. The schema is validated against the meta-schema unless `validateSchema` is false; invalid schemas throw.
- `.compileAsync(schema[, meta][, callback])` → Promise of validating function; loads missing schemas via `options.loadSchema`. Rejects (and calls back with error) if a missing schema cannot load, a loaded reference cannot resolve, or a schema is invalid. Pass `true` as `meta` to compile a meta-schema asynchronously.
- `.validate(schema|key|ref, data)` → boolean (Promise if the schema is `$async`). Accepts a schema, an `addSchema` key, a schema id, or a previously resolved reference. Errors on `ajv.errors`, overwritten each call.
- `.addSchema(schema|schemaArray[, key])` → Ajv. Does not compile (but validates), so dependencies can be added in any order and circular dependencies work; compilation happens on first use. Array form requires ids and ignores `key`. `key` can reference the schema and becomes its id if it has none. Validated against meta-schema first unless `validateSchema` says otherwise. All `add*`/`remove*` methods chain: `new Ajv().addSchema(schema).addFormat(name, regex).getSchema(uri)`.
- `.addMetaSchema(schema|schemaArray[, key])` → Ajv. Use instead of `addSchema` for meta-schemas (options like `removeAdditional` would compile them incorrectly). Draft-07 meta-schema is added by default unless `meta: false`.
- `.validateSchema(schema)` → boolean; use this rather than `validate` for schemas (uri-format inconsistency). Called automatically on add by default. Without `$schema` it validates against the draft-06 meta-schema per this section (the `validateSchema` option text says draft-07; both statements are upstream's); with `$schema`, against the previously added schema with that id. Errors on `ajv.errors`.
- `.getSchema(key)` → compiled function for a schema added by key or full reference id; function has `schema` property.
- `.removeSchema([schema|key|ref|RegExp])` → Ajv. Safe even if referenced elsewhere (dependents hold local references). RegExp matches id/key but never removes meta-schemas; a schema object is stable-stringified to find the cache entry; no argument removes all non-meta schemas and clears the cache.
- `.addFormat(name, string|RegExp|function|object)` → Ajv. Strings become RegExp; functions return true/false. Object form: `validate` (string/RegExp/function), `compare` (returns 1/-1/0, used by `formatMaximum`/`formatMinimum`), `async` (validate returns a promise of boolean), `type` (`"string"` default or `"number"`; other data types pass). Also via the `formats` option.
- `.addKeyword(keyword, definition)` → Ajv. Keyword must differ from standard and previously defined keywords, start with a letter, `_`, or `$`, and continue with letters, numbers, `_`, `$`, or `-`; an app-specific prefix (e.g. `"xyz-example"`) is recommended. Definition properties: `type`, `validate`, `compile`, `macro`, `inline` (compile/macro/inline mutually exclusive; `validate` may accompany them for `$data`), `schema: false` (do not pass schema to validate), `metaSchema`, `dependencies`, `modifying` (must be `true` if data is modified), `statements` (inline generates statements), `valid` (predefined result; not with macro), `$data` (support `$data` value; requires a validating function), `async` (ignored for macro/inline), `errors` (boolean or `"full"`; auto-detected if unset). If data type does not match the keyword's `type`, the keyword passes without calling the function or expanding the macro.
- `.getKeyword(keyword)` → definition, `true` for pre-defined, `false` if unknown.
- `.removeKeyword(keyword)` → Ajv. Removes custom or pre-defined keywords for redefinition; changing a pre-defined keyword's meaning may surprise. Already-compiled schemas are unaffected — `removeSchema` and recompile to apply.
- `.errorsText([errors[, options]])` → string; options `separator` (default `", "`) and `dataVar` (default `"data"`).

## Options

Defaults:

```javascript
{
  $data: false, allErrors: false, verbose: false, $comment: false,
  jsonPointers: false, uniqueItems: true, unicode: true, nullable: false,
  format: 'fast', formats: {}, unknownFormats: true, schemas: {},
  logger: undefined,
  schemaId: '$id', missingRefs: true, extendRefs: 'ignore',
  loadSchema: undefined,
  removeAdditional: false, useDefaults: false, coerceTypes: false,
  strictDefaults: false, strictKeywords: false, strictNumbers: false,
  transpile: undefined,
  meta: true, validateSchema: true, addUsedSchema: true, inlineRefs: true,
  passContext: false, loopRequired: Infinity, ownProperties: false,
  multipleOfPrecision: false, errorDataPath: 'object', messages: true,
  sourceCode: false, processCode: undefined, cache: new Cache,
  serialize: undefined, regExp: undefined
}
```

Validation and reporting:

- `$data` — support `$data` references; the default draft-06 meta-schema is extended to allow them (other meta-schemas need `$dataMetaSchema`).
- `allErrors` — collect all errors instead of returning after the first.
- `verbose` — include `schema`, `parentSchema`, and `data` in errors.
- `$comment` — `false` ignore, `true` log to console, function receives value, schema path, root schema.
- `jsonPointers` — error `dataPath` as JSON Pointer (`/prop/1/subProp`) instead of JS notation (`.prop[1].subProp`).
- `uniqueItems` — validate the `uniqueItems` keyword.
- `unicode` — correct lengths for unicode pairs; `false` uses faster `.length` (pairs count as two).
- `nullable` — support OpenAPI 3 `nullable` keyword.
- `format` — `"fast"` (default), `"full"` (more restrictive; e.g. `25:00:00`, `2015/14/33` invalid), or `false` (ignore format keywords).
- `formats` / `keywords` — objects passed to `addFormat` / `addKeyword`.
- `unknownFormats` — `true` throw on unknown format at compile (unknown `$data` format fails validation); array of names to ignore; `"ignore"` log warning and always pass (pre-5.0.0 default, not recommended; required by the JSON Schema spec).
- `schemas` — array (schemas must have IDs) or object (each added via `addSchema(value, key)`).
- `logger` — object with `log`, `warn`, `error` (missing method throws), or `false` to disable; default global `console`.

Referenced schemas:

- `schemaId` — `"$id"` (default; `id` ignored with warning), `"id"` (draft-04; `$id` ignored with warning), `"auto"` (both; differing both in one schema throws).
- `missingRefs` — `true` throw on unresolvable reference (error has `missingRef` with fragment and `missingSchema` without, resolved against base id); `"ignore"` log and always pass; `"fail"` log, compile, fail validation if checked.
- `extendRefs` — other keywords beside `$ref`: `"ignore"` (default, per JSON Reference; warns), `"fail"` (recommended; throws), `true` validate all (pre-5.0.0 default).
- `loadSchema` — async loader for `compileAsync`; `missingRefs` must not be `"fail"`/`"ignore"`.

Modifying data: `removeAdditional` (`false`/`"all"`/`true`/`"failing"`; not applied to `addMetaSchema` schemas), `useDefaults` (`false`/`true`/`"empty"`/`"shared"` deprecated by-reference; not applied to meta-schemas), `coerceTypes` (`false`/`true`/`"array"`). See Modifying data above.

Strict mode: `strictDefaults` and `strictKeywords` (`false`/`true` throw/`"log"` warn on ignored defaults / unknown keywords); `strictNumbers` (`true` fails NaN and Infinity for numeric types; default they pass).

Async: `transpile` (requires `ajv-async`; `undefined` transpile with nodent only if async functions unsupported, `true` always, `false` never — throws if unsupported).

Advanced:

- `meta` — add meta-schema (default true); an object becomes the default meta-schema for schemas without `$schema` and must itself have `$schema`.
- `validateSchema` — `true` throw, `"log"`, or `false` skip; `$schema` may be draft-07 URI, absent (draft-07 meta used), or a previously added meta-schema.
- `addUsedSchema` — `compile`/`validate` add schemas with non-`#` `$id`/`id` to the instance (duplicate id throws); `false` skips that and the uniqueness check; does not affect `addSchema`.
- `inlineRefs` — `true` inline referenced schemas without refs (faster, bigger functions), `false` compile separately, integer caps inlined keyword count.
- `passContext` — `validate.call(context, data)` makes `context` the `this` in custom keywords (default Ajv instance).
- `loopRequired` — property count above which `required` compiles to a loop (smaller function, slower); default `Infinity`.
- `ownProperties` — iterate only own enumerable properties instead of all enumerable.
- `multipleOfPrecision` — positive integer N validates `multipleOf` via `Math.abs(Math.round(division) - division) < 1e-N` for fractional divisors like 0.01 (slower).
- `errorDataPath` (deprecated) — `dataPath` points to `'object'` (default) or `'property'` for `required`/`additionalProperties`/`dependencies`.
- `messages` — include human-readable error messages; `false` for custom messages (e.g. `ajv-i18n`).
- `sourceCode` — add `sourceCode` property to validating functions for debugging.
- `processCode` — function `(code, schema) => code` to beautify or transpile generated code before the Function constructor (replaced `beautify`/`transpile` options in 5.0.0; `transpile` still works with `ajv-async`).
- `cache` — custom compiled-schema cache with `put`/`get`/`del`/`clear` (e.g. sacjs); default simple hash.
- `serialize` — schema-to-cache-key function; `false` uses the schema itself as key (e.g. WeakMap cache); default `fast-json-stable-stringify`.
- `regExp` — custom RegExp factory `(pattern) => {test(string)}`, e.g. RE2 to mitigate ReDoS: `new Ajv({regExp: require('re2')})`.

## Validation errors

On failure, errors are assigned to the validation function's `errors` (or the Ajv instance's for `validate`/`validateSchema`); async validation rejects with `Ajv.ValidationError` carrying `errors`. Each error object: `keyword`, `dataPath` (JS notation, or JSON Pointer with `jsonPointers`), `schemaPath` (JSON Pointer URI fragment to the failing keyword's schema), `params`, `message` (omit with `messages: false`), and with `verbose`: `schema`, `parentSchema`, `data`. `propertyNames` errors add `propertyName`, with `dataPath` pointing at the object, plus a trailing `keyword: "propertyNames"` error per invalid name.

`params` by keyword: `maxItems`/`minItems`/`maxLength`/`minLength`/`maxProperties`/`minProperties` → `limit`; `additionalItems` → `limit`; `additionalProperties` → `additionalProperty`; `dependencies` → `property`, `missingProperty` (first only), `deps` (comma-separated), `depsCount`; `format` → `format`; `maximum`/`minimum` → `limit`, `exclusive`, `comparison` (`<`, `<=`, `>`, `>=`, data on the left); `multipleOf` → `multipleOf`; `pattern` → `pattern`; `required` → `missingProperty`; `propertyNames` → `propertyName`; `patternRequired` → `missingPattern`; `type` → `type` (possibly comma-separated); `uniqueItems` → `i`, `j` (duplicate indices); `const` → `allowedValue`; `enum` → `allowedValues`; `$ref` → `ref`; `oneOf` → `passingSchemas` (indices, or null); custom keywords without own errors → `keyword`.

Error logging uses the `logger` option (`log`/`warn`/`error` required); wrap another logger by delegating those methods.

## Plugins and related packages

Plugin convention: export a function taking the Ajv instance (and optional config) and returning the same instance for chaining. Related packages: `ajv-async` (async mode), `ajv-bsontype` (MongoDB bsonType), `ajv-cli`, `ajv-errors` (custom messages), `ajv-i18n`, `ajv-istanbul` (schema coverage), `ajv-keywords`, `ajv-merge-patch`, `ajv-pack` (standalone validation modules), `ajv-formats-draft2019` (`idn-hostname`, `idn-email`, `iri`, `iri-reference`, `duration`). The upstream README also listed packages using Ajv at the time (webpack, ESLint, objection, electron-builder, Spectral, and others) — dated, not reproduced.

## Tests and contributing (upstream)

`npm install`, `git submodule update --init`, `npm test`. Validation functions are generated from doT templates in `lib/dot`, precompiled to `lib/dotjs` (doT is not a runtime dependency); `npm run build` recompiles, `npm run watch` recompiles on change. Release history: https://github.com/ajv-validator/ajv/releases. Code of conduct issues: ajv.validator@gmail.com. Commercial support was via Tidelift.
