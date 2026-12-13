---
name: critical-thinking
description: When architecture options or bug explanations compete, use falsifiable reasoning and explicit counterexamples.
---
# Critical Thinking

## When to use
When architecture options or bug explanations compete, use falsifiable reasoning and explicit counterexamples.

## Procedure
1. Write the claim as a testable hypothesis, never as a preference. 2. Separate observation, inferred cause, unknown, and decision. 3. Enumerate at least two competing explanations and one counterexample to the leading explanation. 4. Identify the cheapest discriminating experiment, expected outcomes, and what would falsify the hypothesis. 5. Update the decision after evidence; record residual uncertainty. Do not use invented benchmarks or confidence scores.

Decision contract: hypothesis | alternatives | disconfirming evidence | test | observed result | revised decision.

Example: "Redis will fix P99" -> competing hypotheses: DB lock waits vs cache misses vs network retries. Collect traces and query wait metrics before adding cache.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Use native thinking-scientific-method for competing causes; stop when direct evidence localizes the cause.
Record observation that changes the decision; do not fabricate rival hypotheses.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
