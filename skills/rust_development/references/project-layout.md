# Project Layout and Cargo Setup

Choose the smallest structure that keeps responsibilities clear. Preserve an existing repository's layout unless reorganization is part of the task.

## Shape A — Small CLI or binary

```text
mytool/
├── Cargo.toml
├── src/
│   ├── main.rs           # parse arguments, call library code, choose exit status
│   ├── lib.rs            # testable application behavior
│   ├── cli.rs            # argument definitions
│   └── commands/
│       ├── mod.rs
│       └── import.rs
└── tests/
    └── cli.rs            # black-box binary tests when useful
```

```rust
use clap::Parser;

fn main() -> anyhow::Result<()> {
    let args = mytool::cli::Args::parse();
    mytool::run(args)
}
```

A tiny one-purpose binary does not need `lib.rs` merely to satisfy a rule. Add it when logic deserves isolated tests or reuse.

## Shape B — Library crate

```text
mylib/
├── Cargo.toml
├── README.md
├── src/
│   ├── lib.rs            # crate docs, modules, curated re-exports
│   ├── error.rs
│   └── client.rs
├── examples/
│   └── basic.rs
├── benches/
└── tests/
    └── public_api.rs
```

Guidance:

- Design through the public API, not the internal module tree.
- Re-export only the types users should depend on.
- Use `#![warn(missing_docs)]` or `#![deny(missing_docs)]` when the team is ready to maintain that contract.
- Keep examples compilable in CI.
- Avoid runtime-specific dependencies in reusable libraries unless runtime integration is the library's purpose.

## Shape C — Single-crate service

Start here for many new services. Split into workspace crates only when boundaries become valuable.

```text
service/
├── Cargo.toml
├── Cargo.lock
├── rust-toolchain.toml
├── migrations/
├── src/
│   ├── main.rs           # startup, composition, process lifecycle
│   ├── lib.rs
│   ├── config.rs
│   ├── telemetry.rs
│   ├── domain/
│   │   ├── mod.rs
│   │   ├── ids.rs
│   │   ├── model.rs
│   │   └── errors.rs
│   ├── application/
│   │   ├── mod.rs
│   │   └── orders.rs     # use cases and consumer-owned traits
│   ├── adapters/
│   │   ├── mod.rs
│   │   ├── postgres.rs
│   │   └── outbox.rs
│   └── api/
│       ├── mod.rs
│       ├── orders.rs
│       └── error_map.rs
└── tests/
    └── smoke.rs
```

Module boundaries can enforce most architectural intent without the overhead of multiple crates. Move to a workspace when separate crates improve dependency control, build isolation, ownership, reuse, or deployment.

## Shape D — Layered workspace service

Use this shape when the service has meaningful adapter boundaries, multiple binaries, reusable business crates, or a team that benefits from compile-time dependency enforcement.

```text
service/
├── Cargo.toml
├── Cargo.lock
├── rust-toolchain.toml
├── deny.toml
├── Dockerfile
├── .github/
│   └── workflows/
│       └── ci.yml
└── crates/
    ├── order-core/                # model and business rules; no web/DB/runtime coupling
    │   └── src/
    │       ├── lib.rs
    │       ├── ids.rs
    │       ├── model.rs
    │       ├── events.rs
    │       └── errors.rs
    ├── order-application/         # use cases and consumer-owned ports
    │   └── src/
    │       ├── lib.rs
    │       └── orders.rs
    ├── store-postgres/            # SQLx implementation and migrations
    │   ├── migrations/
    │   └── src/
    │       └── lib.rs
    ├── event-outbox/              # durable relay and broker adapter
    │   └── src/
    │       └── lib.rs
    └── server/                    # Axum, config, telemetry, composition root
        └── src/
            ├── main.rs
            ├── config.rs
            ├── telemetry.rs
            └── api/
                ├── mod.rs
                ├── orders.rs
                └── error_map.rs
```

Dependency direction should be explicit:

```text
order-core <- order-application <- adapters <- server
```

The core crate should not depend on SQLx, Axum, Tokio channels, or a broker client. The application crate may define async ports without depending on a particular runtime. Adapter crates translate between external systems and application contracts.

Do not create one crate per folder or concept. Each crate adds manifests, compile units, visibility decisions, and release/versioning concerns.

## Workspace `Cargo.toml`

For a new Rust 2024 workspace:

```toml
[workspace]
members = [
    "crates/order-core",
    "crates/order-application",
    "crates/store-postgres",
    "crates/event-outbox",
    "crates/server",
]
resolver = "3"

[workspace.package]
edition = "2024"
# Set this to the oldest compiler actually tested and supported.
# Rust 1.85 is the minimum compiler for edition 2024.
rust-version = "1.85"
license = "Apache-2.0"

[workspace.dependencies]
anyhow = "1"
serde = { version = "1", features = ["derive"] }
thiserror = "2"
tracing = "0.1"
uuid = { version = "1", features = ["serde", "v4"] }

# Application/runtime dependencies belong here only when workspace members share them.
tokio = { version = "1", features = ["macros", "rt-multi-thread", "signal", "sync", "time"] }
sqlx = { version = "0.8", default-features = false, features = [
    "chrono",
    "postgres",
    "runtime-tokio-rustls",
    "uuid",
] }
```

Member manifests opt in explicitly:

```toml
[dependencies]
serde = { workspace = true }
thiserror = { workspace = true }
```

Do not copy version numbers blindly. Verify compatibility with the repository's MSRV, lockfile, security policy, and existing dependency graph.

## Module and naming conventions

- Follow the current repository's module style. New code may use `foo.rs` with `foo/` children, but existing `foo/mod.rs` layouts are valid.
- Keep items private by default. Use `pub(crate)` for internal cross-module access and bare `pub` for intentional API surface.
- Prefer explicit imports and curated root-level re-exports over large catch-all preludes.
- Constructors: `new` for infallible construction, `try_new` for validation, and `from_*` or `with_*` for meaningful alternatives.
- Conversions: `as_*` for cheap borrowed views, `to_*` for allocating or copying conversions, and `into_*` for consuming conversions.
- Traits should describe capabilities such as `Clock`, `OrderStore`, or `EventPublisher` rather than use `IThing` naming.
- Crates and modules use `snake_case`; types and traits use `UpperCamelCase`; constants use `SCREAMING_SNAKE_CASE`.

## Placement guidance

- Put pure model invariants close to model types.
- Put use-case orchestration and consumer-owned ports together.
- Put transport mapping at the transport boundary.
- Put migrations with the adapter that owns the schema.
- Put configuration parsing and telemetry setup in the binary/runtime crate.
- Keep infrastructure errors inside adapters; translate them into application-level errors at the port boundary.
- Keep one thin end-to-end smoke path, then test most behavior at lower layers.

## CI baseline

Adjust targets and features to the repository. A common GitHub Actions baseline is:

```yaml
name: ci

on:
  push:
  pull_request:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: dtolnay/rust-toolchain@stable
        with:
          components: rustfmt, clippy
      - uses: Swatinem/rust-cache@v2

      - run: cargo fmt --all --check
      - run: cargo clippy --workspace --all-targets -- -D warnings
      - run: cargo test --workspace

      - uses: taiki-e/install-action@cargo-audit
      - run: cargo audit
```

When every feature combination is compatible, add `--all-features` to Clippy and test commands. Otherwise use an explicit feature matrix. Mature projects may also add:

- `cargo deny check` for licenses, bans, and advisories;
- an MSRV job using the declared `rust-version`;
- a release build;
- `cargo semver-checks` for published libraries;
- integration services for database and broker adapters;
- platform-specific jobs when behavior differs across operating systems.
