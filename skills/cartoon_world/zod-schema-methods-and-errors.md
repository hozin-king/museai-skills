# Zod 3.22.3 schema methods, inference, and errors (vendored reference)

Detail for `engine/node_modules/zod/README.md`. Per-type schemas are in
`zod-schema-types.md`. Every schema has these methods; methods are immutable
and return a new schema instance.

## Parsing

- `.parse(data)` — returns the parsed value with full type information, or
  throws `ZodError`. The returned value is a **deep clone** of the input.
- `.parseAsync(data)` — required when the schema contains async refinements
  or async transforms; sync `.parse` throws in that case.
- `.safeParse(data)` — returns `{ success: true, data }` or
  `{ success: false, error: ZodError }` instead of throwing. The result is a
  discriminated union on `success`.
- `.safeParseAsync(data)`, alias `.spa(data)` — async version of `safeParse`.

## `.refine(validator, params?)`

Custom validation on any schema:
`z.string().refine((val) => val.length <= 255, { message: "…" })`.
The validator receives the inferred type; any truthy return passes.
Refinement functions must not throw — return a falsy value to fail.

`params` is `{ message?, path?, params? }` (`path` is appended to the error
path; `params` is passed to the error map), or a function of the value
returning that object, for value-dependent messages. Example: an object
schema refined with `data.password === data.confirm` and
`path: ["confirm"]` reports the issue at `["confirm"]` with code `"custom"`.

Async refinements are allowed but then require `.parseAsync`/`.safeParseAsync`.
Refinements and transforms interleave and run in declaration order.
A type-predicate validator narrows the resulting type (see `.superRefine`).

## `.superRefine((val, ctx) => …)`

The general form under `.refine`: call `ctx.addIssue({...})` to fail, possibly
several times, with any `z.ZodIssueCode` (plain refinements always use
`custom`). If `addIssue` is never called, validation passes — returning a
boolean does nothing. Issue fields include `code`, `message`, and per-code
fields such as `maximum`, `type`, `inclusive` for `too_big`.

To abort early so later refinements don't run, add the issue with
`fatal: true` and `return z.NEVER`. With a type predicate on the callback
(`(arg, ctx): arg is {…}`), later chained methods see the narrowed type;
the callback still returns `z.NEVER` to satisfy typing.

## `.transform(fn)`

Transforms after parsing: `z.string().transform((val) => val.length)` parses
`"string"` to `6`. The result is a `ZodEffects`, **not** a `ZodString`, so
built-in checks must come before the transform:
`z.string().email().transform((val) => val.split("@")[1])`.

The callback also receives `ctx` with `addIssue`, so one transform can
validate and convert: on failure add a `custom` issue and `return z.NEVER`
(type `never`, doesn't affect the inferred return type). Async transforms
require `.parseAsync`/`.safeParseAsync`.

## `.default`, `.catch`, `.describe`

- `.default(value)` — if input is `undefined`, return the default; otherwise
  parse with the base schema. A function argument is re-run each time a
  default is needed (`z.number().default(Math.random)`).
- `.catch(value)` — parse with the base schema; on failure return the catch
  value. A function argument is re-run per failure and receives
  `ctx.error` (the caught `ZodError`).
- `.describe("…")` — attaches a `description` property to the schema, e.g.
  for JSON Schema generation via zod-to-json-schema.

## Wrapping conveniences

Each is equivalent to the `z.*` form: `.optional()` (`string | undefined`),
`.nullable()` (`string | null`), `.nullish()` (both), `.array()`,
`.promise()`, `.or(other)` (union), `.and(other)` (intersection).

## `.brand<T>()` and `.readonly()`

`.brand<"Cat">()` (returns `ZodBranded`) simulates nominal typing: the inferred type gains an
intersection brand (`{ name: string } & { [symbol]: "Cat" }`), so only values
that went through `.parse` are assignable. Static only — the runtime parse
result is unchanged.

`.readonly()` (returns `ZodReadonly`) parses with the base schema, then
`Object.freeze()`s the
result; the inferred type becomes the matching readonly type
(`Readonly<{…}>`, `readonly string[]`, `readonly [string, number]`,
`ReadonlyMap`, `ReadonlySet`).

## `.pipe(schema)`

Chains schemas into a pipeline, e.g. validate after a transform:
`z.string().transform((val) => val.length).pipe(z.number().min(5))`.
Returns a `ZodPipeline`.

Main use upstream recommends: constrain input before coercion, since bare
coercion accepts surprising inputs — `z.coerce.date()` accepts `null`, and
`z.coerce.bigint().safeParse(null)` throws an uncaught error. Constrain first:
`z.union([z.number(), z.string(), z.date()]).pipe(z.coerce.date())` rejects
`null`; likewise `z.bigint().or(z.number().or(z.string()).pipe(z.coerce.number())).pipe(z.coerce.bigint())`
turns the `null` case into a normal validation failure.

## Type inference: input vs output

`z.infer<typeof schema>` extracts the **output** type. Each schema tracks an
input and an output type; they diverge once transforms are added
(`z.string().transform(v => v.length)`: input `string`, output `number`).
Extract them separately with `z.input<typeof schema>` and
`z.output<typeof schema>` (`z.infer` ≡ `z.output`).

## Writing generic functions over schemas

Don't type the parameter as `z.ZodType<T>` — that loses which subclass was
passed, so subclass methods like `.unwrap()` disappear. Type it as the schema
itself: `function f<T extends z.ZodTypeAny>(schema: T) { return schema.optional(); }`
(`ZodTypeAny` is `ZodType<any, any, any>`).

`ZodType<Output = any, Def extends ZodTypeDef = ZodTypeDef, Input = Output>`:
constraining the generics limits allowable inputs, e.g.
`T extends z.ZodType<string>` accepts `z.string()` and rejects `z.number()`.

## Errors

`ZodError` extends `Error` and carries an `issues` array. Each issue has
`code`, `path`, `message`, and code-specific fields; e.g. parsing
`{ name: 12 }` against `z.object({ name: z.string() })` gives one issue:
`{ code: "invalid_type", expected: "string", received: "number",
path: ["name"], message: "Expected string, received number" }`.

`error.format()` converts issues to a nested object mirroring the data:
`{ name: { _errors: ["Expected string, received number"] } }`, read back as
`formatted.name?._errors`.

Upstream's `ERROR_HANDLING.md` (not vendored in this copy) documents all
issue codes and error-map customization. Upstream's stance: Zod errors aim
for completeness/correctness, so for end-user messages override messages via
an error map or use a library such as zod-validation-error.
