# Dependency Selection

Last reviewed: 2026-07.

These are candidates, not unconditional defaults. Before adding a crate, inspect the repository's existing stack, MSRV, target platforms, feature model, lockfile, security policy, and dependency graph. Re-check maintenance status because ecosystem recommendations age quickly.

## Common candidates

| Need | Candidates | Selection notes |
|---|---|---|
| Async runtime | `tokio`, `async-std`, `smol` ecosystem | Prefer the existing runtime. Tokio is the strongest default for new networked backend applications, not for every library or target. |
| Serialization | `serde`, `serde_json` | Use Serde when ecosystem interoperability matters. Avoid deriving serialization directly on domain types when wire compatibility should be isolated. |
| Web server | `axum`, `actix-web` | Axum integrates naturally with Tower; Actix Web is also mature. Follow project conventions and required middleware. |
| HTTP client | `reqwest`, `hyper` | Reqwest is ergonomic; Hyper offers lower-level control. Check TLS backend and target support. |
| Database | `sqlx`, `diesel`, `sea-orm` | SQLx favors async plain SQL; Diesel favors a typed query DSL; SeaORM is an async ORM. Choose from query complexity, compile-time needs, migrations, and team familiarity. |
| Errors | `thiserror`, `anyhow`, standard error types | Typed reusable APIs usually benefit from concrete errors; application edges may use dynamic context. |
| Telemetry | `tracing`, `tracing-subscriber` | Add structured fields and spans deliberately. Integrate with the project's metrics and OpenTelemetry strategy when present. |
| CLI parsing | `clap` | Derive-based parsing is productive for most CLIs. Tiny tools may need no dependency. |
| IDs | `uuid`, `ulid` | Wrap identifiers in semantic newtypes when different IDs share a representation. Select ordering and generation semantics deliberately. |
| Date and time | `std::time`, `jiff`, `time`, `chrono` | Use `std::time::Instant` for monotonic elapsed time. Choose a civil/date-time crate based on interoperability, timezone requirements, MSRV, and the existing stack. |

## By task

- **Configuration:** `config` and `figment` support layered sources. A small application may parse environment variables directly with `std::env` and typed constructors. Parse once at startup.
- **gRPC:** `tonic` is the common Tokio-oriented choice. Verify code-generation and protobuf toolchain requirements.
- **Object storage:** `object_store` provides a common abstraction; provider SDKs expose vendor-specific capabilities. Do not add an abstraction if one provider-specific API is all the application needs.
- **Metrics:** evaluate `metrics`, Prometheus clients, or the project's OpenTelemetry stack. Avoid duplicate metrics pipelines.
- **Templates:** `askama` is useful when compile-time template checking is desired.
- **Passwords and secrets:** use maintained, audited implementations such as `argon2`, `zeroize`, and `secrecy` where appropriate. Never design cryptographic primitives yourself.
- **JWT/JWS:** select a crate only after checking algorithm support, key handling, validation defaults, and advisory history. Treat token parsing and authorization as separate concerns.
- **Parallel iterators:** `rayon` is effective for CPU-bound data parallelism outside async executors.
- **Concurrent maps:** `dashmap` can help in specific read/write patterns, but a mutex around a standard map may be simpler and faster enough. Measure before adding complexity.
- **Channels and scoped concurrency:** use the runtime's channels in async applications; `crossbeam` remains useful for synchronous concurrency.
- **Iterator helpers:** `itertools` is valuable when it makes transformations clearer rather than merely shorter.
- **Regular expressions:** `regex` is a reliable default when its supported syntax fits the task. Avoid regex for parsers that need nested grammar or detailed diagnostics.
- **Lazy initialization:** prefer `std::sync::LazyLock` or `OnceLock` when available for the target MSRV.
- **Testing:** start with the standard test framework. Consider `proptest` for invariants and parsers, `insta` for reviewed snapshots, `criterion` for benchmarking, and `mockall` only when interaction-based mocks are clearer than a fake.
- **Builders:** hand-written builders are often sufficient. Consider a derive crate only after checking generated API shape, diagnostics, maintenance, and compile-time impact.

## YAML caution

Do not default to `serde_yaml`; it is no longer maintained. Do not replace it with the first similarly named fork without reviewing soundness and maintenance. For new YAML work, evaluate currently maintained Serde-compatible implementations against:

- YAML specification coverage;
- parser safety and advisory history;
- duplicate-key behavior;
- tag and anchor support;
- round-trip or comment-preservation requirements;
- MSRV and target compatibility.

When the format is under your control, consider whether JSON, TOML, or a simpler purpose-built format reduces ambiguity and dependency risk.

## Dependency hygiene

- Prefer the standard library when it keeps the code clear.
- Add a dependency for a concrete capability, not because it appears on a generic stack list.
- Inspect default features before disabling them. `default-features = false` is useful only when the required feature set is understood; it is not an automatic optimization.
- Remember that Cargo features are additive across the dependency graph. Check for accidental runtime, TLS, allocator, or platform duplication.
- Centralize shared versions in `[workspace.dependencies]` when a workspace genuinely shares them.
- Run `cargo tree` and, when useful, `cargo tree -e features` before accepting a heavy or surprising graph.
- Use `cargo audit` and/or `cargo deny` according to project policy.
- Review outdated dependencies on a schedule, but do not upgrade merely to make every version newest. Read changelogs and preserve MSRV and behavior.
- Commit lockfiles for applications and binaries. Follow the repository's release policy for libraries.

## Evaluating an unfamiliar crate

Check these signals together rather than relying on downloads alone:

1. **Fit:** Does the crate solve the actual problem without forcing a large framework or abstraction?
2. **Maintenance:** Are releases, issue responses, and security advisories handled appropriately for the crate's maturity?
3. **Ownership:** Is there a sustainable maintainer team or organization, and is succession discussed?
4. **Documentation:** Do docs explain examples, limitations, safety assumptions, and feature flags?
5. **Compatibility:** Does it support the project's MSRV, targets, runtime, TLS backend, and feature combinations?
6. **Dependency graph:** Are transitive dependencies and build scripts proportionate to the value provided?
7. **API stability:** Is the public API mature enough for the project's expected upgrade cadence?
8. **Safety:** For unsafe, parsing, crypto, or FFI-heavy crates, inspect audits, advisories, fuzzing, and documented invariants.
9. **Alternatives:** Compare at least one credible alternative and the standard-library option.
10. **Exit cost:** Estimate how difficult replacement would be if maintenance stops.

Record non-obvious dependency decisions in an ADR, manifest comment, or pull-request rationale so future maintainers understand why the crate was chosen.
