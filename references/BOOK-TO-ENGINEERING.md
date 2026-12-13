# Mechanism → engineering decision → falsifiable test
These are original engineering interpretations, not copied book text.

| Source | Mechanism | Trigger | Decision | Test |
|---|---|---|---|---|
| Kleppmann, DDIA | isolation and write anomalies | concurrent state updates | transaction boundary, unique constraint, conditional write | two writers cannot violate invariant |
| Kleppmann, DDIA | replication and consistency | replicas/async readers | define read-after-write and stale-read bounds | delayed replica and failover test |
| Petrov, Database Internals | WAL, B-trees, LSM, recovery | storage design | access paths, durability, amplification | write/restart/compaction benchmark |
| OSTEP | virtualization, concurrency, persistence | worker concurrency and crashes | resource limits, synchronization, durability | race + kill/restart test |
| Vitillo, Understanding Distributed Systems | RPC uncertainty and idempotency | retries | request key and deduplication scope | timeout + retry + duplicate |
| Vitillo | cascading failures, overload | downstream slow | timeout budgets, backpressure, load shedding | injected delay and saturation |
| Tanenbaum & van Steen, Distributed Systems | logical clocks, consistency, fault tolerance | replicated state | ordering, fencing, failure model | stale leader and partition test |
| System Design Primer | component alternatives and tradeoffs | scaling need | compare smallest viable option | workload benchmark |

Always distinguish principle from proof. A book motivates a hypothesis; the repository and runtime tests decide whether the hypothesis fits.
