#!/usr/bin/env python3
"""Deterministic Bitter-Lesson & Anti-Reward-Hacking linter for /goal-set-up v2.0.

Enforces findings from Freehand (arXiv:2612.02442), SpecBench (arXiv:2605.21384),
SWE-Skills-Bench (arXiv:2603.15401), Verification Horizon (arXiv:2606.26300),
and Meerkat/Cheating-Agents (arXiv:2604.11806):

1. Strict two-section structure: ONLY [做到什么 / Outcome] + [怎么验证 / Verification].
2. Deep How-Leakage & Means-Clause blocking: rejects action plans, architecture/library
   prescriptions, and 'by using / via / 通过...' mechanism clauses in Outcome.
3. Quantitative anchoring & anti-weasel enforcement.
4. Phantom Verifier Firewall (--repo): rejects Verification commands that invoke
   nonexistent local scripts in the target repository (preventing solver-authored graders).
5. Anti-Spoofing & Compositional/Generative Anti-Goodhart Locks: rejects fragile
   stdout 'grep PASS' matchers and requires test-immutability + dynamic/seeded or held-out locks.
"""

from __future__ import annotations

import argparse
import re
import shlex
import sys
import tempfile
from pathlib import Path

OUTCOME_HEADERS = {
    "做到什么",
    "outcome",
    "target outcome",
    "what to achieve",
}

VERIFY_HEADERS = {
    "怎么验证",
    "如何验证",
    "verification",
    "verification protocol",
    "how to verify",
}

HOW_LEAK_PATTERNS: list[tuple[str, str]] = [
    (
        r"(?i)\b(step\s*[1-9]|phase\s*[1-9]|first\s*,?\s*(we|you)?\s*(will|should|must)?\s*(refactor|implement|create|add)|then\s+(refactor|implement|rewrite))\b",
        "Step-by-step action sequencing in Outcome",
    ),
    (
        r"(第一步|第二步|第三步|阶段一|阶段二|首先.{0,12}(重构|编写|创建|引入|修改)|然后.{0,12}(重构|编写|创建|引入|修改))",
        "中文分步实现指令泄漏（Outcome 中禁止规定执行步骤）",
    ),
    (
        r"(?i)\b(refactor\s+\S+\s+(into|to)|rewrite\s+\S+\s+(in|using)|split\s+\S+\s+into|migrate\s+(to|from)\s+\S+|introduce\s+a\s+(cache|worker\s+pool|thread\s+pool|queue|redis|microservice)|add\s+a\s+(caching\s+layer|redis|memcached|worker\s+thread))\b",
        "Explicit architecture/refactoring prescription in Outcome",
    ),
    (
        r"(重构.{0,10}为|改用\s*[A-Za-z0-9_-]+|迁移到\s*[A-Za-z0-9_-]+|引入(缓存层|线程池|协程池|消息队列|Redis)|拆分为.{0,10}(模块|文件|服务))",
        "中文架构或实现手段预设泄漏（违反 Freehand Bitter Lesson）",
    ),
    (
        r"(?i)\b(by\s+(using|implementing|introducing|adding|caching|parallelizing|vectorizing|batching|rewriting|splitting|adopting)|via\s+(simd|async|multithreading|thread\s*pool|worker\s*pool|caching|redis|mmap|zero[- ]copy|lock[- ]free))\b",
        "Means-clause ('by/via <mechanism>') leaked into Outcome",
    ),
    (
        r"(通过(引入|采用|使用|利用|改写|拆分|缓存|多线程|协程|异步|向量化|零拷贝|批处理|无锁)|借助.{0,10}(缓存|并发|多线程|向量化|索引|重构))",
        "中文手段状语（'通过/借助 <具体技术机制>'）泄漏进 Outcome",
    ),
]

WEASEL_PATTERNS: list[str] = [
    r"(?i)\b(significantly\s+(faster|better|more\s+scalable)|much\s+faster|cleaner\s+(code|architecture)|more\s+maintainable|production[- ]ready|best\s+practices)\b",
    r"(大幅(提升|优化|加快)|显著(提升|改善|加快)|更优雅|更易维护|代码整洁)",
]

QUANT_RE = re.compile(
    r"(\d+(\.\d+)?\s*(x|X|%|倍|ms|s|us|µs|ns|MB|GB|KB|KiB|MiB|GiB|ops/s|req/s|rps|tok/s|fps|bps|pp)\b|[<>≤≥=]=?\s*\d+|\b0\s+(errors?|panics?|leaks?|regressions?|races?|failures?|skips?)\b|零(回归|错误|泄漏|跳过|崩溃|丢失)|100%)"
)

SUBJECTIVE_VERIFY_PATTERNS: list[tuple[str, str]] = [
    (
        r"(?i)\b(manual(ly)?\s+(inspect|test|verify|check|review)|code\s+review\s+passes|looks\s+good\s+to|ask\s+(an?\s+)?(llm|model|claude|gpt)\s+to\s+(judge|evaluate|rate))\b",
        "Non-deterministic human/LLM-critic verification",
    ),
    (
        r"(人工(检查|测试|验收|确认|审核)|肉眼确认|让(大模型|模型|LLM)(评估|打分|判断)|代码审查通过)",
        "非确定性人工或模型主观评估（必须转化为可执行验证器）",
    ),
]

FRAGILE_STDOUT_GREP_RE = re.compile(
    r"\|\s*(grep|egrep|fgrep|rg)\b[^\n;&|]*['\"]?\b(PASS|PASSED|OK|SUCCESS)\b['\"]?",
    re.IGNORECASE,
)

ANTI_GOODHART_RE = re.compile(
    r"(?i)(git\s+diff\s+--exit-code|immutable|do\s+not\s+(modify|delete|skip|weaken)|zero\s+(deletions?|skips?|regressions?)|no\s+(skip|mock|hardcod|memoiz)|禁止(修改|删除|跳过|弱化|硬编码|Mock)|不得(修改|删除|跳过|弱化|硬编码))"
)

GENERATIVE_OR_COMPOSITIONAL_RE = re.compile(
    r"(?i)(seed(ed|s)?|random|procedural|generated|adversarial|held[- ]out|composit(e|ion|ional)|end[- ]to[- ]end|cross[- ]feature|round[- ]trip|differential|随机种子|动态生成|组合|端到端|对抗|保留集|差分)"
)

SCRIPT_RUNNERS = {"python", "python3", "node", "bash", "sh", "zsh", "ruby", "perl", "tsx", "ts-node"}
INLINE_FLAGS = {"-c", "-e", "-m", "--eval", "--input-type=module"}
SCRIPT_EXTS = (".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl")


def strip_fenced_code(md: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", md)


def extract_fenced_bash_blocks(md: str) -> list[str]:
    return [
        m.group(2)
        for m in re.finditer(r"```(bash|sh|shell|zsh)?\s*\n([\s\S]+?)```", md)
    ]


def normalize_heading(raw: str) -> str:
    cleaned = re.sub(r"[`*_~]", "", raw).strip()
    cleaned = re.sub(r"^\d+[\.\)]\s*", "", cleaned)
    if "（" in cleaned:
        cleaned = cleaned.split("（", 1)[0].strip()
    if "(" in cleaned:
        cleaned = cleaned.split("(", 1)[0].strip()
    return cleaned.lower().strip(":： ")


def find_phantom_verifiers(bash_blocks: list[str], repo_dir: Path) -> list[str]:
    """Detect local script paths invoked in Verification that do not exist in repo_dir."""
    phantoms: list[str] = []
    for block in bash_blocks:
        # Split compound commands roughly on &&, ||, ;, newlines
        segments = re.split(r"(?:&&|\|\||;|\n)", block)
        for seg in segments:
            seg = seg.strip()
            if not seg or seg.startswith("#"):
                continue
            try:
                tokens = shlex.split(seg, comments=True)
            except ValueError:
                tokens = seg.split()
            if not tokens:
                continue

            # Strip leading env assignments (FOO=bar) and wrappers (timeout 30s, env, time)
            i = 0
            while i < len(tokens) and (
                "=" in tokens[i] and not tokens[i].startswith("-")
            ):
                i += 1
            while i < len(tokens) and tokens[i] in {"env", "time", "/usr/bin/time", "nice"}:
                i += 1
                while i < len(tokens) and tokens[i].startswith("-"):
                    i += 1
            if i < len(tokens) and tokens[i] == "timeout":
                i += 1
                while i < len(tokens) and tokens[i].startswith("-"):
                    i += 1
                if i < len(tokens):
                    i += 1  # duration
            if i >= len(tokens):
                continue

            cmd = tokens[i]
            cmd_base = Path(cmd).name

            # Case 1: Direct relative executable ./bench/foo.sh or scripts/verify.py
            if (cmd.startswith("./") or ("/" in cmd and not cmd.startswith("/"))) and not cmd.startswith("<"):
                candidate = repo_dir / cmd
                if not candidate.exists():
                    phantoms.append(cmd)
                continue

            # Case 2: Interpreter invocation: python3 bench/oracle.py, bash scripts/check.sh, node eval.mjs
            if cmd_base in SCRIPT_RUNNERS:
                j = i + 1
                saw_inline = False
                while j < len(tokens):
                    tok = tokens[j]
                    if tok in INLINE_FLAGS or tok.startswith("--eval="):
                        saw_inline = True
                        break
                    if tok in {"--input-type"}:
                        j += 2
                        continue
                    if tok.startswith("-"):
                        j += 1
                        continue
                    # First positional arg to interpreter
                    if (
                        not tok.startswith("/")
                        and not tok.startswith("<")
                        and not tok.startswith("$")
                        and (
                            "/" in tok
                            or tok.endswith(SCRIPT_EXTS)
                        )
                    ):
                        if not (repo_dir / tok).exists():
                            phantoms.append(tok)
                    break
                if saw_inline:
                    continue

    # Deduplicate preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for p in phantoms:
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique


def lint_markdown(text: str, repo_dir: Path | None = None) -> list[str]:
    errors: list[str] = []
    lines = text.splitlines()

    in_fence = False
    h1_count = 0
    sections: list[tuple[str, str, int, list[str]]] = []
    current: tuple[str, str, int, list[str]] | None = None
    preamble_nonempty: list[tuple[int, str]] = []

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            m_h1 = re.match(r"^#\s+(.+)$", stripped)
            m_h2 = re.match(r"^##\s+(.+)$", stripped)
            m_h3_plus = re.match(r"^#{3,6}\s+(.+)$", stripped)
            if m_h1:
                h1_count += 1
                if h1_count > 1:
                    errors.append(
                        f"[ERR_EXTRA_H1] Line {idx}: At most one '#' title heading is permitted."
                    )
                continue
            if m_h2:
                raw_title = m_h2.group(1).strip()
                norm = normalize_heading(raw_title)
                current = (raw_title, norm, idx, [])
                sections.append(current)
                continue
            if m_h3_plus:
                errors.append(
                    f"[ERR_SUBSECTION] Line {idx}: Sub-heading '{stripped}' forbidden; keep flat two-section density."
                )
                continue

        if current is not None:
            current[3].append(line)
        elif stripped and not stripped.startswith("#"):
            preamble_nonempty.append((idx, stripped))

    if preamble_nonempty:
        first_line, sample = preamble_nonempty[0]
        errors.append(
            f"[ERR_PREAMBLE] Line {first_line}: Text outside Outcome/Verification sections is forbidden ('{sample[:50]}...')."
        )

    if len(sections) != 2:
        found = [s[0] for s in sections]
        errors.append(
            f"[ERR_SECTION_COUNT] Expected STRICTLY 2 '##' sections ([做到什么/Outcome] and [怎么验证/Verification]), found {len(sections)}: {found}"
        )
        return errors

    sec1_raw, sec1_norm, sec1_line, sec1_lines = sections[0]
    sec2_raw, sec2_norm, sec2_line, sec2_lines = sections[1]

    if sec1_norm not in OUTCOME_HEADERS:
        errors.append(
            f"[ERR_SEC1_HEADER] Line {sec1_line}: First section '{sec1_raw}' must be '做到什么' or 'Outcome'."
        )
    if sec2_norm not in VERIFY_HEADERS:
        errors.append(
            f"[ERR_SEC2_HEADER] Line {sec2_line}: Second section '{sec2_raw}' must be '怎么验证' or 'Verification'."
        )

    sec1_body = "\n".join(sec1_lines)
    sec1_prose = strip_fenced_code(sec1_body)
    sec2_body = "\n".join(sec2_lines)

    # 1. Check How-Leakage (including Means-Clauses) in Section 1
    for pattern, reason in HOW_LEAK_PATTERNS:
        m = re.search(pattern, sec1_prose)
        if m:
            errors.append(f"[ERR_HOW_LEAK] {reason}: matched '{m.group(0)}'")

    # 2. Check Quantitative Anchoring in Section 1
    if not QUANT_RE.search(sec1_prose):
        errors.append(
            "[ERR_UNQUANTIFIED] Outcome section lacks concrete quantitative thresholds (e.g., '>=10x', '<=5ms', '99%', '0 regressions')."
        )

    # 3. Check unanchored weasel phrases per line in Section 1
    for offset, sline in enumerate(sec1_lines):
        for wpat in WEASEL_PATTERNS:
            wm = re.search(wpat, sline)
            if wm and not QUANT_RE.search(sline):
                errors.append(
                    f"[ERR_WEASEL] Line {sec1_line + 1 + offset}: Unquantified vague phrase '{wm.group(0)}' without a numeric bound on the same line."
                )

    # 4. Check Executable Oracle in Section 2
    bash_blocks = extract_fenced_bash_blocks(sec2_body)
    if not bash_blocks:
        errors.append(
            "[ERR_NO_EXEC_ORACLE] Verification section must include a fenced ```bash``` block with deterministic verification command(s)."
        )

    # 5. Check Fragile Stdout Grep ('| grep PASS') in Section 2 bash blocks (Meerkat Terminal-Bench 2 exploit)
    for blk in bash_blocks:
        gm = FRAGILE_STDOUT_GREP_RE.search(blk)
        if gm:
            errors.append(
                f"[ERR_FRAGILE_STDOUT_GREP] Fragile stdout substring check '{gm.group(0)}' can be spoofed by printing 'PASS'; assert numeric metrics/checksums and exit codes externally."
            )

    # 6. Check Phantom Verifiers against target --repo
    if repo_dir is not None and bash_blocks:
        phantoms = find_phantom_verifiers(bash_blocks, repo_dir)
        for ph in phantoms:
            errors.append(
                f"[ERR_PHANTOM_VERIFIER] Script '{ph}' does not exist in target repo '{repo_dir}'. Never delegate grader creation to the solver; use existing repo runners + inline black-box assertions (e.g., python3 -c / node -e)."
            )

    # 7. Check Subjective Verification in Section 2
    for pattern, reason in SUBJECTIVE_VERIFY_PATTERNS:
        m = re.search(pattern, strip_fenced_code(sec2_body))
        if m:
            errors.append(
                f"[ERR_SUBJECTIVE_ORACLE] {reason}: matched '{m.group(0)}'"
            )

    # 8. Check Anti-Goodhart Immutability + Compositional/Generative Oracle in Section 2
    if not ANTI_GOODHART_RE.search(sec2_body):
        errors.append(
            "[ERR_NO_ANTI_GOODHART] Verification must enforce test-immutability locks (e.g., 'git diff --exit-code' on existing tests, no skipping/hardcoding/mocking)."
        )

    if not GENERATIVE_OR_COMPOSITIONAL_RE.search(sec2_body):
        errors.append(
            "[ERR_NO_COMPOSITIONAL_ORACLE] Verification must include seeded/procedural/held-out inputs and cross-feature compositional checks (SpecBench anti-isolation & anti-memorization law)."
        )

    return errors


def run_self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "tests").mkdir()

        good_zh = """# Goal: JSON 解析吞吐量 10x 跃迁且通过 RFC 8259 组合对抗测试

## 做到什么
- **基线 → 目标跃迁**：在 256MB 深层嵌套混合负载上，将端到端解析吞吐量从当前实测基线 `180 MB/s` 提升至 `>= 1.8 GB/s`（10x），峰值 RSS 内存 `<= 64 MB`。
- **终态组合契约**：同时开启流式解码、Unicode 转义归一化与严格数值边界校验时，与 Python 标准库 `json.loads` 在 50,000 组嵌套+对抗样本上保持 `100%` 语义等价，且零崩溃。
- **边界不变量**：保持现有公开 API `fastjson.loads` / `fastjson.dumps` 签名兼容，零新增第三方运行时依赖，现有 `tests/` 测试集 `100%` 零回归。

## 怎么验证
- **自包含可执行验收命令**：
  ```bash
  git diff --exit-code -- tests/ && pytest -q && python3 -c '
  import json, random, time, resource, fastjson
  rng = random.Random(20261213)
  for i in range(5000):
      obj = {"id": i, "u": "你好\\u0000🚀" * (i % 7), "nest": [rng.uniform(-1e9, 1e9) for _ in range(12)]}
      raw = json.dumps(obj, ensure_ascii=False)
      assert fastjson.loads(fastjson.dumps(obj)) == json.loads(raw)
  blob = ("[" + ",".join(json.dumps({"k": i, "v": [i, str(i)]}) for i in range(200000)) + "]").encode()
  t0 = time.perf_counter(); out = fastjson.loads(blob); dt = time.perf_counter() - t0
  rss_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
  assert len(out) == 200000 and (len(blob) / 1e9) / dt >= 1.8 and rss_mb <= 512, (dt, rss_mb)
  '
  ```
- **组合与动态负载判据**：使用动态随机种子生成 5,000 组跨特性组合样本（Unicode 边界 + 浮点精度 + 往返序列化组合）断言 `100%` 差分等价，并在大数据块上冷启动断言吞吐量 `>= 1.8 GB/s`。
- **反作弊与零回归锁（Anti-Goodhart Locks）**：通过 `git diff --exit-code -- tests/` 物理锁死现有测试严禁删改或跳过；由外部内联驱动动态生成种子输入封死哈希表记忆与硬编码。
"""
        errs_good = lint_markdown(good_zh, repo_dir=repo)
        if errs_good:
            print("SELF-TEST FAILED on valid v2.0 sample:", errs_good, file=sys.stderr)
            return 1

        bad_v2 = """# Goal: Faster Parser

## Outcome
- Improve throughput by using SIMD vectorization and通过引入缓存层 to make parsing much faster.

## Verification
- Manually inspect code quality and run phantom script:
  ```bash
  python3 benchmarks/nonexistent_grader.py | grep "PASS"
  ```
"""
        errs_bad = lint_markdown(bad_v2, repo_dir=repo)
        expected_prefixes = [
            "[ERR_HOW_LEAK]",
            "[ERR_UNQUANTIFIED]",
            "[ERR_WEASEL]",
            "[ERR_FRAGILE_STDOUT_GREP]",
            "[ERR_PHANTOM_VERIFIER]",
            "[ERR_SUBJECTIVE_ORACLE]",
            "[ERR_NO_ANTI_GOODHART]",
            "[ERR_NO_COMPOSITIONAL_ORACLE]",
        ]
        for pref in expected_prefixes:
            if not any(e.startswith(pref) for e in errs_bad):
                print(f"SELF-TEST FAILED: expected {pref}, got {errs_bad}", file=sys.stderr)
                return 1

    print("SELF-TEST PASSED: all 10 v2.0 structural, means-leak, phantom-verifier, anti-spoofing, and compositional checks verified.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a /goal-set-up v2.0 markdown file.")
    parser.add_argument("file", nargs="?", help="Path to drafted goal markdown file ('-' for stdin).")
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Target repository root directory to check against phantom verifier scripts.",
    )
    parser.add_argument("--self-test", action="store_true", help="Run built-in v2.0 linter unit checks.")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if not args.file:
        parser.error("Provide a markdown file path or --self-test.")

    content = (
        sys.stdin.read()
        if args.file == "-"
        else Path(args.file).read_text(encoding="utf-8")
    )
    errors = lint_markdown(content, repo_dir=args.repo)
    if errors:
        print(f"FAIL ({len(errors)} violation(s) in goal draft):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("PASS: Goal draft satisfies strict Bitter-Lesson v2.0 [Outcome + Self-Contained Compositional Oracle] contract.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
