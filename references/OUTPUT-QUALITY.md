# Engineering output quality contract
Use only applicable gates. Native Superpowers owns execution; Archify owns static facts; CC Thinking owns hypothesis discrimination. Existing book cards are candidate mechanisms, not verified source arguments.

For each material decision record: requirement, repository observation (path and line), mechanism and applicability, alternatives and rejection condition, authoritative state/invariant, failure counterexample, minimal implementation, executable oracle, actual result, residual risk. For trivial changes use a short inline record, not a new document.

Reject an output if its architecture cannot be traced to actual code, its test only checks success status rather than the required effect, its performance claim changes the workload, or it treats a missing observation as proof. A blocked gate is a legitimate result. Never rewrite the test oracle merely to pass.

Example (illustrative): duplicate payment after lost response. A retry loop alone is insufficient. Locate durable request identity and transaction boundary; test two attempts with same key after committed write and lost response; assert one durable charge and consistent response. If an external provider is involved, inspect its idempotency contract; local uniqueness alone does not prove external exactly-once behavior.

Use upstream/cc-thinking-skills/skills/thinking-scientific-method/SKILL.md for unresolved causal alternatives; upstream/superpowers/skills/test-driven-development/SKILL.md for behavior changes; upstream/system-design-skills/skills/consistency-coordination/SKILL.md for replicated state. These are source paths in this package; use installed native equivalents when available.
