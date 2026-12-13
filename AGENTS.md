# Agent instructions

For system design or defect repair, inspect `knowledge/qualification/qualification-records.json` before proposing changes. Select relevant mechanism by id; check preconditions and applicability boundary; specify state transitions and invariant; reproduce failure; choose minimal implementation; execute deterministic tests; attach evidence. If status is `not-yet-qualified`, do not represent the generic v7 card as an approved engineering recipe. Legacy 207 heuristic dependencies are discovery-only. Run `python scripts/qualify_mechanisms.py --json` to inspect coverage. Do not claim full source verification or agent effectiveness from package unit tests.

## v7.4 evidence policy

Do not describe lexical source matches as verified claims. Do not describe a synthetic Git fixture or mock repair as a real open-source Agent success. Require the pre-fix failing reproduction, original passing regression, actual agent execution, post-fix tests, unchanged oracle, and independent provenance review before claiming a qualified external repository repair. See README-V7.4.md.

## v8 preview
Run `python runtime/runtime.py plan "TASK" --risk medium` before selecting native skills. Inspect the actual listed files; missing upstreams are blockers, not successful integrations. Treat book mechanisms as unverified candidates.

## v8.1 acceleration
Follow the updated using-system-design, architecture-repository-map, implementation-planning and runtime-verification skills. Use external stores. Trusted commands only: read-only declarations are not sandbox enforcement. Final verification must be fresh.

## v8.2 native integration
Use native Superpowers as master workflow. See `integration/LIFECYCLE.md` for install and stage commands. Invoke native CC Thinking and System Design Skills when relevant; use native Archify for static analysis. Do not substitute cached evidence for final verification. Keep original upstream trees unchanged.

For independent implementation tasks, consult integration/LIFECYCLE.md v8.4 collaboration preview. Use declared write scopes, semantic dependency edges and shared resources; block conflicts and require fresh contract and regression checks. Do not merge unreviewed candidates or claim real-agent qualification from scripted commands.

## v8.5 multi-wave execution
For trusted local tasks with explicit dependencies, use `python runtime/adaptive.py REPO NEW_EXTERNAL_STORE SPEC`. Supply environment identity, explicit write scopes, dependency edges, contracts and regression commands. Each wave must pass fresh checks before advancing the detached base. Never treat a candidate as merged or a local command as a qualified agent. Retain worktrees for inspection; no automatic recovery or cleanup is provided.

## v8.6 output quality
Apply references/OUTPUT-QUALITY.md and the selected skill-specific output gate. Do not add ceremony for trivial changes. Quality is demonstrated by behavior and independent oracles, not filled templates.
