# Native lifecycle integration

Run from the unified package root with Python 3.10+ and Node 18+.
`python runtime/native.py audit` verifies every imported file against the supplied ZIP manifest. Archive comments identify claimed commits, not independently authenticated Git objects.
`python runtime/native.py install /absolute/new/plugin-directory` creates a separate Superpowers overlay, retaining native skills, hooks and agents. It also copies the native thinking and design plugins. Load those three plugin directories in Claude Code (e.g. `claude --plugin-dir PATH/superpowers --plugin-dir PATH/cc-thinking-skills --plugin-dir PATH/system-design-skills`); do not load a second Superpowers copy. Add the unified root as a plugin if desired for its existing 22 skills. Host compatibility has not been exercised. For other hosts follow upstream installation instructions; do not assume Claude hooks work there.

At native discovery / debugging / planning stages:
`python runtime/native.py stage discover /absolute/repo /absolute/external-state --language py`
This invokes native Archify check and incremental index. Cache is historical, not a fresh test. Use the report's source locations to inspect actual code. Native Archify skill is upstream/archify/archify/SKILL.md; use its documented CLI for diagrams and function investigation. Static dependencies are not runtime traces.

For independent read-only tasks: `python runtime/native.py stage parallel REPO STATE --tasks tasks.json`. JSON array entries: id, argv (array), read_only=true, depends (array), timeout. Trusted commands only; no sandbox, no parallel writes. Native Superpowers handles agent dispatch and worktree isolation.

> **⚠ Security boundary:** Parallel tasks run with your user account's full filesystem access. There is no OS-level sandbox, container, or capability restriction. Only pass argv arrays whose commands and arguments you have personally reviewed. A malicious or misconfigured command can read, write, or delete any file accessible to your user. Do not run untrusted third-party scripts via this interface.

Before completion: `python runtime/native.py stage verify REPO STATE --argv '["python","-B","-m","unittest","discover"]'`. Use project-specific tests; fresh execution is mandatory. Tests that write into the repository invalidate this conservative evidence check; redirect artifacts externally or use a clean disposable worktree. A passing command alone is not complete qualification.

For design: invoke native system-design and relevant building blocks, read upstream/system-design-primer/README.md as reference, and run `python runtime/runtime.py plan "TASK" --risk high` for candidate book mechanisms. For reasoning: invoke native thinking-model-router and relevant models (scientific-method, first-principles, red-team). Book cards remain source-review-required. No duplicate process workflow is required.

All upstream files remain unchanged; only installed overlay appends lifecycle guidance. This is agent-mediated integration, not enforced host execution. Never claim a skill was invoked without host evidence.

## v8.3 semantic evidence

> **⚠ Scope of evidence:** Semantic capture and impact analysis are static analysis tools. A passing impact report means the tool found no structural changes it expects to affect the mapped test IDs — it does not mean those tests pass, and it does not replace running them. Always run the full project test suite as the authoritative regression check. Never present a clean impact analysis as equivalent to a passing test run.

Before architecture-sensitive edits run `python runtime/semantic.py capture REPO EXTERNAL_BEFORE --languages py ts` (choose actual languages). After edits capture into EXTERNAL_AFTER. Run `python runtime/semantic.py impact EXTERNAL_BEFORE/semantic.json EXTERNAL_AFTER/semantic.json --risk high --mapping TEST_MAP.json`. Mapping is explicit file-to-test-ID arrays. Candidate tests never replace full regression. Use `semantic.py query REPO ENTRY QUESTION --function NAME` for native source orientation, and `semantic.py drift REPO BASE_SHA HEAD_SHA IR NEW_EXTERNAL_OUT` for authored architecture drift. Use `semantic.py bind REPO SNAPSHOT MECHANISM FILE LINE STATE INVARIANT TEST` to record a candidate mechanism binding. All captures may contain source text; keep external evidence private. Static evidence is not runtime proof. No automatic cross-language edges or book qualification.

## v8.4 collaboration preview
Use `python runtime/collaborate.py REPO NEW_EXTERNAL_STATE SPEC.json` for trusted local commands in independent detached Git worktrees. Spec keys: tasks (id, writes exact relative file paths, argv, optional resources/depends/timeout), edges (resolved file pairs from semantic snapshots, supplied by caller), contracts and regression (arrays of argv arrays). Conflicts block dispatch; dependent tasks require separate rounds on a new base. Candidate commits are cherry-picked into a detached integration worktree, never automatically merged into the original branch. Inspect report.json and review candidate before manual integration. Worktrees share Git metadata and are not security sandboxes; commands must be trusted. Retained worktrees require manual cleanup. `collaborate.cached_capture` reuses whole native snapshots only for unchanged content and environment identity; no per-file native incremental analysis. No actual agent CLI qualification or token accounting.
