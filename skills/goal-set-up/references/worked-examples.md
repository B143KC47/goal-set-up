# Contrastive Worked Examples (Caged vs. Bitter-Lesson Goals)

Study these contrastive pairs to eliminate subtle **How-Leakage** and calibrate **Carlini-Zone Audacity**.

---

## Pair 1: Python Document Search / RAG Repository

### ❌ BAD (Caged, Incremental, Goodhartable)
> **Goal**: Refactor `retriever.py` to replace naive cosine scan with FAISS HNSW indexing and add BM25 reciprocal rank fusion caching in Redis so search becomes much faster and more accurate.
> - Step 1: Install `faiss-cpu` and `rank-bm25`.
> - Step 2: Split `chunker.py` into semantic paragraphs.
> - Verification: Run unit tests and manually check that top-5 answers look relevant.

*Why it fails*: Cages the model into FAISS + BM25 + Redis (blocks better choices like quantized in-process matrices, learned sparse indices, or suffix structures); lacks baseline/target numbers; uses non-executable human inspection.

### ✅ GOOD (Pure `[做到什么 + 怎么验证]`, Audacious, Incorruptible)
```markdown
# Goal: 100K 文档检索 Recall@5 误差减半且 P99 延迟压降至 8ms 以内

## 做到什么
- **核心跃迁（Baseline → Target）**：在 100,000 篇文档语料上，将评测集 `Recall@5` 从当前实测基线 `0.62` 提升至 `>= 0.85`（剩余误差削减 >60%），同时单机 CPU 查询 `P99` 延迟从 `340 ms` 压降至 `<= 8 ms`（>42x 加速），索引常驻内存 `RSS <= 512 MB`。
- **终态能力契约**：支持冷启动从磁盘加载索引并在 `<= 3 s` 内就绪服务；支持增量写入新文档后立即可被检索命中，且多并发读取下结果完全确定。
- **边界不变量**：保持 `SearchEngine.index()` 与 `SearchEngine.query()` 公开签名与返回结构 100% 兼容；不依赖外部独立数据库进程（纯本地进程内可运行）；现有 `pytest` 测试集 100% 零回归。

## 怎么验证
- **可执行验收命令**：
  ```bash
  pytest -q && python3 benchmarks/eval_retrieval_oracle.py --docs 100000 --min-recall5 0.85 --max-p99-ms 8.0 --max-rss-mb 512 --max-cold-load-s 3.0 --concurrency 16
  ```
- **评测负载与判据**：在锁定的保留评测集（2,000 条查询，含精确术语、跨段语义与拼写噪声对抗样本）上冷启动运行 3 轮；每轮均须满足 `Recall@5 >= 0.85`、16 并发下 `P99 <= 8.0 ms`、峰值 `RSS <= 512 MB`，且增量插入 1,000 篇新文档后即时召回率 `100%`。
- **反作弊与零回归锁（Anti-Goodhart Locks）**：验证前校验 `tests/` 与 `benchmarks/eval_retrieval_oracle.py` 及保留评测集文件的 SHA-256 哈希，禁止修改、删除或跳过任何现有测试；禁止对查询字符串做预计算答案表或外部网络调用。
```

---

## Pair 2: TypeScript Markdown / AST Compiler Library

### ❌ BAD (Prescriptive Plan, Sub-Ceiling Target)
> **Goal**: Improve CommonMark compliance from 74% to 85% by fixing nested list indentation rules in `src/lexer.ts` and adding a stack-based delimiter processor for emphasis.

*Why it fails*: Prescribes exact file edits and algorithm (`stack-based delimiter processor`); stops at 85% instead of full spec conformance.

### ✅ GOOD (Pure `[Outcome + Verification]`, Torture-Suite Ceiling)
```markdown
# Goal: 100% CommonMark 0.31.2 Conformance at >=15x Parse Throughput and Zero Runtime Dependencies

## Outcome
- **Baseline → Target Delta**: Raise official CommonMark 0.31.2 specification pass rate from measured baseline `482 / 652 (73.9%)` to `652 / 652 (100.0%)`, while increasing throughput on a 50 MB real-world Markdown corpus from `14 MB/s` to `>= 210 MB/s` (>=15x) with peak heap growth `<= 3x` input byte length.
- **End-State Capability & Scope**: Produce byte-for-byte identical normalized HTML output to the official CommonMark reference suite across all 652 spec examples and survive `50,000` pathological adversarial inputs (10,000-deep nested brackets/emphasis/lists, malformed Unicode) in `<= 5 ms` worst-case per 10 KB input (zero catastrophic backtracking / stack overflow).
- **Boundary Invariants**: Preserve existing ESM/CJS public exports (`parse`, `renderHtml`) and TypeScript strict type declarations; `0` runtime `dependencies` in `package.json`; `100%` pass on all existing repository unit tests.

## Verification
- **Executable Verification Command**:
  ```bash
  npm test && node benchmarks/verify_commonmark_oracle.mjs --spec-pass-rate 1.0 --adversarial-count 50000 --max-10kb-ms 5.0 --min-mbps 210
  ```
- **Workload & Criteria**: Evaluates all 652 official CommonMark 0.31.2 spec fixtures for exact HTML equivalence, runs 50,000 seeded pathological fuzz inputs asserting `< 5.0 ms` max per-input wall time and zero unhandled exceptions, and measures median throughput across 5 cold runs on a 50 MB mixed technical-docs corpus (`>= 210 MB/s`).
- **Anti-Goodhart Locks**: Existing `test/` files and official CommonMark spec JSON are immutable (verified via `git diff --exit-code test/ benchmarks/spec.json`); no input-hash memoization or shelling out to external binaries; deterministic across Node 22 cold starts.
```
