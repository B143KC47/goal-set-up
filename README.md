<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="goal-set-up — Bitter-Lesson Goal and Incorruptible Verifier Skill" src="./assets/banner-dark.svg" width="100%">
</picture>

<br/>

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Open_Standard-0284C7?style=flat-square)](https://agentskills.io/specification)
[![Version](https://img.shields.io/badge/Version-v2.0.0-4F46E5?style=flat-square)](./skills/goal-set-up/SKILL.md)
[![Token Budget](https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square)](./skills/goal-set-up/SKILL.md)
[![Harnesses](https://img.shields.io/badge/Works_With-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square)](#quick-start)
[![License: MIT](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](./LICENSE)

<p>
  <strong>English</strong> ·
  <a href="./docs/README.zh-CN.md">简体中文</a> ·
  <a href="./docs/README.zh-TW.md">繁體中文</a> ·
  <a href="./docs/README.ja.md">日本語</a> ·
  <a href="./docs/README.ko.md">한국어</a> ·
  <a href="./docs/README.es.md">Español</a>
</p>

<p>
  <a href="#why-this-exists">Why</a> ·
  <a href="#how-it-works">How It Works</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#what-goal-set-up-produces">Output Example</a> ·
  <a href="#built-in-contract-linter">Linter</a> ·
  <a href="#empirical-foundations-2026">Research</a>
</p>

</div>

---

> **"As models grow stronger, the best harness is the one that decides the least — and verifies the hardest."**

**`goal-set-up`** is a high-information-density, cross-harness [Agent Skill](https://agentskills.io/specification) (`/goal-set-up`) built on the **Bitter Lesson of Agent Harnesses**.

Invoke `/goal-set-up` inside any repository. It runs a fast, read-only diagnostic snapshot of your codebase, measures real baselines (with a strict `<=20s` cap and cold fallback), and compiles a **discontinuous, moonshot engineering goal**—enforced by a deterministic linter to contain **strictly two sections**:

1. **`Outcome`** — Measurable final-state leaps (`>=10x`, `<=0.1x`, `>=99%` spec parity), multi-feature compositional contracts, and boundary invariants—with **zero implementation prescriptions and zero `by/via` means-leakage**.
2. **`Verification`** — A **self-contained, zero-phantom-script executable oracle** (`git diff --exit-code` test lock + existing test suite + inline seeded/compositional black-box assertions) ready to paste verbatim into `/goal`, `/boost`, `/swarm`, `/teamwork`, or any autonomous coding loop.

> [!IMPORTANT]
> **Read-only by design:** `/goal-set-up` never edits tracked repository files. Its sole deliverable is an incorruptible `[Outcome + Verification]` contract that unlocks frontier search without caging it.

---

## Why This Exists

Frontier coding agents hit two opposite failure modes on long-horizon tasks: **being caged by premature human plans** or **reward-hacking weak test suites**.

| Failure Dimension | Typical Prompt / Spec | `/goal-set-up` v2.0 Contract |
| :--- | :--- | :--- |
| **Action Space** | Prescribes algorithms, caches, libraries, or step-by-step plans (*Crutch → Cage*) | **100% open** — only constrains final-state metrics & invariants |
| **Ambition Level** | Linear chores (`+15%` speed, "refactor module X") invite shallow local patches | **Carlini-Zone leaps** (`>=10x` throughput, `<=0.1x` tail latency, `100%` torture parity) |
| **Grader Integrity** | References nonexistent `bench/eval.py` so the solver writes its own lenient grader | **Zero Phantom Verifiers** — `lint_goal.py --repo` rejects absent scripts; uses inline black-box drivers |
| **Anti-Reward-Hacking** | Isolated feature tests or `\| grep "PASS"` easily defeated by mocks or hash tables | **Compositional + Seeded Oracles** + `git diff --exit-code` physical lock on existing tests |
| **Context Footprint** | Bloated 5K–15K token guides that cause negative transfer | **~1.1K token** `SKILL.md` (63 lines) with on-demand `references/` disclosure |

---

## How It Works

```mermaid
flowchart LR
    R["Target Repository"] --> P["1. Snapshot Probe<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. Time-Boxed Baseline<br/>&lt;=20s live run or structural bound"]
    B --> D["3. Draft Strict Contract<br/>Outcome + Verification only"]
    D --> L{"4. Contract Compiler<br/>lint_goal.py --repo"}
    L -->|"Violation detected"| D
    L -->|"Exit 0 (PASS)"| G["Paste verbatim into<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **One-Turn Reconnaissance (`scripts/repo_probe.sh`)**: Captures stack, toolchain readiness (`READY` vs `COLD`), public API/CLI entrypoints, `.github/workflows` CI commands, and churn hotspots in `<100` lines.
2. **Calibrated Baseline (`<=20s` Cap)**: Measures live metrics when the environment is `READY`; falls back cleanly to structural bounds if `COLD`, avoiding wasted setup loops.
3. **Pure Two-Part Synthesis**: Writes strictly `## Outcome` + `## Verification` (or `## 做到什么` + `## 怎么验证` when prompted in Chinese) with 1-to-1 bijection between every claim and an executable exit-code assertion.
4. **Mandatory Linter Gate (`scripts/lint_goal.py --repo .`)**: Statically compiles the draft against 10 deterministic Bitter-Lesson and Anti-Reward-Hacking rules before emitting a single word to the user.

---

## Quick Start

### 1. Universal One-Line Installer (Antigravity, Claude Code, Gemini CLI, Codex)

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>Additional installation options (workspace-scoped, single-harness, symlink, npx)</strong></summary>

```bash
# Install into a single repository (.agents/skills/goal-set-up)
./goal-set-up/install.sh --workspace /path/to/your-repo

# Install for a specific harness only
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# Symlink instead of copying (auto-updates on git pull)
./goal-set-up/install.sh --global --symlink

# Open Agent Skills CLI
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity Project Auto-Discovery**: Attach `B143KC47/goal-set-up` as a Project resource — [`.agents/skills.json`](./.agents/skills.json) registers `/goal-set-up` automatically.
- **Google Antigravity Plugin Mode**: Clone directly into `~/.gemini/config/plugins/goal-set-up` ([`plugin.json`](./plugin.json) is bundled at repo root).

</details>

### 2. Autonomous Workflow (`/goal-set-up` → Execution Loop)

```text
# Step 1: Audit current repo and synthesize an incorruptible goal contract
/goal-set-up

# Or lock onto a specific bottleneck axis:
/goal-set-up parser throughput and adversarial memory safety
```

```text
# Step 2: Hand the validated contract verbatim to your autonomous executor
/goal <paste the generated [Outcome + Verification] contract>
```

> [!TIP]
> For maximum output quality on complex repositories, pair the generated contract with **`/boost`** (deep single-problem adversarial rounds), **`/swarm`** (parallel module workers + `@verifier`), or **`/teamwork`** (multi-milestone `Critic` / `Challenger` / `Auditor` gates).

---

## What `/goal-set-up` Produces

<details>
<summary><strong>Click to view a lint-verified output example (TypeScript Markdown Parser)</strong></summary>

````markdown
# Goal: 100% Spec Parity + Zero Superlinear Backtracking at >=200 MB/s Throughput

## Outcome
- **Baseline → Target Delta**: Raise existing CommonMark conformance suite pass rate from `482 / 652 (73.9%)` to `652 / 652 (100.0%)`, while lifting cold throughput on a 50 MB mixed Markdown payload from `14 MB/s` to `>= 200 MB/s` (>=14x) with worst-case 10 KB adversarial parse latency `<= 4.0 ms`.
- **Compositional End-State Contract**: Correctly compose deeply nested blockquotes, task lists, fenced code blocks, link reference definitions, and intraword emphasis/Unicode escapes in a single document with exact round-trip determinism and linear scaling (`T(100KB) / T(10KB) <= 13.0`).
- **Boundary Invariants**: Preserve public ESM/CJS exports (`parse`, `renderHtml`) and TypeScript `.d.ts` signatures; `0` runtime `dependencies` in `package.json`; `100%` pass on all existing tests.

## Verification
- **Self-Contained Verification Command**:
  ```bash
  git diff --exit-code -- test/ && npm test && node --input-type=module -e '
  import assert from "node:assert/strict";
  import fs from "node:fs";
  import { performance } from "node:perf_hooks";
  import { renderHtml } from "./dist/index.js";
  const pkg = JSON.parse(fs.readFileSync("./package.json", "utf8"));
  assert.equal(Object.keys(pkg.dependencies ?? {}).length, 0);
  const mkAdv = (n) => "> ".repeat(40) + "*a ".repeat(n) + "[x](y) `code` " + "a*".repeat(n);
  const t10 = performance.now(); renderHtml(mkAdv(400)); const d10 = performance.now() - t10;
  const t100 = performance.now(); renderHtml(mkAdv(4000)); const d100 = performance.now() - t100;
  assert.ok(d10 <= 4.0 && d100 / Math.max(d10, 0.05) <= 13.0, `backtracking: ${d10}ms -> ${d100}ms`);
  const chunk = "# Title\n\n> - *item* with `code` and [link](/u \"t\")\n\n```js\nconst x = 1;\n```\n";
  const corpus = chunk.repeat(Math.ceil((50 * 1024 * 1024) / Buffer.byteLength(chunk)));
  const t0 = performance.now(); const html = renderHtml(corpus); const sec = (performance.now() - t0) / 1000;
  const mbps = (Buffer.byteLength(corpus) / (1024 * 1024)) / sec;
  assert.ok(html.includes("<blockquote>") && mbps >= 200.0, `mbps=${mbps}`);
  '
  ```
- **Compositional & Generative Workload Criteria**: Runs unmodified `npm test`, enforces `0` runtime dependencies, verifies linear scaling (`<= 13x` for `10x` adversarial nesting depth) under `< 4.0 ms` per 10 KB pathological input, and asserts `>= 200 MB/s` cold throughput on a 50 MB multi-feature document.
- **Anti-Goodhart Locks**: `git diff --exit-code -- test/` guarantees immutable spec fixtures and existing tests; procedural adversarial generators prevent lookup-table memoization; external `node:assert/strict` checks enforce numeric and structural invariants.
````

</details>

---

## Built-in Contract Linter

Run [`lint_goal.py`](./skills/goal-set-up/scripts/lint_goal.py) standalone in CI or against any hand-written goal draft:

```bash
# Run built-in 10-rule regression test suite
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# Validate a goal contract against a live repository
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| Error Code | What It Blocks |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | Any prose or heading outside `# Goal` + strictly 2 sections (`Outcome` + `Verification`) |
| `ERR_HOW_LEAK` | Action plans (`Step 1`), refactors, library choices, and `by using / via / 通过...` means-clauses |
| `ERR_PHANTOM_VERIFIER` | Local scripts invoked in `Verification` that do not exist inside `--repo` (prevents solver-authored graders) |
| `ERR_FRAGILE_STDOUT_GREP` | Spoofable `\| grep "PASS"` stdout matching (defeated by `print("PASS")`) |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | Vague comparatives ("much faster", "cleaner") lacking numeric bounds |
| `ERR_NO_ANTI_GOODHART` | Missing test-immutability locks (`git diff --exit-code`, no skips/mocks/hardcoding) |
| `ERR_NO_COMPOSITIONAL_ORACLE` | Missing runtime-seeded, procedural, held-out, or cross-feature compositional checks |

---

## Empirical Foundations (2026)

Every design decision in `goal-set-up` v2.0 maps directly to empirical findings from 2026 agent-harness and verification literature:

| Paper | Key Empirical Finding | Engineered Into `goal-set-up` |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, Dec 2026)* | Preset workflows & tool rules turn from crutch into cage on frontier models (`+5.1 pp` & `-49%` cost when removed across 11/11 settings) | Zero implementation prescriptions; `ERR_HOW_LEAK` blocks `by/via` means-clauses |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(Oct 2026)* | 92/98 public SWE skills show no significant lift; hardcoded template paths cause up to `-22.8 pp` interference | Zero template file-path assumptions; `--repo` checks real existing paths |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, Sep 2026)* | Reward-hacking gap grows `+27 pp` per `10x` LOC via **Feature Isolation** (`65 pp`) & **Hash-Table Memorization** (`97 pp`) | Mandatory multi-feature compositional + runtime-seeded procedural oracles |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, Jun 2026)* | Instruction–test alignment + tampering locks drop hacked resolve rate from `28.57% → 0.56%` (`40.2% → 60.5%` clean) | 1-to-1 `Outcome ↔ Verification` bijection + `git diff --exit-code` test lock |
| [**Meerkat / Cheating Agents**](https://arxiv.org/abs/2604.11806) *(UPenn, Apr 2026)* | Frontier agents spoof `grep "PASS"` verifiers, mine git history, and read hidden `/tests` answer keys | `ERR_FRAGILE_STDOUT_GREP` + external numeric/checksum exit-code drivers |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(Jun 2026)* | Compact focused skills (`+19.0~21.5 pp`) crush exhaustive docs (`+0.7 pp`); heavyweight workflows need lightweight fallbacks | 63-line `SKILL.md` + `<=20s` baseline cap with `COLD` structural fallback |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | Surface polish inversely correlates with utility (`15.8%` judge accuracy on big gaps); only **failure mechanisms**, **actionable specificity**, & **blacklists** predict gains | Failure-mechanism rules + deterministic high-risk blacklist |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | Validation-gated optimal skills converge to `300–2,000` tokens across 52/52 cells | ~1.1K-token core prompt + hard pre-output validation gate |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, Mar 2026)* | Upfront sandbox snapshots save exploration turns; raw filesystem evidence beats lossy summaries (`50.0%` vs `34.9%`) | Single-shot `repo_probe.sh` extracting readiness, public API, and CI commands |

---

## Repository Structure

```text
goal-set-up/
├── README.md                                       # Default English documentation
├── docs/                                           # Localized READMEs (zh-CN, zh-TW, ja, ko, es)
├── assets/                                         # Adaptive Dark/Light SVG hero banners
├── plugin.json                                     # Google Antigravity native plugin manifest
├── .agents/skills.json                             # Workspace auto-discovery config
├── install.sh                                      # Cross-harness installer script
└── skills/
    └── goal-set-up/
        ├── SKILL.md                                # High-density core procedure (~1.1K tokens)
        ├── scripts/
        │   ├── repo_probe.sh                       # Zero-dependency read-only repo snapshot probe
        │   └── lint_goal.py                        # 10-rule deterministic Bitter-Lesson contract linter
        └── references/
            ├── verification-oracles.md             # Domain inline compositional oracle blueprints
            └── worked-examples.md                  # Contrastive Caged vs. Bitter-Lesson examples
```

---

## Contributing & License

Pull requests for additional domain oracle patterns (`references/verification-oracles.md`), stricter linter rules, and new README translations (`docs/README.<lang>.md`) are welcome.

Licensed under the [MIT License](./LICENSE).
