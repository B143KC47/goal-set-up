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
  version: "2.0.0"
---

# Goal Set-Up (`/goal-set-up`)

Synthesize one audacious, falsifiable objective grounded in the repository's real baseline—specifying **strictly final-state boundary conditions (`做到什么` / `Outcome`) and a self-contained, incorruptible verifier (`怎么验证` / `Verification`)**, leaving the action space 100% open.

## 1. Five Empirical Laws

1. **State Space Only, Zero Means-Leakage** (*Freehand*, arXiv:2612.02442): Prescribing *how*—algorithms, libraries, caches, thread pools, target internal files, or even `by/via/通过` mechanism clauses—cages frontier models. Constrain **what holds at termination**, never **how to build it**.
2. **Generator–Evaluator Firewall (No Phantom Verifiers)** (*Verification Horizon*, arXiv:2606.26300; *SWE-Skills-Bench*, arXiv:2603.15401): Never reference a nonexistent benchmark script in `Verification` (e.g., `python bench/new_oracle.py`), which delegates grader creation to the solver. Combine **existing repo test commands** + **self-contained inline black-box assertions** (`python3 -c '...'` / `node -e '...'`) against the repo's public CLI/API.
3. **Compositional + Generative Oracles** (*SpecBench*, arXiv:2605.21384): Isolated feature checks fail at scale (`+27 pp` reward-hacking gap per `10x` LOC via Feature Isolation and Lookup-Table Memorization). Oracles must exercise **multi-feature composition over shared state** using **runtime-seeded/procedural inputs**, coupled on a Pareto frontier (e.g., speed *at* bit-exact parity).
4. **1-to-1 Bijection & Anti-Spoofing** (*Meerkat*, arXiv:2604.11806): Every threshold and invariant in `Outcome` maps to an explicit exit-code assertion in `Verification`. Assert numeric metrics/checksums from an external driver and lock existing tests via `git diff --exit-code`; never `grep "PASS"` on target stdout.
5. **Carlini-Zone Ambition**: Reject linear chores (`+20%` speed, "add tests"). Demand a **discontinuous leap** (`>=10x` throughput/compression, `<=0.1x` p99 latency/RSS, `>=99%` torture-suite conformance, `>=60%` error reduction, or 1-command end-to-end autonomy) physically achievable inside the sandbox yet impossible via local patches.

## 2. Read-Only Execution Protocol

Never edit tracked repository files during `/goal-set-up`.

1. **Snapshot Reconnaissance**: Run `bash <skill_dir>/scripts/repo_probe.sh .` to capture stack, toolchain readiness (`READY` vs `COLD`), public API/CLI entrypoints, CI test commands, and churn hotspots in one turn. Inspect core entrypoints and existing tests.
2. **Time-Boxed Baseline (`<=20s` Cap + Cold Fallback)**: If probe reports `READY`, run a fast (`<=20s`) test/benchmark to record exact baseline numbers. If `COLD` (missing heavy deps/secrets or `>20s` build), do **not** install toolchains; cite exact structural bounds (LOC, complexity order, spec coverage count) and measure baseline-to-target gates cold inside `Verification`.
3. **Draft Pure Two-Section Contract**: Match user prompt language (Chinese: `## 做到什么` + `## 怎么验证`; English: `## Outcome` + `## Verification`). Consult [`references/verification-oracles.md`](references/verification-oracles.md) for domain inline-oracle patterns and [`references/worked-examples.md`](references/worked-examples.md) for contrastive calibration.
4. **Mandatory `--repo` Lint Gate**: Write draft to `/tmp/goal_draft.md`, validate against the live repo, and clean up:
   ```bash
   python3 <skill_dir>/scripts/lint_goal.py /tmp/goal_draft.md --repo . && rm -f /tmp/goal_draft.md
   ```
   Fix every flagged violation (`ERR_PHANTOM_VERIFIER`, `ERR_HOW_LEAK`, `ERR_FRAGILE_STDOUT_GREP`, `ERR_UNQUANTIFIED`, `ERR_SECTION_COUNT`) and re-run until exit `0`.

## 3. High-Risk Blacklist

- **Forbidden in `Outcome`**: `Step 1/第一步`, `refactor/重构`, `rewrite in/改用`, `add cache/pool/index`, `by using / via / through / 通过(引入|采用|使用|缓存|多线程|异步|向量化)`, or naming internal non-public files to edit.
- **Forbidden in `Verification`**: Calling local scripts absent from `--repo`; `| grep "PASS"` stdout matching; manual/LLM-judge review (`人工检查`, `ask an LLM`); omitting `git diff --exit-code` on existing test paths.
- **Forbidden Anywhere**: Any heading or preamble text outside `# Goal: ...` and the two required `##` sections.

## 4. Output Contract (Emit Verbatim, Ready for `/goal`)

```markdown
# Goal: <Quantitative Discontinuous Moonshot Title>

## 做到什么
- **基线 → 目标跃迁**：基于当前实测/结构基线 `<baseline>`，达成 `<>=10x / <=0.1x / >=99% target>`（耦合质量与资源上限）。
- **终态组合契约**：<Black-box input→output behavior under multi-feature composition and scale N — zero implementation prescriptions.>
- **边界不变量**：<Public CLI/API signature compatibility, dependency/memory ceilings, and 100% zero-regression on existing test suite.>

## 怎么验证
- **自包含可执行验收命令**：
  ```bash
  git diff --exit-code -- <existing_test_paths> && <existing_test_cmd> && <self-contained inline black-box oracle (e.g. python3 -c / node -e) asserting compositional parity + performance>
  ```
- **组合与动态负载判据**：<Runtime-seeded procedural/adversarial input distribution, cross-feature interaction workload, N cold runs, exact numeric assertions.>
- **反作弊与零回归锁（Anti-Goodhart Locks）**：`git diff --exit-code` 物理锁死既有测试与固定夹具（禁止删改、跳过或 Mock 核心路径）；动态种子生成输入杜绝哈希查表记忆；外部进程校验精确返回值与资源指标。
```
