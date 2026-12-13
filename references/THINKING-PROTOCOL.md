# Thinking quality protocol

Inspired by the role of cc-thinking-skills; this is an independently written operational protocol, not a claim of source-level porting.

1. **Frame**: specify the decision, business consequence and invariant.
2. **Evidence**: cite repository paths, tests, traces, measurements; classify unknowns.
3. **Alternatives**: minimum two plausible causes or implementations, including a simpler option.
4. **Adversarial check**: strongest counterexample, failure path and falsification test.
5. **Experiment**: cheapest observable discriminating test.
6. **Commit**: decide with explicit trade-off and rollback.
7. **Verify**: run actual tests and inspect observed results.

Do not produce theatrical hidden reasoning. Produce concise, auditable decision artifacts.
