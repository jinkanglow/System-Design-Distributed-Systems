# Worked example: repeated payment request

**Input:** `POST /payments` can be retried with the same request ID; database commit may succeed before HTTP response.

**Preconditions:** Determine which database owns the payment record, external PSP API semantics, unique business key, transaction isolation, and current retry behavior.

**State machine:** `NEW -> RESERVED -> PSP_PENDING -> SETTLED | FAILED | UNKNOWN -> RECONCILED`. `UNKNOWN` is not a failed payment.

**Invariant:** For one merchant and request ID, no more than one committed logical charge; settlement entries reconcile with PSP outcomes.

**Failure paths:** duplicate simultaneous requests; process crash after local commit; PSP success with lost response; webhook duplication; reconciliation crash.

**Decision:** Use DB unique `(merchant_id, request_id)` and atomic transition for local ownership; use PSP idempotency keys if supported, plus reconciliation. A database transaction alone cannot atomically commit an external PSP charge.

**Implementation pattern:** explicit payment state table, unique constraint, compare-and-set transition, durable PSP operation ID, callback deduplication and reconciliation job.

**Tests:** two concurrent requests with same key; retry after process restart; PSP mock success followed by network timeout; duplicate callback; different request IDs.

**Acceptance:** no duplicate logical charge in persisted state and PSP mock ledger; all UNKNOWN cases eventually reconciled or visibly flagged; tests executed and logged.

**Note:** This is an illustrative engineering design, not an assertion about any user's existing software.
