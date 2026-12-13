# Performance diagnosis playbook

Based on mechanisms discussed in Brendan Gregg, *Systems Performance*, 2nd edition (methodologies, applications, CPUs, memory, storage, network, cloud, benchmarking). This is an original engineering adaptation, not a reproduction.

1. Define workload, SLO, baseline, environment, load generator, sample size, warm-up, and error budget.
2. Apply **RED** to request-serving components: Rate, Errors, Duration distributions (P50/P95/P99).
3. Apply **USE** to resources: Utilization, Saturation, Errors. Inspect CPU runnable queue, memory pressure, disk queue/service time, network retransmits, connection pools and cgroup throttling as relevant.
4. Form mutually distinguishable hypotheses: CPU-bound, lock contention, database wait, queueing, external dependency, GC, IO or network.
5. Collect profiles/traces with minimal observer overhead; use CPU and off-CPU profiles where appropriate.
6. Compare equivalent workloads before and after changes. Record confidence limits and variance, not only best-case throughput.
7. Validate correctness and error rates at the same load. A faster implementation that drops work is a regression.
8. Report NOT_MEASURED when there is no executable performance environment. Never infer throughput from algorithmic complexity alone.

No universal 60% utilization threshold or absolute P99 target applies to all systems. Resource saturation depends on workload and queueing dynamics.
