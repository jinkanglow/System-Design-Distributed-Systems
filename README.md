<div align="center">

# System Design Superpowers

### Understand the system. Make better decisions. Build reliable software.

An integrated engineering toolkit for AI coding agents — combining repository intelligence, system design, causal reasoning, implementation workflows, and behavioral verification.

![Version](https://img.shields.io/badge/version-8.6%20Quality-2563eb) ![Status](https://img.shields.io/badge/status-preview-orange) ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Node](https://img.shields.io/badge/Node.js-18%2B-339933) ![Skills](https://img.shields.io/badge/local%20skills-22-64748b)

[Quick start](#quick-start) · [Architecture](#how-it-works) · [Skills](#skill-catalog) · [Examples](#practical-workflow) · [Limitations](#qualification-status)

</div>

---

## Why System Design Superpowers?

Coding agents can produce a working patch without understanding the transaction, dependency, or failure boundary it changes. A passing unit test may still leave a system vulnerable to duplicate payments, lost updates, stale cache entries, or incompatible interfaces.

System Design Superpowers brings five existing open-source projects into one engineering workflow, supported by 22 local skills and 72 candidate mechanisms derived from six engineering books. Its purpose is to help an agent understand the relevant system before changing it, choose an appropriate mechanism, and verify the resulting behavior.

| Understand | Decide | Build | Verify |
| :--- | :--- | :--- | :--- |
| Inspect actual code and dependencies | Compare mechanisms and trade-offs | Make scoped, test-driven changes | Check invariants and fresh regression results |

> **Design principle:** Understand the wider system, modify only what the task requires, and verify that the resulting software still behaves correctly.

## What you get

- **Repository intelligence:** native Archify static analysis, semantic snapshots, dependency impact candidates and architecture drift adapters.
- **Engineering reasoning:** competing hypotheses, constraints, failure models and explicit design trade-offs.
- **Implementation workflow:** native Superpowers planning, test-driven development, debugging and review.
- **Multi-task coordination:** isolated Git worktrees, declared write scopes, dependency-aware execution waves and verified candidate commits.
- **Output quality:** domain-specific decision gates across all 22 local skills, emphasizing actual business behavior over documentation volume.

## How it works

```mermaid
flowchart TD
    A[Engineering task] --> B[Superpowers workflow]
    B --> C[Archify repository intelligence]
    C --> D[CC Thinking reasoning]
    D --> E[System Design Skills + Primer]
    F[Book mechanism cards] --> E
    E --> G[Scoped implementation]
    G --> H[Behavioral tests and regression]
    H --> I{Evidence sufficient?}
    I -->|No| D
    I -->|Yes| J[Candidate for review]
```

This diagram describes the intended agent-mediated workflow, not an automatically enforced host pipeline.

### Five upstream projects, distinct responsibilities

| Project | Responsibility |
| --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Master development workflow, TDD, debugging and review |
| [Archify](https://github.com/tt-a1i/archify) | Static code facts, module relationships and architecture analysis |
| [CC Thinking Skills](https://github.com/tjboudreaux/cc-thinking-skills) | Causal reasoning, hypothesis discrimination and decision analysis |
| [System Design Skills](https://github.com/proyecto26/system-design-skills) | Architecture decisions and distributed-system building blocks |
| [System Design Primer](https://github.com/donnemartin/system-design-primer) | Reference patterns and system design knowledge |

Original upstream source trees are preserved. Installation creates a separate Superpowers overlay with lifecycle guidance rather than rewriting upstream sources.

## Quick start

### 1. Prerequisites

Python 3.10+, Node.js 18+ (for Archify), Git (for collaboration), and a compatible coding-agent host. Run the following commands from the extracted project root. Use absolute paths and replace placeholders with your own directories.

### 2. Audit and install

```sh
python runtime/native.py audit
python runtime/native.py install /absolute/new/plugin-directory
```

The installation destination must not already exist. The audit compares imported files against the supplied manifest; it does not independently authenticate upstream Git history.

### 3. Load the native plugins

Example for Claude Code, following the bundled lifecycle instructions:

```sh
claude --plugin-dir /absolute/new/plugin-directory/superpowers \
  --plugin-dir /absolute/new/plugin-directory/cc-thinking-skills \
  --plugin-dir /absolute/new/plugin-directory/system-design-skills
```

Do not load another Superpowers copy simultaneously. The unified root can also be loaded for its local skills where supported. Actual host compatibility has not yet been qualified; for other hosts, consult upstream installation instructions rather than assuming Claude hooks are portable.

### 4. Inspect a project

```sh
python runtime/native.py stage discover /absolute/project /absolute/external-state --language py
```

Choose the language appropriate to the project. Keep analysis output outside the repository and private: semantic evidence can contain source text.

See [native lifecycle integration](integration/LIFECYCLE.md) for detailed commands and constraints.

## Practical workflow

### Example: fix duplicate payments after a timeout

An illustrative engineering task, not a measured agent result:

```text
Fix duplicate charges when a client retries after a lost response.
Preserve the existing API. Identify authoritative payment state,
transaction boundaries and the external provider's idempotency contract.
Add tests for concurrent retries and a lost response after commit.
```

The intended workflow is to locate the actual payment path, identify the failure window, compare viable fixes, implement the smallest correct change and assert durable effects rather than merely checking HTTP status codes.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Payment service
    participant D as Durable state
    C->>S: Request K001
    S->>D: Commit payment and request identity
    Note over C,S: Response lost
    C->>S: Retry K001
    S->>D: Recover prior result
    S-->>C: Existing result
```

A local uniqueness constraint alone does not establish exactly-once behavior at an external provider. The external contract must also be examined.

### Inspect change impact

```sh
python runtime/semantic.py capture REPO EXTERNAL_BEFORE --languages py ts
# Make the intended code change.
python runtime/semantic.py capture REPO EXTERNAL_AFTER --languages py ts
python runtime/semantic.py impact EXTERNAL_BEFORE/semantic.json EXTERNAL_AFTER/semantic.json --risk high --mapping TEST_MAP.json
```

Use actual languages and a JSON mapping from relative file paths to test-ID arrays. Impact results prioritize candidate tests; they never replace full regression.

### Verify before completion

```sh
python runtime/native.py stage verify REPO STATE --argv '["python","-B","-m","unittest","discover"]'
```

Replace the example test command with the project's real verification suite. Redirect generated artifacts outside the repository where necessary for the conservative source-mutation check.

## Multi-task engineering runtime

```mermaid
flowchart TD
    A[Clean base commit] --> B[Dependency and conflict planning]
    B --> C[Worktree A]
    B --> D[Worktree B]
    C --> E[Integration worktree]
    D --> E
    E --> F[Fresh contracts and regression]
    F -->|Pass| G[Verified candidate commit]
    F -->|Fail| H[Blocked report]
    G --> I[Next execution wave or manual review]
```

```sh
python runtime/adaptive.py REPO NEW_EXTERNAL_STATE tasks.json
```

Example specification (replace commands and paths with real project-specific values):

```json
{
  "tasks": [
    {"id": "a", "writes": ["module_a.py"], "argv": ["python", "/tools/task_a.py"]},
    {"id": "b", "writes": ["module_b.py"], "depends": ["a"], "argv": ["python", "/tools/task_b.py"]}
  ],
  "edges": [],
  "contracts": [["python", "-B", "-m", "unittest", "tests.test_contracts"]],
  "regression": [["python", "-B", "-m", "unittest", "discover"]],
  "environment": "project-toolchain-v1",
  "risk": "medium",
  "workers": 4
}
```

Supply real dependency edges and shared resources; an empty edge list is only illustrative. Each verified wave advances a detached anchor commit. The original branch is not automatically merged. Inspect `report.json` and review the candidate before integration.

> **Safety:** Run trusted commands only. Git worktrees share Git metadata and are not security sandboxes. Worktrees are retained for inspection; automatic crash recovery and cleanup are not implemented.

## Skill catalog

<details open>
<summary><b>Architecture & delivery</b> — 8 skills</summary>

| Skill | Purpose |
| --- | --- |
| [using-system-design](skills/using-system-design/SKILL.md) | Select the relevant skills |
| [architecture-discovery](skills/architecture-discovery/SKILL.md) | Trace real system behavior |
| [architecture-alternatives](skills/architecture-alternatives/SKILL.md) | Compare feasible designs |
| [architecture-repository-map](skills/architecture-repository-map/SKILL.md) | Map code and dependency evidence |
| [architecture-drift](skills/architecture-drift/SKILL.md) | Identify architecture deviations |
| [architecture-review](skills/architecture-review/SKILL.md) | Review decisions and counterexamples |
| [architecture-execution](skills/architecture-execution/SKILL.md) | Translate design into scoped changes |
| [implementation-planning](skills/implementation-planning/SKILL.md) | Define tasks and acceptance conditions |

</details>
<details>
<summary><b>Reasoning & correctness</b> — 4 skills</summary>

| Skill | Purpose |
| --- | --- |
| [constraint-reasoning](skills/constraint-reasoning/SKILL.md) | Convert requirements into constraints |
| [critical-thinking](skills/critical-thinking/SKILL.md) | Discriminate competing explanations |
| [causal-debugging](skills/causal-debugging/SKILL.md) | Isolate causal mechanisms |
| [invariant-design](skills/invariant-design/SKILL.md) | Define legal states and transitions |

</details>
<details>
<summary><b>Systems & reliability</b> — 5 skills</summary>

| Skill | Purpose |
| --- | --- |
| [data-storage-engineering](skills/data-storage-engineering/SKILL.md) | Transactions, query paths and recovery |
| [distributed-protocols](skills/distributed-protocols/SKILL.md) | Retries, coordination and fencing |
| [concurrency-and-os](skills/concurrency-and-os/SKILL.md) | Shared state and concurrency correctness |
| [failure-modeling](skills/failure-modeling/SKILL.md) | Failure windows and recovery boundaries |
| [fault-injection-verification](skills/fault-injection-verification/SKILL.md) | Test failure and recovery behavior |

</details>
<details>
<summary><b>Performance & qualification</b> — 5 skills</summary>

| Skill | Purpose |
| --- | --- |
| [capacity-and-resources](skills/capacity-and-resources/SKILL.md) | Resource constraints and saturation |
| [workload-and-capacity](skills/workload-and-capacity/SKILL.md) | Workload shape and service demand |
| [performance-engineering](skills/performance-engineering/SKILL.md) | Comparable performance measurement |
| [runtime-verification](skills/runtime-verification/SKILL.md) | Fresh execution evidence |
| [benchmark-qualification](skills/benchmark-qualification/SKILL.md) | Controlled engineering experiments |

</details>

## Knowledge foundation

| Reference book | Engineering focus |
| --- | --- |
| Designing Data-Intensive Applications — Martin Kleppmann | Data models, replication and transactions |
| Database Internals — Alex Petrov | Storage engines and distributed data |
| Operating Systems: Three Easy Pieces — Arpaci-Dusseau & Arpaci-Dusseau | Virtualization, concurrency and persistence |
| Understanding Distributed Systems — Roberto Vitillo | Communication, reliability and coordination |
| Distributed Systems, 4th ed. — van Steen & Tanenbaum | Distributed-system mechanisms |
| Systems Performance, 2nd ed. — Brendan Gregg | Workload analysis and performance methodology |

The 72 mechanism cards are candidate engineering guidance. Original-source argument review remains incomplete; the books themselves are not redistributed.

## Output quality contract

For material decisions, connect repository observations to mechanism applicability, alternatives, invariants, failure counterexamples, implementation, executable tests and actual results. Use lightweight inline records for trivial changes rather than generating unnecessary documents.

Read the [engineering output quality contract](references/OUTPUT-QUALITY.md).

## Repository layout

```text
.
├── AGENTS.md          # Agent guidance
├── skills/            # 22 local engineering skills
├── upstream/          # Five original source trees
├── knowledge/         # Candidate mechanism cards
├── integration/       # Lifecycle guidance and source manifest
├── runtime/           # Analysis, caching and coordination
├── references/        # Engineering contracts and references
├── benchmark/         # Experiment tools and fixtures
├── qualification_lab/ # Qualification assets
├── scripts/           # Validation and maintenance utilities
└── tests/             # Automated regression tests
```

| Runtime entry point | Responsibility |
| --- | --- |
| `native.py` | Audit, overlay installation and lifecycle commands |
| `accelerate.py` | Incremental Python index, historical cache and read-only scheduling |
| `semantic.py` | Native semantic capture, impact candidates and query/drift adapters |
| `collaborate.py` | Scoped worktree collaboration and integration |
| `adaptive.py` | Multi-wave execution and risk-based concurrency |
| `runtime.py` | Candidate mechanism planning |

## Qualification status

**Current release: v8.6 Quality Preview.** Implemented functionality is not equivalent to demonstrated improvement in agent output.

| Capability | Evidence boundary |
| --- | --- |
| Native source integration | Manifest audit available |
| Semantic capture | Python and TypeScript fixtures previously tested |
| Multi-wave collaboration | Scripted Git tasks previously tested, not real agents |
| Output quality gates | Added to 22 local skills; targeted checks previously passed |
| Full final regression | Not completed for the Quality Edition |
| Native file-level semantic incrementality | Not implemented; whole-snapshot reuse only |
| Crash recovery / automatic cleanup | Not implemented |
| Real agent host execution and paired benchmark | Not qualified |
| Book original-source audit | Incomplete |

Static dependencies are not runtime traces. Caller-supplied conflict information is incomplete and is not automatically refreshed between waves. Historical cache results are not fresh verification. The environment fingerprint cannot capture arbitrary external state.

To run the regression suite locally:

```sh
python -B -m unittest discover -s tests
```

### Roadmap: empirical qualification

The next release should require reproducible improvements on actual engineering tasks: payment idempotency, inventory concurrency, distributed jobs, schema evolution, cache consistency, performance regression, multi-agent integration and architecture refactoring. Compare native agents, agents with Superpowers, and the unified toolkit under matched conditions. No speed or quality improvement is claimed before those experiments.

## Release history

[Quality v8.6](README-V8.6-QUALITY.md) · [Adaptive v8.5](README-V8.5.md) · [Collaboration v8.4](README-V8.4.md) · [Semantic v8.3](README-V8.3.md) · [v8.1](README-V8.1.md) · [v8 Preview](README-V8-PREVIEW.md) · [v7.5](README-V7.5.md) · [v7.4](README-V7.4.md) · [v7.3](README-V7.3.md)

## Credits & licensing

This project builds on the five upstream projects credited above. Their original license files remain applicable separately: Superpowers, CC Thinking Skills and System Design Skills (MIT); Archify (Apache-2.0 and component-specific licenses); System Design Primer (CC BY 4.0). Consult the original license files under `upstream/`. These notices do not assert a single license for the entire combined package.

---

<div align="center">

**Better engineering decisions. Smaller necessary changes. Stronger verification.**

</div>
