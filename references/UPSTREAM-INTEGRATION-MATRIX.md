# Upstream feature coverage and provenance

This project is an original integration framework, **not a vendored copy** of upstream repositories. No claim of line-by-line feature parity or code-level upstream integration is made without checking the pinned upstream revisions.

| Upstream | Intended capability | Local integration | Verification gap |
| --- | --- | --- | --- |
| obra/superpowers | skill-first lifecycle, planning, verification | using-system-design, implementation-planning, architecture-execution, runtime-verification | real Claude Code plugin integration and behavior parity |
| proyecto26/system-design-skills | architecture trade-offs and system design | constraint-reasoning, data-storage-engineering, distributed-protocols | upstream skill-by-skill diff |
| tjboudreaux/cc-thinking-skills | critical thinking for software decisions | critical-thinking, causal-debugging, DECISION-ENGINE | upstream technique-by-technique diff and outcome studies |
| donnemartin/system-design-primer | distributed design knowledge | references and domain skills | topic completeness against pinned revision |
| tt-a1i/archify | repository architecture discovery | architecture-repository-map, architecture-drift | actual Archify CLI/API invocation |
| Brendan Gregg, Systems Performance 2e | USE, RED, profiling, benchmark rigor | performance-engineering, benchmark-qualification, PERFORMANCE-PLAYBOOK | production instrumentation and real measurements |

Required before claiming full parity: fetch/pin commits, inspect licenses, inventory every upstream capability, map to tests, execute adapters, record omissions and deviations. Never silently claim a feature is implemented because its name appears in a markdown file.
