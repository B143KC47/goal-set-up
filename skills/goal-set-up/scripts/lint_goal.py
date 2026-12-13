#!/usr/bin/env python3
"""Deterministic Bitter-Lesson linter for /goal-set-up drafts.

Enforces:
1. Strict two-section structure: ONLY [做到什么 / Outcome] + [怎么验证 / Verification].
2. Zero How-Leakage: rejects implementation plans, step-by-step recipes, or tool/architecture prescriptions in Outcome.
3. Quantitative anchoring: requires concrete numeric bounds and rejects unanchored weasel comparatives.
4. Executable Oracle & Anti-Goodhart Lock: requires runnable shell command(s), rejects subjective/LLM-judge-only checks, and verifies anti-reward-hacking locks.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

OUTCOME_HEADERS = {
    "做到什么",
    "outcome",
    "target outcome",
    "what to achieve",
    "goal",
    "objective",
}

VERIFY_HEADERS = {
    "怎么验证",
    "如何验证",
    "verification",
    "verification protocol",
    "how to verify",
    "acceptance verification",
}

HOW_LEAK_PATTERNS: list[tuple[str, str]] = [
    (
        r"(?i)\b(step\s*[1-9]|phase\s*[1-9]|first\s*,?\s*(we|you)?\s*(will|should|must)?\s*(refactor|implement|create|add)|then\s+(refactor|implement|rewrite))\b",
        "Step-by-step action sequencing detected in Outcome",
    ),
    (
        r"(第一步|第二步|第三步|阶段一|阶段二|首先.{0,12}(重构|编写|创建|引入|修改)|然后.{0,12}(重构|编写|创建|引入|修改))",
        "中文分步实现指令泄漏（Outcome 中禁止规定执行步骤）",
    ),
    (
        r"(?i)\b(refactor\s+\S+\s+(into|to)|rewrite\s+\S+\s+(in|using)|split\s+\S+\s+into|migrate\s+(to|from)\s+\S+|introduce\s+a\s+(cache|worker\s+pool|thread\s+pool|queue|redis|microservice)|add\s+a\s+(caching\s+layer|redis|memcached|worker\s+thread))\b",
        "Implementation/architecture prescription detected in Outcome",
    ),
    (
        r"(重构.{0,10}为|改用\s*[A-Za-z0-9_-]+|迁移到\s*[A-Za-z0-9_-]+|引入(缓存层|线程池|协程池|消息队列|Redis)|拆分为.{0,10}(模块|文件|服务))",
        "中文架构或实现手段预设泄漏（违反 Bitter Lesson）",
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
        "Non-deterministic human/LLM-critic verification detected",
    ),
    (
        r"(人工(检查|测试|验收|确认|审核)|肉眼确认|让(大模型|模型|LLM)(评估|打分|判断)|代码审查通过)",
        "非确定性人工或模型主观评估（必须转化为可执行验证器）",
    ),
]

ANTI_GOODHART_RE = re.compile(
    r"(?i)(immutable|do\s+not\s+(modify|delete|skip|weaken)|zero\s+(deletions?|skips?|regressions?)|no\s+(skip|mock|hardcod|memoiz)|held[- ]out|anti[- ]goodhart|existing\s+tests?\s+must\s+pass|禁止(修改|删除|跳过|弱化|硬编码|Mock)|不得(修改|删除|跳过|弱化|硬编码)|零回归|保留集|冷启动|独立随机种子)"
)


def strip_fenced_code(md: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", md)


def normalize_heading(raw: str) -> str:
    cleaned = re.sub(r"[`*_~]", "", raw).strip()
    cleaned = re.sub(r"^\d+[\.\)]\s*", "", cleaned)
    if "（" in cleaned:
        cleaned = cleaned.split("（", 1)[0].strip()
    if "(" in cleaned:
        cleaned = cleaned.split("(", 1)[0].strip()
    return cleaned.lower().strip(":： ")


def lint_markdown(text: str) -> list[str]:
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

    # Check How-Leakage in Section 1
    for pattern, reason in HOW_LEAK_PATTERNS:
        m = re.search(pattern, sec1_prose)
        if m:
            errors.append(f"[ERR_HOW_LEAK] {reason}: matched '{m.group(0)}'")

    # Check Quantitative Anchoring in Section 1
    if not QUANT_RE.search(sec1_prose):
        errors.append(
            "[ERR_UNQUANTIFIED] Outcome section lacks concrete quantitative thresholds (e.g., '>=10x', '<=5ms', '99%', '0 regressions')."
        )

    # Check unanchored weasel phrases per line in Section 1
    for offset, sline in enumerate(sec1_lines):
        for wpat in WEASEL_PATTERNS:
            wm = re.search(wpat, sline)
            if wm and not QUANT_RE.search(sline):
                errors.append(
                    f"[ERR_WEASEL] Line {sec1_line + 1 + offset}: Unquantified vague phrase '{wm.group(0)}' without a numeric bound on the same line."
                )

    # Check Executable Oracle in Section 2
    has_code_block = bool(
        re.search(r"```(bash|sh|shell|zsh)?\s*\n[\s\S]+?```", sec2_body)
    )
    if not has_code_block:
        errors.append(
            "[ERR_NO_EXEC_ORACLE] Verification section must include a fenced ```bash``` block with deterministic verification command(s)."
        )

    for pattern, reason in SUBJECTIVE_VERIFY_PATTERNS:
        m = re.search(pattern, strip_fenced_code(sec2_body))
        if m:
            errors.append(
                f"[ERR_SUBJECTIVE_ORACLE] {reason}: matched '{m.group(0)}'"
            )

    if not ANTI_GOODHART_RE.search(sec2_body):
        errors.append(
            "[ERR_NO_ANTI_GOODHART] Verification section must state explicit Anti-Goodhart / zero-regression locks (e.g., immutable existing tests, no skipping/hardcoding, held-out seeds)."
        )

    return errors


def run_self_test() -> int:
    good_zh = """# Goal: JSON 解析吞吐量 10x 跃迁且通过 RFC 8259 全量酷刑测试集

## 做到什么
- **核心跃迁（Baseline → Target）**：在 1GB 真实嵌套负载上，将吞吐量从当前实测基线 `180 MB/s` 提升至 `>= 1.8 GB/s`（10x），峰值 RSS 内存 `<= 64 MB`。
- **终态能力契约**：完整通过 JSONTestSuite 全部 318 个合规与边缘对抗用例（含深层嵌套、非法 UTF-8 序列、精度边界），与标准参考输出保持 100% 语义等价。
- **边界不变量**：保持现有公开 API 签名与错误返回类型兼容，零新增外部运行时依赖，现有全部单元测试 100% 零回归。

## 怎么验证
- **可执行验收命令**：
  ```bash
  cargo test --workspace --locked && ./bench/verify_rfc8259_and_throughput.sh --min-gbps 1.8 --max-rss-mb 64 --runs 5
  ```
- **评测负载与判据**：在 5 组独立随机种子生成的 1GB 混合语料（Twitter/Citm/Canada + 随机对抗变异）上冷启动运行 5 次，中位吞吐量 `>= 1.8 GB/s`，峰值 RSS `<= 64 MB`，318 项酷刑测试判定一致率 `100%`。
- **反作弊与零回归锁（Anti-Goodhart Locks）**：禁止修改、删除或跳过现有 `tests/` 下任何断言；禁止针对基准测试文件名或输入哈希做硬编码缓存；评测脚本使用未公开随机种子动态生成校验输入，确保零回归。
"""
    bad_leak = """# Goal: Optimize Parser

## Background
Some extra prose section.

## Outcome
- Step 1: Refactor parser.rs into a SIMD tokenizer and introduce a thread pool cache to make it significantly faster.

## Verification
- Manually inspect the benchmark output and ask an LLM to evaluate code quality.
"""
    errs_good = lint_markdown(good_zh)
    if errs_good:
        print("SELF-TEST FAILED on valid sample:", errs_good, file=sys.stderr)
        return 1

    errs_bad = lint_markdown(bad_leak)
    expected_codes = {
        "[ERR_SECTION_COUNT]",
    }
    if not errs_bad or not any(
        any(e.startswith(c) for c in expected_codes) for e in errs_bad
    ):
        print("SELF-TEST FAILED to catch invalid section structure:", errs_bad, file=sys.stderr)
        return 1

    bad_two_sec = """# Goal: Optimize Parser

## Outcome
- Step 1: Refactor parser.rs into a thread pool and add a caching layer to make it significantly faster.

## Verification
- Manually verify the app works faster.
"""
    errs_bad2 = lint_markdown(bad_two_sec)
    required_prefixes = [
        "[ERR_HOW_LEAK]",
        "[ERR_UNQUANTIFIED]",
        "[ERR_WEASEL]",
        "[ERR_NO_EXEC_ORACLE]",
        "[ERR_SUBJECTIVE_ORACLE]",
        "[ERR_NO_ANTI_GOODHART]",
    ]
    for pref in required_prefixes:
        if not any(e.startswith(pref) for e in errs_bad2):
            print(f"SELF-TEST FAILED: expected {pref}, got {errs_bad2}", file=sys.stderr)
            return 1

    print("SELF-TEST PASSED: all structural, how-leak, quantitative, and oracle checks verified.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a /goal-set-up markdown file.")
    parser.add_argument("file", nargs="?", help="Path to drafted goal markdown file ('-' for stdin).")
    parser.add_argument("--self-test", action="store_true", help="Run built-in linter unit checks.")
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
    errors = lint_markdown(content)
    if errors:
        print(f"FAIL ({len(errors)} violation(s) in goal draft):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("PASS: Goal draft satisfies strict Bitter-Lesson [Outcome + Verification] contract.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
