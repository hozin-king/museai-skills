# Zod ecosystem and comparison (snapshot from the vendored 3.22.3 README)

Detail for `engine/node_modules/zod/README.md`. This is upstream's own list
and positioning as of the Zod 3.22.3 README — a dated snapshot, not a current
survey. None of these are dependencies of the cartoon_world engine; zod itself
arrives transitively via Remotion (see the main README). Sponsorship is at
https://github.com/sponsors/colinhacks.

## Resources

- Total TypeScript Zod Tutorial — https://www.totaltypescript.com/tutorials/zod
- Fixing TypeScript's Blindspot: Runtime Typechecking (video) —
  https://www.youtube.com/watch?v=rY_XqfSHock

## API libraries

- tRPC — end-to-end typesafe APIs without GraphQL. https://github.com/trpc/trpc
- @anatine/zod-nestjs — Zod helpers for NestJS. https://github.com/anatine/zod-plugins/tree/main/packages/zod-nestjs
- zod-endpoints — contract-first typed endpoints, OpenAPI compatible. https://github.com/flock-community/zod-endpoints
- domain-functions — composable business logic with Zod type inference. https://github.com/SeasonedSoftware/domain-functions/
- @zodios/core — API client with runtime + compile-time validation (axios). https://github.com/ecyrbe/zodios
- express-zod-api — Express APIs with I/O schema validation. https://github.com/RobinTail/express-zod-api
- tapiduck — typesafe JSON APIs with Zod + Express. https://github.com/sumukhbarve/monoduck/blob/main/src/tapiduck/README.md
- koa-zod-router — typesafe Koa routes with I/O validation. https://github.com/JakeFenley/koa-zod-router

## Form integrations

- conform (Remix/React Router), react-hook-form resolver, zod-validation-error
  (user-friendly messages from `ZodError`), zod-formik-adapter, react-zorm,
  zodix (FormData/URLSearchParams in Remix), remix-params-helper,
  formik-validator-zod, zod-i18n-map (translated error messages),
  @modular-forms/solid, houseform, sveltekit-superforms, mobx-zod-form,
  @vee-validate/zod.
  URLs: conform.guide/api/zod, github.com/react-hook-form/resolvers#zod,
  github.com/causaly/zod-validation-error, github.com/robertLichtnow/zod-formik-adapter,
  github.com/esamattis/react-zorm, github.com/rileytomasek/zodix,
  github.com/kiliman/remix-params-helper, github.com/glazy/formik-validator-zod,
  github.com/aiji42/zod-i18n, github.com/fabian-hiller/modular-forms,
  github.com/crutchcorn/houseform, github.com/ciscoheat/sveltekit-superforms,
  github.com/MonoidDev/mobx-zod-form, github.com/logaretm/vee-validate/tree/main/packages/zod.

## Zod to X

- zod-to-ts (TS definitions), zod-to-json-schema (JSON Schema),
  @anatine/zod-openapi and zod-to-openapi and zod-openapi and
  fastify-zod-openapi (OpenAPI v3.x), zod-fast-check (fast-check arbitraries),
  zod-dto (Nest DTOs), fastify-type-provider-zod, nestjs-graphql-zod,
  typeschema (universal validation adapter, https://typeschema.com/).
  URLs: github.com/sachinraja/zod-to-ts, github.com/StefanTerdell/zod-to-json-schema,
  github.com/anatine/zod-plugins/tree/main/packages/zod-openapi,
  github.com/DavidTimms/zod-fast-check, github.com/kbkk/abitia/tree/master/packages/zod-dto,
  github.com/turkerdev/fastify-type-provider-zod, github.com/asteasolutions/zod-to-openapi,
  github.com/incetarik/nestjs-graphql-zod, github.com/samchungy/zod-openapi,
  github.com/samchungy/fastify-zod-openapi.

## X to Zod

- ts-to-zod (from TS definitions), @runtyping/zod (static types + JSON
  schema), json-schema-to-zod, json-to-zod, graphql-codegen-typescript-validation-schema,
  zod-prisma, prisma-zod-generator, prisma-trpc-generator, zod-prisma-types
  (Prisma), Supervillain (Go structs), quicktype (JSON/JSON Schema).
  URLs: github.com/fabien0102/ts-to-zod, github.com/johngeorgewright/runtyping/tree/master/packages/zod,
  github.com/StefanTerdell/json-schema-to-zod, github.com/rsinohara/json-to-zod,
  github.com/Code-Hex/graphql-codegen-typescript-validation-schema,
  github.com/CarterGrimmeisen/zod-prisma, github.com/Southclaws/supervillain,
  github.com/omar-dulaimi/prisma-zod-generator, github.com/omar-dulaimi/prisma-trpc-generator,
  github.com/chrishoermann/zod-prisma-types, app.quicktype.io.

## Mocking, powered-by, utilities

- Mocking: @anatine/zod-mock (faker.js), zod-mocking, zod-fixture
  (deterministic fixtures), zocker, zodock.
- Powered by Zod (upstream's list): freerstore (Firestore cost optimizer),
  slonik (Postgres client), soly (CLIs), zod-xlsx, znv (type-safe env parsing).
- Utilities: zod_utilz (github.com/JacobWeisenburger/zod_utilz).
  Mocking URLs: github.com/anatine/zod-plugins/tree/main/packages/zod-mock,
  github.com/dipasqualew/zod-mocking, github.com/timdeschryver/zod-fixture,
  zocker.sigrist.dev, github.com/ItMaga/zodock. Powered-by URLs:
  github.com/JacobWeisenburger/freerstore, github.com/gajus/slonik,
  github.com/mdbetancourt/soly, github.com/sidwebworks/zod-xlsx,
  github.com/lostfictions/znv.

## Comparison with other validation libraries (upstream's claims)

- **Joi** (https://github.com/hapijs/joi) — no static type inference.
- **Yup** (https://github.com/jquense/yup) — full-featured, casting and
  transforms; all object fields optional by default. Upstream lists as
  missing: promise schemas, function schemas, union and intersection schemas.
- **io-ts** (https://github.com/gcanti/io-ts) — API design heavily inspired Zod's; upstream argues it
  prioritizes functional-programming purity over developer experience:
  required props, partial props, and their intersection are three separate
  validators where Zod uses one object with `.optional()` fields, and it
  requires fp-ts. It does support codecs and branded types. Upstream lists
  as missing: object methods (pick/omit/partial/deepPartial/merge/extend),
  typed nonempty arrays, lazy/recursive, promise, and function schemas.
- **Runtypes** (https://github.com/pelotom/runtypes) — good type inference; upstream lists as missing deepPartial,
  merge, typed nonempty arrays, promise schemas, error customization.
- **Ow** (https://github.com/sindresorhus/ow) — focused on function input validation; can't parse untyped data,
  but supports many more specific types (e.g. `int32Array`). Upstream's
  answer for function validation is Zod function schemas, which also
  validate return types.
