---
name: data-storage-engineering
description: Choose storage based on actual workload and engine behavior. Use when the agent is implementing or changing real software and this concern applies.
---
# Data Storage Engineering

## Trigger
Choose storage based on actual workload and engine behavior. Do not activate for unrelated work.

## Operating procedure
Use DDIA and Database Internals mechanisms: indexes and access paths, B-tree vs LSM write/read amplification, WAL, MVCC, compaction, replication, recovery, partition keys. For each proposed choice state query patterns, durability needs, isolation anomaly, operational burden, migration path, benchmark. Avoid database changes without evidence.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Trace query and write paths, transaction boundary, access pattern and recovery semantics.
Compare execution plan or measured workload before adding an index or changing storage.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
