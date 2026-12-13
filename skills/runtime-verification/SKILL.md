---
name: runtime-verification
description: Prove software behavior with reproducible commands. Use when the agent is implementing or changing real software and this concern applies.
---
# Runtime Verification

## Trigger
Prove software behavior with reproducible commands. Do not activate for unrelated work.

## Operating procedure
Run unit, integration, concurrency, crash/restart and performance tests as applicable. Capture command, exit status, environment, timestamp, expected vs observed, artifacts. Mark PASS, FAIL, NOT_RUN separately. A passing unit test does not prove distributed recovery. Block completion claims if required gates unverified.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Evidence reuse
Use the v8.1 cache only for deterministic checks with a fingerprint covering toolchain, dependencies, fixtures and external inputs. Never reuse for live services, time-sensitive tests, performance measurements or final release verification. Report cache hits as historical; rerun when environment identity is uncertain. Failed and timed-out checks are not cached.

## Semantic evidence (v8.3)
Use `runtime/semantic.py` as documented in `integration/LIFECYCLE.md`. Preserve unresolved edges and candidate status; never skip fresh full regression based on static impact.

## Output quality gate (v8.6)
Use native verification-before-completion; rerun required tests on final candidate.
Record exact command, exit code, observed assertion and untested behavior.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
