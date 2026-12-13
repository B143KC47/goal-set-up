#!/usr/bin/env bash
# Fast, zero-dependency, read-only repository snapshot probe for /goal-set-up v2.0.
# Extracts stack, toolchain readiness (READY vs COLD), public API boundary, CI verifiers, and hotspots.
set -euo pipefail

TARGET_DIR="${1:-.}"
if [ ! -d "$TARGET_DIR" ]; then
  echo "ERROR: Directory not found: $TARGET_DIR" >&2
  exit 1
fi
cd "$TARGET_DIR"

echo "=== [1] REPO IDENTITY ==="
echo "Path: $(pwd)"
COMMITS=0
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  BRANCH="$(git symbolic-ref --short HEAD 2>/dev/null || git rev-parse --short HEAD 2>/dev/null || echo 'unborn')"
  COMMITS="$(git rev-list --count HEAD 2>/dev/null || echo 0)"
  DIRTY="$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')"
  echo "Git: branch=$BRANCH commits=$COMMITS dirty_entries=$DIRTY"
  if [ "$COMMITS" -gt 0 ]; then
    echo "Recent commits:"
    git log -n 5 --oneline 2>/dev/null | sed 's/^/  /'
  fi
else
  echo "Git: not a git repository"
fi

echo ""
echo "=== [2] ENVIRONMENT & TOOLCHAIN READINESS (<=20s Live Baseline Gate) ==="
check_ready() {
  local label="$1" cond="$2"
  if eval "$cond"; then echo "  $label: READY"; else echo "  $label: COLD"; fi
}
[ -f "package.json" ] && check_ready "Node/JS (node_modules)" "[ -d node_modules ] && command -v node >/dev/null 2>&1"
if [ -f "pyproject.toml" ] || [ -f "setup.py" ] || compgen -G "requirements*.txt" >/dev/null; then
  check_ready "Python (venv or pytest)" "([ -d .venv ] || [ -d venv ] || command -v pytest >/dev/null 2>&1) && command -v python3 >/dev/null 2>&1"
fi
[ -f "Cargo.toml" ] && check_ready "Rust (cargo + target)" "command -v cargo >/dev/null 2>&1 && [ -d target ]"
[ -f "go.mod" ] && check_ready "Go (go toolchain)" "command -v go >/dev/null 2>&1"
( [ -f "Makefile" ] || [ -f "CMakeLists.txt" ] ) && check_ready "C/C++/Make" "command -v make >/dev/null 2>&1"

echo ""
echo "=== [3] STACK, MANIFESTS & PUBLIC ENTRYPOINTS ==="
if git rev-parse --is-inside-work-tree >/dev/null 2>&1 && [ "$(git ls-files | wc -l)" -gt 0 ]; then
  FILE_LIST_CMD=(git ls-files)
else
  FILE_LIST_CMD=(find . -type f -not -path '*/.*' -not -path './node_modules/*' -not -path './target/*' -not -path './venv/*' -not -path './.venv/*' -not -path './dist/*' -not -path './build/*')
fi

TOTAL_FILES="$("${FILE_LIST_CMD[@]}" | wc -l | tr -d ' ')"
echo "Tracked/source files: $TOTAL_FILES"
"${FILE_LIST_CMD[@]}" | sed 's|^\./||' | awk -F/ '{print $NF}' | awk -F. 'NF>1 {print "."$NF} NF==1 {print "(no-ext)"}' | sort | uniq -c | sort -rn | head -n 8 | sed 's/^/  /'

echo "Public Entrypoints / API Surface candidates:"
"${FILE_LIST_CMD[@]}" | sed 's|^\./||' \
  | grep -E '(^(src/)?(main|lib|index|mod|cli|app)\.[a-z]+$|^cmd/[^/]+/main\.go$|/__init__\.py$|^bin/|^SKILL\.md$|^plugin\.json$)' \
  | head -n 15 | sed 's/^/  /' || echo "  (inspect manifest)"

echo ""
echo "=== [4] EXISTING VERIFICATION & CI COMMANDS ==="
echo "Existing Test / Benchmark / Fuzz files:"
"${FILE_LIST_CMD[@]}" | sed 's|^\./||' \
  | grep -Ei '(^|/)(test|tests|spec|specs|bench|benches|benchmark|benchmarks|eval|evals|fuzz|perf)(/|_|\.|-)|(_test\.|\.test\.|\.spec\.|test_)' \
  | head -n 20 | sed 's/^/  /' || echo "  (none detected)"

if [ -d ".github/workflows" ]; then
  echo "CI workflow run commands (.github/workflows):"
  grep -RInE '^\s*run:\s*' .github/workflows/ 2>/dev/null | head -n 15 | sed 's/^/  /' || true
fi
if [ -f "package.json" ] && command -v python3 >/dev/null 2>&1; then
  echo "package.json scripts:"
  python3 -c 'import json; d=json.load(open("package.json")); [print(f"  {k}: {v}") for k,v in d.get("scripts",{}).items()]' 2>/dev/null || true
fi
if [ -f "pyproject.toml" ] && command -v python3 >/dev/null 2>&1; then
  echo "pyproject.toml scripts/pytest:"
  grep -En '(\[project\.scripts\]|\[tool\.pytest|addopts|testpaths)' pyproject.toml 2>/dev/null | head -n 10 | sed 's/^/  /' || true
fi
if [ -f "Makefile" ]; then
  echo "Makefile targets:"
  grep -E '^[a-zA-Z0-9_-]+:' Makefile 2>/dev/null | cut -d: -f1 | head -n 15 | sed 's/^/  /' || true
fi

echo ""
echo "=== [5] LARGEST FILES & CHURN HOTSPOTS ==="
"${FILE_LIST_CMD[@]}" | sed 's|^\./||' \
  | grep -Ev '(\.lock$|package-lock\.json$|yarn\.lock$|pnpm-lock\.yaml$|\.min\.|\.svg$|\.png$|\.jpg$|\.pdf$|\.woff)' \
  | head -n 400 \
  | xargs -r wc -l 2>/dev/null \
  | grep -v ' total$' \
  | sort -rn \
  | head -n 10 \
  | sed 's/^/  /' || true

if [ "${COMMITS:-0}" -gt 0 ]; then
  echo "Top churn hotspots (last 50 commits):"
  git log -n 50 --name-only --pretty=format: 2>/dev/null \
    | grep -v '^$' | sort | uniq -c | sort -rn | head -n 8 | sed 's/^/  /' || true
fi

echo ""
echo "=== [6] BOTTLENECK MARKERS ==="
if command -v rg >/dev/null 2>&1; then
  rg -n --no-heading -m 2 '\b(TODO|FIXME|HACK|PERF|OPTIMIZE|BOTTLENECK)\b' . 2>/dev/null | head -n 10 | sed 's/^/  /' || echo "  (none)"
else
  grep -RInE '\b(TODO|FIXME|HACK|PERF|OPTIMIZE|BOTTLENECK)\b' . --exclude-dir=.git --exclude-dir=node_modules 2>/dev/null | head -n 10 | sed 's/^/  /' || echo "  (none)"
fi
