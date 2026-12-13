# Routing contract
Feature: discovery -> constraint-reasoning -> invariant-design -> implementation-planning -> architecture-execution -> architecture-drift -> runtime-verification.
Bug: discovery -> failure-modeling -> architecture-execution -> runtime-verification.
Database: discovery -> data-storage-engineering -> invariant-design -> execution -> verification.
Distributed system: discovery -> distributed-protocols -> failure-modeling -> verification.
Performance: discovery -> capacity-and-resources -> execution -> benchmark.
Security: always consider authn, authz, input validation, secrets, tenancy, audit; do not pretend this package is a substitute for a security audit.

## v3 routing additions
- `critical-thinking`: When architecture options or bug explanations compete, use falsifiable reasoning and explicit counterexamples.
- `causal-debugging`: Use when defects are intermittent, distributed, or multi-layer and the root cause is not demonstrated.
- `architecture-alternatives`: Use when selecting architecture patterns or deciding whether to add infrastructure.
- `performance-engineering`: Use when latency, throughput, CPU, memory, storage, or network performance is a requirement or reported defect.
- `workload-and-capacity`: Use for capacity planning, resource sizing, and scalability claims.
- `fault-injection-verification`: Use when code handles retries, external APIs, queues, persistence, or concurrent workers.
- `architecture-repository-map`: Use when onboarding an unfamiliar codebase or before changing subsystem boundaries.
- `benchmark-qualification`: Use to substantiate performance improvements or regressions before completion.
