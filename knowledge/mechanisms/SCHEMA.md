# Mechanism card v7 contract

Each card contains the original v6 fields plus `engineering_category`, `eight_layers` (preconditions, state_transitions, invariants, failure_paths, technical_decisions, implementation_patterns, test_cases, acceptance_criteria), `dependencies`, `provenance`, and `execution_status`.

## Truth contract
- The eight layers are **engineering operationalizations**, not direct quotations from the books.
- Cross-book dependency edges are **heuristic complements**, not verified theoretical entailments.
- `NOT_RUN` means no runtime execution is claimed.
- The agent must instantiate generic statements with repository paths, concrete state variables, failing reproduction, and observed test output before claiming success.
- If preconditions do not apply, skip the card; do not force an architecture.
