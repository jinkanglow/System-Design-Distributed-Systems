# Example: payment capture (illustrative, not a claim about a real codebase)
Invariant: one authorized payment cannot create two successful captures for the same business operation.
Implementation candidates: unique (merchant_id, idempotency_key), atomic capture transition, transactional ledger write, deduplication response persistence. The exact constraints depend on gateway semantics.
Failure sequence: persist capture -> response lost -> client retries -> original result returned without a second capture.
Negative tests: 20 concurrent same-key requests, retry after timeout, process crash between gateway response and local persistence, reconciliation against gateway authoritative record.
Caveat: external gateway effects require reconciliation; a local unique constraint alone cannot guarantee external exactly-once execution.
