# Zod 3.22.3 schema types (vendored reference)

Detail for `engine/node_modules/zod/README.md`. This is the per-type API from the
upstream Zod 3.22.3 README, condensed. Schema methods (`.parse`, `.refine`,
`.transform`, …) are in `zod-schema-methods-and-errors.md`.

## Primitives, coercion, literals

```ts
z.string(); z.number(); z.bigint(); z.boolean(); z.date(); z.symbol(); z.nan();
z.undefined(); z.null(); z.void(); // void accepts undefined
z.any(); z.unknown();               // allow any value
z.never();                          // allow no values
```

Coercion passes input through the JS constructor and returns the normal schema
type, so its methods still chain (`z.coerce.string().email().min(5)`):

```ts
z.coerce.string();  // String(input)   z.coerce.number();  // Number(input)
z.coerce.boolean(); // Boolean(input)  z.coerce.bigint();  // BigInt(input)
z.coerce.date();    // new Date(input)
```

Boolean coercion is exactly `Boolean(value)`: `"false"`, `"tuna"`, `1`, and `[]`
all parse to `true`; `0`, `undefined`, and `null` parse to `false`.

Literals: `z.literal("tuna")`, `z.literal(12)`, `z.literal(2n)`,
`z.literal(true)`, `z.literal(someSymbol)`; read the value back with `.value`.
No Date literals in this version.

## Strings

Validations: `.max(n)`, `.min(n)`, `.length(n)`, `.email()`, `.url()`,
`.emoji()`, `.uuid()`, `.cuid()`, `.cuid2()`, `.ulid()`, `.regex(re)`,
`.includes(s)`, `.startsWith(s)`, `.endsWith(s)`, `.datetime()`, `.ip()`.
Transformations: `.trim()`, `.toLowerCase()`, `.toUpperCase()`.

Custom messages: at creation,
`z.string({ required_error: "…", invalid_type_error: "…" })`; per check,
`z.string().min(5, { message: "…" })` (same shape for the other checks).
For more string validators, upstream points at validator.js used via `.refine`.

`.datetime()` enforces ISO 8601, by default with no timezone offset and
arbitrary (optional) sub-second precision: `2020-01-01T00:00:00Z` and
`…T00:00:00.123456Z` pass, `…T00:00:00+02:00` fails.
`.datetime({ offset: true })` allows offsets (`+02:00`, `+0200`, `+02`, and
still `Z`). `.datetime({ precision: 3 })` requires exactly 3 fractional digits.

`.ip()` validates IPv4 and IPv6 by default; restrict with
`.ip({ version: "v4" })` or `.ip({ version: "v6" })`.

## Numbers, bigints, NaN, booleans, dates

Numbers: `.gt(n)`, `.gte(n)` (alias `.min`), `.lt(n)`, `.lte(n)` (alias
`.max`), `.int()`, `.positive()` (>0), `.nonnegative()` (>=0), `.negative()`,
`.nonpositive()`, `.multipleOf(n)` (alias `.step`), `.finite()`, `.safe()`
(within `Number.MIN/MAX_SAFE_INTEGER`). Optional second argument
`{ message: "…" }`. Like `z.string()`, creation of `z.number()`,
`z.boolean()`, `z.nan()`, and `z.date()` accepts `required_error` /
`invalid_type_error` custom messages.

Bigints mirror the number comparisons with bigint arguments: `.gt(5n)`,
`.gte(5n)`/`.min(5n)`, `.lt(5n)`, `.lte(5n)`/`.max(5n)`, `.positive()`,
`.nonnegative()`, `.negative()`, `.nonpositive()`, `.multipleOf(5n)`.

Dates: `z.date()` validates `Date` instances only (an ISO string fails);
`.min(date, { message })` / `.max(date, { message })` bound it.
`z.coerce.date()` (since 3.20) accepts date strings like `"2023-01-10"` and
rejects invalid ones like `"2023-13-10"`. Older versions used `z.preprocess`.

## Enums

`z.enum(["Salmon", "Tuna", "Trout"])` infers `'Salmon' | 'Tuna' | 'Trout'`.
Pass the array inline or as an `as const` tuple; a plain `string[]` variable
is rejected because the exact values can't be inferred. `.enum` gives an
autocomplete object (`FishEnum.enum.Salmon`), `.options` the tuple of values.

`z.nativeEnum(Fruits)` validates against a TS enum or an `as const` object
(numeric, string, or mixed): members and their underlying values pass
(`Fruits.Apple`, `0`, `"apple"`), other values and member *names* of string
enums (`"Cantaloupe"`) fail. `.enum` exposes the underlying object. Zod enums
are the recommended form; native enums are for third-party/existing enums.

## Optional and nullable

`z.optional(z.string())` ≡ `z.string().optional()` → `string | undefined`;
`z.nullable(z.string())` ≡ `z.string().nullable()` → `string | null`;
`.nullish()` accepts both `null` and `undefined`. `.unwrap()` on a
`ZodOptional`/`ZodNullable` returns the wrapped schema (identity-equal).

## Objects

All properties are required by default. Unknown keys are **stripped** by
default during parsing.

- `.shape` — the schema for a key (`Dog.shape.name`).
- `.keyof()` — a `ZodEnum` of the keys.
- `.extend({ breed: z.string() })` — add fields; can also overwrite fields.
- `.merge(other)` — `A.extend(B.shape)`; on shared keys B wins, and the
  result inherits B's unknown-keys policy and catchall schema.
- `.pick({ name: true })` / `.omit({ id: true })` — like TS `Pick`/`Omit`.
- `.partial()` — all properties optional, or only named ones:
  `.partial({ email: true })`. Shallow (one level).
- `.deepPartial()` — recursive partial; only behaves as expected in
  hierarchies of objects, arrays, and tuples.
- `.required()` — inverse of `.partial`, optionally per named property.
- `.passthrough()` — keep unknown keys instead of stripping them.
- `.strict()` — throw `ZodError` on unknown keys.
- `.strip()` — reset to the default stripping behaviour.
- `.catchall(z.number())` — validate every unknown key against a schema;
  makes `.passthrough()`/`.strip()`/`.strict()` moot, all keys are "known".

## Arrays, tuples

`z.array(z.string())` ≡ `z.string().array()`. Call order matters:
`z.string().optional().array()` is `(string | undefined)[]`, while
`z.string().array().optional()` is `string[] | undefined`.
`.element` is the element schema. `.nonempty()` requires ≥1 item and changes
the inferred type to `[string, ...string[]]` (optional `{ message }`).
`.min(n)` / `.max(n)` / `.length(n)` constrain size without changing the type.

Tuples have fixed length and per-position types:
`z.tuple([z.string(), z.number()])` → `[string, number]`.
`.rest(z.number())` adds a variadic tail: `[string, ...number[]]`.

## Unions, discriminated unions, intersections

`z.union([z.string(), z.number()])` ≡ `z.string().or(z.number())`; options
are tried in order, first success wins. Pattern for an optional-but-valid
form field: `z.union([z.string().url().nullish(), z.literal("")])`.

`z.discriminatedUnion("status", [z.object({ status: z.literal("success"), … }),
z.object({ status: z.literal("failed"), … })])` — all options are objects
sharing the discriminator key. Zod checks that key to pick one option, so
parsing is faster and errors report only that option's issues (a plain union
reports issues for every option).

`z.intersection(A, B)` ≡ `A.and(B)` is logical AND. For two objects prefer
`A.merge(B)`: merge returns a `ZodObject` (with `.pick`/`.omit`/etc.), while
`.and` returns a `ZodIntersection` without the object methods.

## Records, maps, sets

`z.record(z.number())` → `{ [k: string]: number }` (values validated, keys
not). `z.record(keyType, valueType)` validates both, value type second:
`z.record(z.string().min(1), z.number())` rejects an empty-string key.
Numerical record keys are deliberately unsupported: JS object keys are always
strings at runtime, so `Record<number, …>` has no runtime meaning.

`z.map(z.string(), z.number())` → `Map<string, number>`.
`z.set(z.number())` → `Set<number>`, with `.nonempty()`, `.min(n)`,
`.max(n)`, `.size(n)` constraints.

## Recursive types, promises, instanceof, functions

Recursive schemas need a manual type hint because TS can't infer them:

```ts
type Category = z.infer<typeof baseCategorySchema> & { subcategories: Category[] };
const categorySchema: z.ZodType<Category> = baseCategorySchema.extend({
  subcategories: z.lazy(() => categorySchema.array()),
});
```

With effects (`.refine`/`.transform`/`preprocess`) the hint is
`z.ZodType<Output, z.ZodTypeDef, Input>`, with input/output types defined
separately (using `z.input` / `z.output` of the base schema). Any-JSON schema:

```ts
const literalSchema = z.union([z.string(), z.number(), z.boolean(), z.null()]);
type Json = z.infer<typeof literalSchema> | { [key: string]: Json } | Json[];
const jsonSchema: z.ZodType<Json> = z.lazy(() =>
  z.union([literalSchema, z.array(jsonSchema), z.record(jsonSchema)]));
```

Cyclical *data* still causes an infinite loop; recursive schemas don't fix that.

`z.promise(z.number())` (≡ `z.number().promise()`) parses in two steps: it
synchronously checks the input is a Promise (has `.then`/`.catch`), then
attaches validation of the resolved value; handle failures with `.catch` on
the returned promise.

`z.instanceof(Test)` checks class instance, for third-party classes.

Function schemas: `z.function().args(z.string(), z.number()).returns(z.boolean())`
infers `(arg0: string, arg1: number) => boolean`. `.implement(fn)` returns a
wrapped function that validates inputs and outputs at call time; omit
`.returns()` to validate inputs only and infer the output from the
implementation. Use `z.void()` for no return value. `.parameters()` and
`.returnType()` extract the input tuple schema and output schema.

## Preprocess and custom schemas

`z.preprocess((val) => String(val), z.string())` transforms *before* parsing
(the normal paradigm is parse, then transform) and returns a `ZodEffects`.
Primitive coercion (`z.coerce.*`) covers the common case without it.

`z.custom<`${number}px`>((val) => typeof val === "string" && /^\d+px$/.test(val))`
builds a schema for types Zod doesn't support natively, e.g. template literal
types. With no validation function it allows any value — upstream warns this
is dangerous. The optional second argument (message/params) works like
`.refine`'s params.
