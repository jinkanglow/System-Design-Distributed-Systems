# Source-to-engineering mechanism contract

Every rule must carry: source, trigger, non-trigger, mechanism, causal chain, decision alternatives, smallest discriminatory test, implementation target, falsification criterion, evidence path.

## Performance (Gregg, Systems Performance, chapter 2)
Trigger: measured latency, throughput, CPU, memory, disk or network regression.
Non-trigger: no workload or performance requirement.
Mechanism: resource USE (utilization, saturation, errors) and service RED (rate, errors, duration); use scientific method to falsify bottleneck hypotheses.
Chain: characterize workload -> baseline p50/p95/p99 and errors -> enumerate resource and service signals -> choose one hypothesis -> trace/profile -> modify minimal bottleneck -> repeat comparable benchmark -> check regression.
Never: infer CPU bottleneck from high response time alone; claim speedup without controlled before/after measurements.

## Correctness (DDIA, distributed systems)
Trigger: writes, retries, concurrent operations, network boundaries.
Chain: define invariant -> define transaction and authority boundary -> enumerate duplicate, reorder, crash, timeout -> choose isolation/idempotency/outbox as justified -> write failing tests -> implement -> run fault tests.
Never: claim exactly-once delivery from queue configuration alone.

## Reasoning (cc-thinking-skills)
Trigger: uncertain cause or costly irreversible design.
Chain: route to NONE, 1, or at most 3 complementary methods -> write competing hypotheses -> identify evidence and fastest discriminating test -> select least-complex valid solution -> record rejected alternatives.
Never: use all models for every task or substitute reasoning prose for code evidence.

## Workflow (Superpowers)
Chain: inspect -> clarify design -> approve -> plan precise file edits and tests -> isolate branch/worktree -> RED/GREEN/REFACTOR -> review -> verify -> finish.
Do not automatically execute destructive actions or push to shared branches.

## Architecture (system-design-skills, primer, archify)
Chain: quantify demand -> map current components -> derive bottleneck/consistency constraints -> choose simplest justified building blocks -> implement -> compare intended vs actual dependency graph -> record drift.
Architecture diagrams are evidence aids, not proof of runtime correctness.
