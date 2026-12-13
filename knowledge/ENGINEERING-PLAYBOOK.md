# Mechanism-to-Code Operating Protocol

1. Inspect repository, tests, dependency graph and recent failures. Do not infer architecture from folder names.
2. Select task family from `TASK-ROUTING.json`; load only matching mechanism cards.
3. State **observed fact**, **hypothesis**, **alternative hypothesis**, **unknown** separately.
4. Convert mechanism into a falsifiable prediction; reproduce failing behavior before editing.
5. Compare at least two implementation options; choose the least complex one that satisfies invariants.
6. Implement one bounded change; include database migration and rollback when relevant.
7. Run original tests, adversarial tests and (for performance claims) representative load measurements.
8. Record commands, exit codes, logs, environment, and unverified limitations. Never mark a test as passed without running it.
9. If a failure persists, update hypothesis using evidence, not additional speculative abstractions.

## CC Thinking role
Thinking routines are **operators**, not generic prose.
- First-principles: identify constraints and state invariants; reject architecture by popularity.
- Causal analysis: locate the earliest divergence between expected and observed behavior.
- Counterfactual: specify what would happen if the suspected cause were absent.
- Adversarial review: construct a concrete event sequence that violates a proposed design.
- Reversibility: favor reversible changes when evidence is weak; define migration/rollback.
- Scientific method: prediction, experiment, observed result, revised model.

## Upstream role boundaries
- obra/superpowers: orchestration, design/plan/execute/verify workflow reference.
- proyecto26/system-design-skills: design reasoning and tradeoff reference.
- tjboudreaux/cc-thinking-skills: thinking operators and critical challenge reference.
- donnemartin/system-design-primer: architecture pattern and scaling reference.
- tt-a1i/archify: repository structure analysis adapter target; do not claim its CLI works until installed and tested.

This package does not redistribute upstream repository source code or copyrighted book contents.
