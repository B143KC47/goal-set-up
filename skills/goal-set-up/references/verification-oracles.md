# Domain Verification Oracles & Anti-Reward-Hacking Patterns (v2.0)

Load this reference when crafting `怎么验证` / `Verification`. Every oracle must obey three empirical laws:
1. **Zero Phantom Scripts** (*SWE-Skills-Bench*, `arXiv:2603.15401`): Never invoke nonexistent benchmark files (which forces the solver to write its own grader). Chain `git diff --exit-code -- <existing_tests>` + `<existing_test_runner>` + a **self-contained inline driver** (`python3 -c '...'`, `node -e '...'`, `go test`, `cargo test`).
2. **Compositional + Seeded Inputs** (*SpecBench*, `arXiv:2605.21384`): Combine multiple features in single transactions (`F1 ∘ F2 ∘ F3`) over runtime-seeded procedural data to defeat **Feature Isolation** and **Hash-Table Memorization**.
3. **External Exit-Code Assertions** (*Meerkat*, `arXiv:2604.11806`): Assert exact numerical values/checksums in the outer driver process; never `| grep "PASS"` on target stdout.

---

## 1. Compilers, Parsers, Serializers & Protocols
- **Target Archetype**: `100%` spec/round-trip parity across `>=50,000` seeded compositional + adversarial inputs at `>=10x` throughput and bounded RSS.
- **Self-Contained Inline Oracle Pattern**:
  - Generate seeded nested/malformed/Unicode-edge inputs in `python3 -c` or `node -e`, invoke the public parse/compile entrypoint, assert differential equivalence against a stdlib/reference parser (`decode(encode(x)) == x`), then time a 100 MB payload with `time.perf_counter()` and `resource.getrusage`.

## 2. Backend, Storage, Concurrency & Systems CLI
- **Target Archetype**: `<=0.1x` p99 tail latency or `>=10x` sustained RPS under concurrent read/write/delete + crash-recovery composition, with `0` data races/loss.
- **Self-Contained Inline Oracle Pattern**:
  - Run `go test -race ./...` or `cargo test --locked`, then launch an inline `python3 -c` multi-worker driver issuing mixed concurrent mutations, `SIGKILL` + restart durability checks, and exact per-key SHA-256 checksum + p99 latency assertions.

## 3. ML, Retrieval, Ranking & Data Pipelines
- **Target Archetype**: Cut remaining error rate (`1 - metric`) by `>=50%` on a locked evaluation split **coupled** with `<=1.0x` p95 latency/memory/cost.
- **Self-Contained Inline Oracle Pattern**:
  - Verify `git diff --exit-code` on existing eval data/tests, then run an inline scorer importing the public pipeline API on deterministic seeded + perturbation queries, asserting `metric >= T_acc` AND `p95_ms <= T_lat` in one exit code.

## 4. Algorithms, Scientific Computing & Core SDKs
- **Target Archetype**: Empirical asymptotic complexity drop (e.g., `O(N^2) -> O(N log N)` up to `N = 10^6`) at bit-exact or `<1e-12` relative-error parity against exact reference at `N = 10^3`.
- **Self-Contained Inline Oracle Pattern**:
  - Assert parity against a 5-line brute-force oracle inside `python3 -c` on `1,000` seeded worst-case/skewed distributions (`N = 500`), then measure `T(10^5) / T(10^4) <= 14.0`.

## 5. Web Apps, Interactive UIs & Frontend Bundles
- **Target Archetype**: Full stateful multi-step user-flow completion in headless browser, production gzipped bundle `<= X KiB`, `<16ms` p95 interaction under `10,000`-item state, `0` console/page/a11y errors.
- **Self-Contained Inline Oracle Pattern**:
  - `npm test && npm run build`, assert `[ "$(gzip -c dist/assets/*.js | wc -c)" -le <MAX_BYTES> ]`, and execute headless Playwright assertions attaching external `page.on('pageerror')` gates.

## 6. Agent Harnesses, Skills & Developer Tooling
- **Target Archetype**: Strict Pareto improvement—higher held-out task `pass@1` at `<=0.5x` token/cost and wall-clock time, with zero task-ID string leakage in repo source.
- **Self-Contained Inline Oracle Pattern**:
  - Run the existing benchmark command on locked evaluation tasks + `rg` audit verifying zero hardcoded task IDs or fixture hashes inside `src/`.
