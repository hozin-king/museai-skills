# Architecture and Runtime Patterns

These patterns are options for applications that need the corresponding boundary. Adapt names and error types to the project; do not force these shapes onto small libraries, CLIs, embedded code, or repositories with an established alternative.

## 1. Consumer-owned async trait with explicit `Send` futures

A public async trait should make its future guarantees explicit. `OrderRepository: Send + Sync` constrains the repository value, but it does not by itself guarantee that every returned future is `Send`.

```rust
use std::future::Future;

/// Defined next to the service that consumes it.
pub trait OrderRepository: Send + Sync {
    type Tx: Send;

    fn begin(
        &self,
    ) -> impl Future<Output = Result<Self::Tx, StoreError>> + Send + '_;

    fn load_for_update<'a>(
        &'a self,
        tx: &'a mut Self::Tx,
        id: OrderId,
    ) -> impl Future<Output = Result<Option<Order>, StoreError>> + Send + 'a;

    fn save_in_tx<'a>(
        &'a self,
        tx: &'a mut Self::Tx,
        order: &'a Order,
    ) -> impl Future<Output = Result<(), StoreError>> + Send + 'a;

    fn append_outbox_event_in_tx<'a>(
        &'a self,
        tx: &'a mut Self::Tx,
        event: &'a OrderEvent,
    ) -> impl Future<Output = Result<(), StoreError>> + Send + 'a;

    /// Consuming `tx` prevents a committed transaction from being reused.
    fn commit(
        &self,
        tx: Self::Tx,
    ) -> impl Future<Output = Result<(), StoreError>> + Send + '_;
}
```

For crate-private traits where `Send` is irrelevant, native `async fn` in traits may be simpler. When dynamic dispatch is required, use the repository's established boxing or `async-trait` strategy deliberately and account for allocation and object-safety trade-offs.

## 2. Atomic state and outbox write

The service owns business rules and the transactional boundary. It creates the event once, writes both state and event in the same transaction, and returns after commit. It does not publish directly to a process-local channel.

```rust
pub struct OrderService<R> {
    repo: R,
}

impl<R> OrderService<R>
where
    R: OrderRepository,
{
    pub fn new(repo: R) -> Self {
        Self { repo }
    }

    pub async fn update(&self, cmd: UpdateOrder) -> Result<Order, OrderError> {
        let mut tx = self.repo.begin().await?;

        let current = self
            .repo
            .load_for_update(&mut tx, cmd.id)
            .await?
            .ok_or(OrderError::NotFound(cmd.id))?;

        if current.version != cmd.expected_version {
            return Err(OrderError::VersionConflict {
                expected: cmd.expected_version,
                actual: current.version,
                modified_by: current.updated_by,
                modified_at: current.updated_at,
            });
        }

        let next = current.apply(cmd)?;
        let event = OrderEvent::updated(&current, &next);

        self.repo.save_in_tx(&mut tx, &next).await?;
        self.repo
            .append_outbox_event_in_tx(&mut tx, &event)
            .await?;
        self.repo.commit(tx).await?;

        Ok(next)
    }
}
```

A durable relay must later read pending outbox rows, publish them, and mark them delivered or schedule a retry. Delivery is normally at-least-once, so consumers should be idempotent and events should have stable IDs. An immediate in-process notification may be added only as a latency optimization; it is not the reliability mechanism.

## 3. Layered errors and boundary mapping

```rust
#[derive(Debug, thiserror::Error)]
pub enum OrderError {
    #[error("order {0} not found")]
    NotFound(OrderId),

    #[error("version conflict: expected v{expected}, found v{actual}")]
    VersionConflict {
        expected: i32,
        actual: i32,
        modified_by: UserId,
        modified_at: chrono::DateTime<chrono::Utc>,
    },

    #[error("storage operation failed")]
    Store(#[from] StoreError),
}
```

Map application errors to HTTP or another transport in one boundary module:

```rust
impl From<&OrderError> for http::StatusCode {
    fn from(error: &OrderError) -> Self {
        match error {
            OrderError::NotFound(_) => Self::NOT_FOUND,
            OrderError::VersionConflict { .. } => Self::CONFLICT,
            OrderError::Store(_) => Self::INTERNAL_SERVER_ERROR,
        }
    }
}
```

Do not expose internal source details to clients. Log the source chain at the boundary with request or trace context.

## 4. Rollback-aware hand-written fake

A fake transaction stages writes. Only `commit` applies them to shared state, so a commit failure does not leave partially applied data behind.

```rust
#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashMap;
    use std::future::Future;
    use std::sync::atomic::{AtomicBool, Ordering};
    use std::sync::Mutex;

    #[derive(Default)]
    struct FakeTx {
        pending_order: Option<Order>,
        pending_events: Vec<OrderEvent>,
    }

    #[derive(Default)]
    struct FakeRepo {
        orders: Mutex<HashMap<OrderId, Order>>,
        events: Mutex<Vec<OrderEvent>>,
        fail_commit: AtomicBool,
    }

    impl FakeRepo {
        fn with_existing(order: Order) -> Self {
            let mut orders = HashMap::new();
            orders.insert(order.id, order);

            Self {
                orders: Mutex::new(orders),
                ..Self::default()
            }
        }

        fn fail_next_commit(&self) {
            self.fail_commit.store(true, Ordering::Release);
        }
    }

    impl OrderRepository for FakeRepo {
        type Tx = FakeTx;

        fn begin(
            &self,
        ) -> impl Future<Output = Result<Self::Tx, StoreError>> + Send + '_ {
            async { Ok(FakeTx::default()) }
        }

        fn load_for_update<'a>(
            &'a self,
            _tx: &'a mut Self::Tx,
            id: OrderId,
        ) -> impl Future<Output = Result<Option<Order>, StoreError>> + Send + 'a {
            async move {
                let orders = self.orders.lock().expect("fake orders mutex poisoned");
                Ok(orders.get(&id).cloned())
            }
        }

        fn save_in_tx<'a>(
            &'a self,
            tx: &'a mut Self::Tx,
            order: &'a Order,
        ) -> impl Future<Output = Result<(), StoreError>> + Send + 'a {
            async move {
                tx.pending_order = Some(order.clone());
                Ok(())
            }
        }

        fn append_outbox_event_in_tx<'a>(
            &'a self,
            tx: &'a mut Self::Tx,
            event: &'a OrderEvent,
        ) -> impl Future<Output = Result<(), StoreError>> + Send + 'a {
            async move {
                tx.pending_events.push(event.clone());
                Ok(())
            }
        }

        fn commit(
            &self,
            tx: Self::Tx,
        ) -> impl Future<Output = Result<(), StoreError>> + Send + '_ {
            async move {
                if self.fail_commit.swap(false, Ordering::AcqRel) {
                    return Err(StoreError::ConnectionLost);
                }

                if let Some(order) = tx.pending_order {
                    self.orders
                        .lock()
                        .expect("fake orders mutex poisoned")
                        .insert(order.id, order);
                }

                self.events
                    .lock()
                    .expect("fake events mutex poisoned")
                    .extend(tx.pending_events);

                Ok(())
            }
        }
    }

    #[tokio::test]
    async fn stale_update_reports_who_changed_it() {
        let repo = FakeRepo::with_existing(order_at_version(3));
        let service = OrderService::new(repo);

        let error = service
            .update(cmd_expecting_version(2))
            .await
            .expect_err("stale version should fail");

        assert!(matches!(
            error,
            OrderError::VersionConflict {
                expected: 2,
                actual: 3,
                ..
            }
        ));
    }

    #[tokio::test]
    async fn failed_commit_applies_neither_state_nor_event() {
        let original = order_at_version(1);
        let repo = FakeRepo::with_existing(original.clone());
        repo.fail_next_commit();
        let service = OrderService::new(repo);

        let result = service.update(valid_command_for(&original)).await;

        assert!(matches!(
            result,
            Err(OrderError::Store(StoreError::ConnectionLost))
        ));

        let stored = service
            .repo
            .orders
            .lock()
            .expect("fake orders mutex poisoned")
            .get(&original.id)
            .cloned();
        let events = service
            .repo
            .events
            .lock()
            .expect("fake events mutex poisoned")
            .clone();

        assert_eq!(stored, Some(original));
        assert!(events.is_empty());
    }
}
```

The fake proves service behavior, not database locking or SQL correctness. Test those in the adapter crate against a real database.

## 5. Durable outbox relay

The relay belongs in an adapter or runtime crate, not in a runtime-agnostic domain crate.

```rust
pub struct OutboxRelay<S, P> {
    store: S,
    publisher: P,
    batch_size: usize,
}

impl<S, P> OutboxRelay<S, P>
where
    S: OutboxStore,
    P: EventPublisher,
{
    pub async fn run(
        &self,
        mut shutdown: tokio::sync::watch::Receiver<bool>,
    ) -> Result<(), RelayError> {
        loop {
            tokio::select! {
                changed = shutdown.changed() => {
                    if changed.is_err() || *shutdown.borrow() {
                        return Ok(());
                    }
                }
                result = self.publish_one_batch() => {
                    result?;
                }
            }
        }
    }

    async fn publish_one_batch(&self) -> Result<(), RelayError> {
        let events = self.store.claim_pending(self.batch_size).await?;

        if events.is_empty() {
            tokio::time::sleep(std::time::Duration::from_millis(250)).await;
            return Ok(());
        }

        for event in events {
            match self.publisher.publish(&event).await {
                Ok(()) => self.store.mark_delivered(event.id).await?,
                Err(error) => {
                    self.store.record_failure(event.id, &error).await?;
                }
            }
        }

        Ok(())
    }
}
```

Production relays also need retry policy, lock leasing or `SKIP LOCKED`, observability, poison-message handling, and a retention policy. Preserve event IDs across retries.

## 6. Composition root

Concrete adapters and runtime concerns meet in the binary crate. Business services remain unaware of Axum, SQLx, Tokio channels, or the event broker.

```rust
#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let config = Config::load()?;
    telemetry::init(&config.telemetry)?;

    let pool = sqlx::PgPool::connect(&config.database_url).await?;
    let order_repo = PostgresOrderRepository::new(pool.clone());
    let order_service = OrderService::new(order_repo);

    let publisher = NatsPublisher::connect(&config.nats_url).await?;
    let relay = OutboxRelay::new(PostgresOutboxStore::new(pool), publisher);
    let (shutdown_tx, shutdown_rx) = tokio::sync::watch::channel(false);
    let relay_task = tokio::spawn(async move { relay.run(shutdown_rx).await });

    let listener = tokio::net::TcpListener::bind(config.addr).await?;
    let app = api::router(order_service);

    axum::serve(listener, app)
        .with_graceful_shutdown(async move {
            if let Err(error) = shutdown_signal().await {
                tracing::error!(%error, "failed to listen for shutdown signal");
            }
            let _ = shutdown_tx.send(true);
        })
        .await?;

    match tokio::time::timeout(std::time::Duration::from_secs(10), relay_task).await {
        Ok(Ok(Ok(()))) => {}
        Ok(Ok(Err(error))) => tracing::error!(%error, "outbox relay stopped with an error"),
        Ok(Err(error)) => tracing::error!(%error, "outbox relay task failed"),
        Err(_) => tracing::warn!("outbox relay did not stop before the deadline"),
    }

    telemetry::flush();
    Ok(())
}
```

If a project uses a structured-concurrency or cancellation-token library, follow that established lifecycle model instead of introducing a parallel one.

## 7. Typed configuration parsed once

Parse environment variables and files into a typed value during startup. Validate cross-field invariants before constructing services, and do not read environment variables throughout business code.

```rust
#[derive(serde::Deserialize)]
pub struct Config {
    pub addr: std::net::SocketAddr,
    pub database_url: String,
    pub nats_url: String,
    #[serde(default = "default_pool_size")]
    pub pool_size: u32,
    pub telemetry: TelemetryConfig,
}

impl Config {
    pub fn load() -> Result<Self, ConfigError> {
        let config = config::Config::builder()
            .add_source(config::File::with_name("config/default").required(false))
            .add_source(config::Environment::with_prefix("APP").separator("__"))
            .build()?
            .try_deserialize()?;

        validate_config(&config)?;
        Ok(config)
    }
}
```

Do not derive `Debug` for configuration types that contain credentials unless secret fields are redacted.

## 8. Actor pattern

An actor is useful when one task can naturally own mutable state and lock coordination is becoming difficult. It is not automatically better than a mutex for every shared value.

```rust
enum CacheMessage {
    Get {
        key: String,
        reply: tokio::sync::oneshot::Sender<Option<Value>>,
    },
    Put {
        key: String,
        value: Value,
    },
}

fn spawn_cache() -> tokio::sync::mpsc::Sender<CacheMessage> {
    let (sender, mut receiver) = tokio::sync::mpsc::channel(1024);

    tokio::spawn(async move {
        let mut store = std::collections::HashMap::new();

        while let Some(message) = receiver.recv().await {
            match message {
                CacheMessage::Get { key, reply } => {
                    let value = store.get(&key).cloned();
                    let _ = reply.send(value);
                }
                CacheMessage::Put { key, value } => {
                    store.insert(key, value);
                }
            }
        }
    });

    sender
}
```

Define queue capacity, send timeouts, shutdown behavior, and what callers should do when the actor is unavailable.

## 9. Graceful shutdown without `unwrap`

```rust
async fn shutdown_signal() -> std::io::Result<()> {
    #[cfg(unix)]
    {
        use tokio::signal::unix::{signal, SignalKind};

        let mut terminate = signal(SignalKind::terminate())?;

        tokio::select! {
            result = tokio::signal::ctrl_c() => result?,
            _ = terminate.recv() => {}
        }
    }

    #[cfg(not(unix))]
    tokio::signal::ctrl_c().await?;

    tracing::info!("shutdown signal received");
    Ok(())
}
```

After receiving the signal, stop accepting new work, notify background tasks, wait for in-flight work with a deadline, and flush telemetry. Decide explicitly whether signal-listener failure should terminate the process or keep it running.

## 10. Builder for optional configuration

Use a builder when there are many optional settings, order-independent configuration, or validation that benefits from one construction point. A direct constructor is clearer for a few required arguments.

```rust
pub struct ServerBuilder {
    port: u16,
    timeout: std::time::Duration,
    tls: Option<TlsConfig>,
}

impl ServerBuilder {
    pub fn port(mut self, port: u16) -> Self {
        self.port = port;
        self
    }

    pub fn timeout(mut self, timeout: std::time::Duration) -> Self {
        self.timeout = timeout;
        self
    }

    pub fn tls(mut self, tls: TlsConfig) -> Self {
        self.tls = Some(tls);
        self
    }

    pub fn build(self) -> Result<Server, ConfigError> {
        if self.port == 0 {
            return Err(ConfigError::InvalidPort);
        }

        Ok(Server {
            port: self.port,
            timeout: self.timeout,
            tls: self.tls,
        })
    }
}
```

Use a derive-based builder only after checking that the dependency is maintained and its generated API matches the project's needs.

## 11. Newtype ID

```rust
macro_rules! id_type {
    ($name:ident) => {
        #[derive(
            Debug,
            Clone,
            Copy,
            PartialEq,
            Eq,
            Hash,
            serde::Serialize,
            serde::Deserialize,
        )]
        #[serde(transparent)]
        pub struct $name(uuid::Uuid);

        impl $name {
            pub fn new() -> Self {
                Self(uuid::Uuid::new_v4())
            }
        }

        impl std::fmt::Display for $name {
            fn fmt(&self, formatter: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                self.0.fmt(formatter)
            }
        }

        impl std::str::FromStr for $name {
            type Err = uuid::Error;

            fn from_str(value: &str) -> Result<Self, Self::Err> {
                value.parse().map(Self)
            }
        }

        impl From<uuid::Uuid> for $name {
            fn from(value: uuid::Uuid) -> Self {
                Self(value)
            }
        }
    };
}

id_type!(OrderId);
id_type!(UserId);
```

Add `Default` only if a randomly generated ID is a semantically valid default. Expose the inner UUID only when an adapter genuinely needs it.
