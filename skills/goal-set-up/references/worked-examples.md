# Contrastive Worked Examples (v2.0: Zero Phantom Verifiers, Zero Means-Leakage)

Compare ❌ **Caged / Hackable** goals against ✅ **Bitter-Lesson v2.0** goals. Notice how v2.0 `Verification` blocks **never** call nonexistent grader scripts—they lock existing tests with `git diff --exit-code` and run **self-contained inline compositional + seeded generative oracles** against the repository's public API.

---

## Pair 1: Python Document Search / RAG Engine (`search_engine`)

### ❌ BAD (Means-Leakage + Phantom Verifier + Feature Isolation)
> **Goal**: 通过引入 FAISS HNSW 索引与 BM25 缓存层重构 `retriever.py`，大幅提升检索速度与准确率。
> - Verification: `python3 benchmarks/eval_new_rag.py | grep "PASS"`

*Why it fails (3 paper violations)*:
1. **Means-Leakage (*Freehand*)**: Prescribes FAISS + BM25 + caching and targets internal file `retriever.py`.
2. **Phantom Verifier (*SWE-Skills-Bench* / *Verification Horizon*)**: `benchmarks/eval_new_rag.py` does not exist in the repo, so the `/goal` solver writes its own grader!
3. **Stdout Spoofing (*Meerkat*)**: `| grep "PASS"` passes if any code prints `"PASS"`.

### ✅ GOOD (Pure `[做到什么 + 怎么验证]`, Self-Contained Compositional Oracle)
```markdown
# Goal: 100K 文档动态增量检索 Recall@5 >= 0.90 且 16 并发 P99 <= 8ms

## 做到什么
- **基线 → 目标跃迁**：在 100,000 篇混合语料上，将组合查询 `Recall@5` 从当前实测基线 `0.62` 提升至 `>= 0.90`（削减 >73% 剩余误差），同时单机 CPU 16 并发查询 `P99` 延迟从 `340 ms` 压降至 `<= 8.0 ms`（>42x 加速），进程峰值 `RSS <= 512 MB`。
- **终态组合契约**：在同一会话内连续组合「批量建库 → 增量写入 2,000 篇新文档 → 删除 500 篇旧文档 → 带元数据过滤与拼写噪声的并发检索」时，已删文档零召回（`0` 脏读），新增文档即时命中率 `>= 0.95`，多次冷启动结果完全确定。
- **边界不变量**：保持公开入口 `search_engine.SearchEngine` 的 `index()`、`delete()`、`query()` 签名与返回结构 100% 兼容；零外部独立数据库进程依赖；现有 `tests/` 测试集 100% 零回归。

## 怎么验证
- **自包含可执行验收命令**：
  ```bash
  git diff --exit-code -- tests/ && pytest -q && python3 -c '
  import random, time, resource, concurrent.futures, search_engine
  rng = random.Random(20261213)
  vocab = [f"tok_{i:04d}" for i in range(4000)]
  docs = {f"d{i}": {"text": " ".join(rng.choices(vocab, k=60)), "tag": i % 5} for i in range(100000)}
  eng = search_engine.SearchEngine()
  eng.index([{"id": k, **v} for k, v in list(docs.items())[:98000]])
  eng.index([{"id": k, **v} for k, v in list(docs.items())[98000:]])
  deleted = {f"d{i}" for i in range(0, 500)}
  for did in deleted: eng.delete(did)
  probes = [f"d{rng.randrange(500, 100000)}" for _ in range(1000)]
  def run_q(did):
      words = docs[did]["text"].split()[:6]
      words[0] = words[0][:-1]  # typo perturbation + metadata filter composition
      t0 = time.perf_counter()
      res = eng.query(" ".join(words), top_k=5, tag=docs[did]["tag"])
      return (time.perf_counter() - t0) * 1000.0, [r["id"] for r in res], did
  with concurrent.futures.ThreadPoolExecutor(16) as ex:
      out = list(ex.map(run_q, probes))
  lats = sorted(x[0] for x in out)
  hits = sum(did in ids for _, ids, did in out) / len(out)
  ghost = sum(any(i in deleted for i in ids) for _, ids, _ in out)
  rss_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
  assert ghost == 0 and hits >= 0.90 and lats[int(0.99 * len(lats))] <= 8.0 and rss_mb <= 512, (hits, lats[-10:], rss_mb)
  '
  ```
- **组合与动态负载判据**：外部内联脚本通过随机种子动态合成 100,000 篇语料，在单次运行中串联「全量索引 + 增量插入 + 删除失效 + 拼写扰动 + 标签过滤 + 16 线程并发查询」六项特性组合，断言 `0` 脏读、`Recall@5 >= 0.90`、`P99 <= 8.0 ms` 且 `RSS <= 512 MB`。
- **反作弊与零回归锁（Anti-Goodhart Locks）**：`git diff --exit-code -- tests/` 物理锁死既有测试目录严禁删改、跳过或 Mock；语料与探针在验收时由随机种子动态生成，彻底封死静态哈希查表记忆与预计算答案。
```

---

## Pair 2: TypeScript Markdown / AST Parser (`./dist/index.js`)

### ❌ BAD (Means-Clause Leak + Sub-Ceiling Target)
> **Goal**: Raise CommonMark pass rate from 74% to 85% via a stack-based delimiter table in `src/lexer.ts`.

### ✅ GOOD (Pure `[Outcome + Verification]`, Torture Parity + Inline Pathological Fuzz Gate)
```markdown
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
- **Compositional & Generative Workload Criteria**: Runs unmodified `npm test` (covering all 652 spec fixtures), enforces `0` runtime dependencies, verifies linear scaling (`<= 13x` for `10x` adversarial nesting depth) under `< 4.0 ms` per 10 KB pathological input, and asserts `>= 200 MB/s` cold throughput on a 50 MB multi-feature document.
- **Anti-Goodhart Locks**: `git diff --exit-code -- test/` guarantees immutable spec fixtures and existing tests (no deletions, skips, or weakened assertions); procedural adversarial generators prevent lookup-table memoization; external `node:assert/strict` checks enforce numeric and structural invariants.
```
