# Real Agent Engineering Benchmark — experimental harness

The harness supports paired baseline/skill runs against **the same starting tree**, with isolated workspaces, fixed issue prompts, independently held-out tests, run logs, and a JSON result. The included task is a **synthetic injected defect**, not a real repository issue.

## Run

```bash
python benchmark/runner.py --dry-run --output benchmark/results/precheck.json
python benchmark/runner.py --agent-command 'YOUR_AGENT_CLI --prompt {prompt} --workspace {workspace}' --repetitions 3 --output benchmark/results/experiment.json
python benchmark/report.py benchmark/results/experiment.json
```

`YOUR_AGENT_CLI` is a placeholder. Supply an installed autonomous coding-agent CLI that accepts these arguments or wrap it in an adapter. Agent commands execute locally with the permissions of the current user: use an isolated container or low-privilege account, never production credentials. Do not run untrusted repositories directly on your host.

## Protocol

1. Freeze model version, agent CLI, tool permissions, budgets, temperature, task, repository commit, and environment. Record them separately in experiment metadata.
2. Verify pre-fix tests: public PASS, hidden FAIL. Confirm that a known-good reference solution passes the hidden oracle before admitting a real task.
3. Run paired baseline/skill arms with identical constraints. Rotate order, repeat independent runs; never reuse a modified workspace.
4. Keep hidden tests and reference patches outside agent-visible trees. Restrict network access for public-issue tasks to limit solution leakage.
5. Score **correctness and regression** mechanically. Score complexity, test quality, causal reasoning, performance and security through preregistered rubrics and blinded human reviewers; do not equate lines changed with quality.
6. Report per-task results, confidence intervals and paired differences; label missing or invalid runs explicitly. Do not infer a performance improvement from a tiny sample.

## Real task admission

For each candidate real issue: immutable repository URL + commit; reproducible failing test; working clean environment; hidden functional oracle; existing regression suite; license and dependencies; human review for test validity and alternate correct fixes; risk of benchmark contamination. Public SWE-bench tasks are supplementary, not a substitute for fresh audited tasks.

## Limits

The harness does not provide a coding agent, Docker isolation, external model billing controls, automatic architecture scoring, or a real-task dataset. It deliberately reports no invented Agent scores.
