# Mechanism-Level Engineering Qualification (v7.1)

This directory distinguishes **TOC-located concepts**, **mechanism-specific engineering specifications**, and **executed engineering qualification**. They are different evidence levels.

- `source-locators.json`: 72 book TOC anchors. No unverified page numbers or invented quotations.
- `qualification-records.json`: 12 differentiated engineering specifications; 60 explicitly blocked for further review.
- `reviewed-dependency-edges.json`: 10 typed engineering links, replacing generic cross-domain claims for decision use. The 207 legacy heuristic edges remain in `knowledge/mechanisms/dependency-edges.json` for compatibility, but must not be treated as verified dependencies.
- `fixtures/`: deterministic, executable Python tests illustrating selected mechanisms, not real-repository repair evidence.

**Release gate:** a card cannot be called `source-verified` without a passage locator; cannot be called `implementation-verified` without a target-repository revision and failing/passing test evidence; cannot be called `agent-qualified` without controlled A/B runs.
