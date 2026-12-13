---
name: goal-set-up
description: >-
  Audits the current repository's architecture, bottlenecks, and measured
  baselines, then synthesizes an audacious, hard-to-achieve goal containing
  STRICTLY What to Achieve (Outcome) and How to Verify (Executable Oracle) —
  with zero implementation prescriptions. Invoke via /goal-set-up or when asked
  to formulate an ambitious autonomous coding objective for a repository.
license: MIT
metadata:
  author: B143KC47
  version: "1.0.0"
---

# Goal Set-Up (`/goal-set-up`)

Synthesize a single audacious, falsifiable engineering objective grounded in the target repository's real baseline—specifying **strictly boundary conditions on the final state (`做到什么` / `Outcome`) and an incorruptible executable verifier (`怎么验证` / `Verification`)**, leaving the implementation trajectory 100% open.

## 1. Governing Axioms (Bitter Lesson of Agent Harnesses)

1. **Constrain State Space, Never Action Space** (*Freehand*, Zeng et al., arXiv:2612.02442; Sutton, 2019): Every preset decision made before runtime evidence exists—prescribing algorithms, libraries, caches, file splits, or step-by-step plans—turns from a crutch into a cage on frontier models. Define **what must be true when done**, never **how to code it**.
2. **The Verifier Sets the Capability Ceiling** (Carlini, 2026; Rajasekaran, 2026): Above the one-shot ceiling, agents without a hard oracle drift laterally at ~80% completion or reward-hack weak proxies. Every goal demands a deterministic, cold-runnable verification harness (**Tier 1**: ground-truth/differential/property oracle; **Tier 2**: quantitative benchmark + anti-Goodhart invariants; never **Tier 3**: subjective prose or self-review).
3. **Discontinuous Ambition (The Carlini Zone)**: Linear chores (`+15%` speedup, "add unit tests", "refactor module X") invite local patches inside existing bottlenecks. Set a **step-function target** (`>=10x` throughput/compression, `<=0.1x` p99 latency/peak RSS, `>=99%` conformance on an external/differential torture corpus, `>=60%` error-rate reduction on held-out evals, or single-command end-to-end autonomy over a fragmented workflow) that is **physically realizable inside the environment** yet **impossible via superficial tweaks**.

## 2. Execution Protocol

Execute all four phases in order. Do **not** modify tracked repository files; `/goal-set-up` is a read-only diagnostic and goal-synthesis procedure.

### Phase 1: Grounded Repository Reconnaissance
1. Run the bundled read-only probe against the target repository root (`scripts/repo_probe.sh` relative to this `SKILL.md` directory):
   ```bash
   bash <skill_dir>/scripts/repo_probe.sh .
   ```
2. Read the primary entrypoints, core domain modules, manifest/CI gates, and existing tests or benchmarks surfaced by the probe.
3. **Measure the live baseline** whenever fast (`<=30s`) and safe: run the existing test or benchmark command to record exact current metrics (pass count, throughput, latency, memory, binary/bundle bytes, error rate, build time). If live execution requires unavailable secrets or hardware, extract exact structural bounds from source/CI and require a deterministic local baseline harness inside `怎么验证` / `Verification`.

### Phase 2: Bottleneck & Asymptote Selection
1. If the user supplied a focus argument (e.g., `/goal-set-up parser throughput`), lock onto that axis. Otherwise, identify the repository's **highest-leverage bottleneck**—the gap between current behavior and theoretical, asymptotic, or SOTA limits.
2. Couple competing dimensions into a **Pareto frontier** (e.g., speed *at bit-exact output parity*; error reduction *under a fixed latency/memory ceiling*) so the executing agent cannot sacrifice quality to game a single scalar metric.
3. Read [`references/verification-oracles.md`](references/verification-oracles.md) if designing an oracle for compilers/parsers, systems/backends, ML/retrieval, libraries/SDKs, web UIs, or agent tooling. Read [`references/worked-examples.md`](references/worked-examples.md) if calibrating audacity or stripping subtle implementation leakage.

### Phase 3: Draft the Strict Two-Part Goal
Draft the goal in the **same language as the user's prompt** (Chinese: `## 做到什么` and `## 怎么验证`; English: `## Outcome` and `## Verification`). Include **no other sections**—no preamble essay, no architecture hints, no numbered action steps.

- **Section 1 (`做到什么` / `Outcome`)**:
  - **Baseline → Target Delta**: State the measured current baseline and the audacious target threshold in concrete numbers/invariants.
  - **End-State Capability & Scope**: Define the observable input-to-output contract at completion.
  - **Boundary Invariants**: State what must remain unbroken (public API/CLI compatibility, `100%` pass on existing test suites, dependency/resource/platform ceilings). Express every constraint as a *property of the final repository state*, never an edit instruction.
- **Section 2 (`怎么验证` / `Verification`)**:
  - **Executable Oracle Command(s)**: Provide exact, deterministic shell command(s) in a `bash` block that exit `0` iff every target metric and invariant holds. If the repository lacks a benchmark/torture runner today, specify the exact black-box CLI contract and assertions of the standalone verification script (e.g., `tests/verify_goal.py` or `bench/oracle.sh`) that must pass cold.
  - **Workload & Distribution**: Specify dataset/corpus scale, edge/adversarial cases, concurrency/load parameters, and fixed random seeds.
  - **Anti-Goodhart Locks**: Explicitly forbid reward-hacking vectors: existing tests are immutable (no deleting, weakening, `@skip`, or mocking out core paths); no input memoization or hardcoded fixture lookup; held-out/generated test inputs must pass identically; measurements must hold across repeated runs.

### Phase 4: Mandatory Lint Gate
Before responding to the user, write your drafted goal markdown to a temporary scratch file outside the repository (e.g., `/tmp/goal_draft.md`), run the deterministic linter, and delete the scratch file afterward:
```bash
python3 <skill_dir>/scripts/lint_goal.py /tmp/goal_draft.md && rm -f /tmp/goal_draft.md
```
If `lint_goal.py` exits non-zero, eliminate every flagged violation (extra sections, how-leakage, unquantified comparatives, missing executable command, missing anti-Goodhart lock) and re-run until it exits `0`.

## 3. Failure Modes & High-Risk Blacklist

| Failure Mode | Mechanism | Mandatory Remedy |
| :--- | :--- | :--- |
| **How-Leakage** | Naming algorithms, libraries, caches, worker pools, or target files cages frontier search. | State only black-box I/O contracts, scaling laws, and resource bounds. |
| **Sub-Ceiling Timidity** | Goals solvable in one Routine PR (`+20%` speed, "improve coverage") waste autonomous compute. | Push target `5x–20x` beyond current baseline or to `>=99%` torture-suite parity. |
| **Goodhartable Proxy** | Optimizing latency alone lets the agent drop accuracy, cache toy inputs, or delete slow tests. | Pair primary metric with bit-exact/accuracy floor + immutable test & held-out seed locks. |
| **Unanchored Vaporware** | Goals requiring human taste, external prod traffic, or cloud secrets cannot close an autonomous loop. | Convert every objective into a local, deterministic, zero-human sandbox oracle. |

**Blacklist — NEVER include any of the following in the output:**
- Implementation directives: *"refactor X"*, *"rewrite using Y"*, *"add a cache/index/pool"*, *"split file A into B and C"*, *"install package Z"*, *"Step 1 / Step 2"*, *"重构"*, *"改用"*, *"引入缓存/队列"*, *"第一步/第二步"*.
- Unquantified comparatives: *"significantly faster"*, *"cleaner architecture"*, *"more scalable"*, *"production-ready"*, *"大幅优化"*, *"更优雅"*, *"提升稳定性"* without an adjacent numeric bound.
- Non-executable verification: *"review the diff"*, *"ask an LLM judge"*, *"manually test in browser"*, *"人工检查"*, *"代码审查通过"*.
- Extra markdown sections outside the single `#` Title and the two required `##` sections.

## 4. Output Template

Emit **only** the validated goal document below (adapting headings to Chinese `做到什么` / `怎么验证` or English `Outcome` / `Verification` to match the user), ready to paste verbatim into `/goal` or any autonomous agent harness:

```markdown
# Goal: <Concise Quantitative Moonshot Title>

## 做到什么
- **核心跃迁（Baseline → Target）**：基于当前仓库实测基线 `<measured_baseline>`，达成 `<audacious_quantitative_target>`。
- **终态能力契约**：<Observable black-box behavior, workload scale, or specification coverage required at completion — zero implementation prescriptions.>
- **边界不变量**：<Public API/CLI compatibility, resource/memory/dependency ceilings, and 100% zero-regression guarantee on existing functionality.>

## 怎么验证
- **可执行验收命令**：
  ```bash
  <exact deterministic command sequence exiting 0 iff all criteria pass>
  ```
- **评测负载与判据**：<Exact corpus/input generator, scale N, hardware/time normalization, seeds, and hard numeric pass thresholds.>
- **反作弊与零回归锁（Anti-Goodhart Locks）**：<Immutable existing test suite (zero deletions/skips/weakened assertions), no fixture memoization or hardcoded outputs, held-out/adversarial input generalization, reproducible across >=3 cold runs.>
```
