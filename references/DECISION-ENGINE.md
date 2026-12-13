# Engineering decision engine

For any nontrivial change, produce an auditable decision record:

1. **Observation**: exact code paths, tests, metrics, data contracts and deployment constraints observed. Do not confuse a requirement with an observed fact.
2. **Invariants**: statements that must remain true under concurrency, retries, process crashes and partial network failure. Make each testable.
3. **Competing hypotheses**: at least two explanations when debugging; name a discriminating experiment, not just supporting evidence.
4. **Alternatives**: simplest adequate solution first; compare correctness, operational cost, migration/rollback, latency and maintenance.
5. **Mechanism chain**: input event → state transition → durable side effect → observable result; identify the exact failure window.
6. **Experiment**: run a test that would fail under the rejected hypothesis; include command, exit status and artifacts.
7. **Decision**: implement minimal justified design; avoid new services or frameworks without demonstrated necessity.
8. **Disconfirmation**: state what result would overturn the design choice and what should be monitored.

Use first-principles reasoning to expose constraints, causal reasoning for defects, second-order effects for operational risk, inversion for failure scenarios, and expected-value thinking for reversible vs irreversible choices. These are task-selective prompts, not mandatory verbose essays. Never substitute plausible reasoning for executed evidence.
