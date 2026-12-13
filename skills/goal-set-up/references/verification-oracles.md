# Domain Verification Oracles & Anti-Goodhart Locks

Use this lookup table during **Phase 2 & Phase 3** when constructing `怎么验证` / `Verification`. Always prefer **Tier 1 (Ground-Truth / Differential / Property Oracle)** over **Tier 2 (Guarded Quantitative Benchmark)**, and never accept **Tier 3 (LLM/Human Subjective Critic)** when code can decide completion.

## 1. Compilers, Parsers, Transpilers, Serializers & Protocols

- **Audacious Outcome Archetype**: `>=99%` conformance on an external industry torture suite + `>=10x` throughput or `<=0.1x` peak memory at bit-exact AST/wire equivalence.
- **Executable Oracle**:
  - Differential fuzzing / equivalence check against an authoritative reference engine (`100,000+` grammar-generated + adversarial inputs: deep nesting, malformed UTF-8, boundary integers, truncated frames).
  - Round-trip algebraic invariant: `decode(encode(x)) == x` and `encode(decode(bytes)) == canonical(bytes)`.
- **Goodhart Trap → Lock**:
  - *Trap*: Special-casing known fixture filenames or falling back to calling the reference binary at runtime.
  - *Lock*: Run verifier in network-isolated process without reference binary on `PATH` during target execution; generate fresh seeded inputs at verification time.

## 2. Backend Services, Storage Engines, Queues & Systems CLI

- **Audacious Outcome Archetype**: `<=0.1x` p99 tail latency or `>=10x` sustained RPS under concurrent contention and deterministic fault injection, with `0` data corruption/loss.
- **Executable Oracle**:
  - Reproducible load generator + linearizability / consistency checker (e.g., Jepsen-style history verifier, deterministic crash/kill-9 recovery check, `/usr/bin/time -v` RSS ceiling, race detector `-race` / `TSAN` clean).
- **Goodhart Trap → Lock**:
  - *Trap*: Dropping fsync/durability guarantees, returning stale/cached dummy payloads, or unbounded memory growth.
  - *Lock*: Verify read-your-writes consistency after `SIGKILL` recovery + enforce hard `ulimit`/RSS cap + assert exact payload checksums per request ID.

## 3. ML, Retrieval, Ranking, Compilers-for-ML & Data Pipelines

- **Audacious Outcome Archetype**: Close `>=50%–80%` of remaining error rate (`1 - score`) on a held-out evaluation split **while** holding inference latency / peak VRAM / token cost at or below baseline.
- **Executable Oracle**:
  - Locked evaluation harness computing exact metrics (F1, Recall@K, pass@1, RMSE, bit-accuracy) on a read-only held-out split with fixed deterministic seeds.
- **Goodhart Trap → Lock**:
  - *Trap*: Training/tuning directly on held-out test examples, data leakage across splits, or exploding latency (`20x` ensemble) to buy `+2%` score.
  - *Lock*: Verify SHA-256 hash of evaluation script and dataset split before scoring; couple accuracy threshold with strict p95 latency/cost ceiling in the same exit-code gate.

## 4. Algorithms, Numerical Computing & Core SDK Libraries

- **Audacious Outcome Archetype**: Empirical asymptotic complexity drop (e.g., `O(N^2) -> O(N log N)` scaling verified up to `N = 10^6`) with zero heap allocations on hot path and `100%` metamorphic invariant satisfaction.
- **Executable Oracle**:
  - Scaling ratio gate: measure runtime at `N = 10^4` and `N = 10^5`; assert `T(10^5) / T(10^4) <= 14` alongside bit-exact/ULP-bounded parity against brute-force oracle at `N = 10^3` across `10,000` property-based trials.
- **Goodhart Trap → Lock**:
  - *Trap*: Early-exit shortcuts on uniform/sorted synthetic data that degrade on adversarial distributions.
  - *Lock*: Include skewed, duplicate-heavy, adversarial worst-case, and cryptographic-PRNG input distributions in the verifier suite.

## 5. Web Applications, Interactive UIs & Frontend Tooling

- **Audacious Outcome Archetype**: Complete end-to-end headless workflow parity across complex stateful user journeys, cold production bundle `<= X KiB` (`<=0.25x` baseline), `>=60 FPS` / `<16ms` p95 interaction frame budget under `10,000`-row state, and `0` runtime/a11y errors.
- **Executable Oracle**:
  - Headless Playwright / browser automation suite asserting DOM/network/storage post-conditions across full user + offline/error flows, paired with `gzip -c dist/* | wc -c` byte assertions and axe-core zero-violation exit code.
- **Goodhart Trap → Lock**:
  - *Trap*: Stubbing API responses inside production code, removing features/routes to shrink bundle size, or suppressing `console.error`.
  - *Lock*: Run existing E2E + unit suites unmodified first; assert zero uncaught `pageerror`/`console.error` listeners attached externally by Playwright.

## 6. Agent Harnesses, Developer Tools & Automation Workflows

- **Audacious Outcome Archetype**: Strict Pareto dominance on a deterministic benchmark task suite—higher task solve rate (`pass@1`) at `<=0.5x` token/dollar cost and wall-clock runtime.
- **Executable Oracle**:
  - Containerized/sandboxed task runner with independent ground-truth post-condition scripts per task, reporting aggregate solve count, total tokens, and wall time across `>=3` rounds.
- **Goodhart Trap → Lock**:
  - *Trap*: Overfitting prompt/tool heuristics to specific task IDs or leaking benchmark answers.
  - *Lock*: Evaluate on held-out task variants with randomized identifiers/paths and disallow task-specific string matching in repository code (`rg` audit in verifier).
