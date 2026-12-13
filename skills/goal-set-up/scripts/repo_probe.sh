#!/usr/bin/env bash
# Fast, zero-dependency, read-only repository reconnaissance probe for /goal-set-up.
# Compresses stack, scale, git churn hotspots, and verification surface into <120 lines.
set -euo pipefail

TARGET_DIR="${1:-.}"
if [ ! -d "$TARGET_DIR" ]; then
  echo "ERROR: Directory not found: $TARGET_DIR" >&2
  exit 1
fi
cd "$TARGET_DIR"

echo "=== [1] REPO IDENTITY ==="
echo "Path: $(pwd)"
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
echo "=== [2] STACK & MANIFESTS ==="
find . -maxdepth 3 \
  -not -path '*/.*' \
  -not -path './node_modules*' \
  -not -path './target*' \
  -not -path './dist*' \
  -not -path './build*' \
  -not -path './venv*' \
  \( -name 'package.json' -o -name 'pyproject.toml' -o -name 'setup.py' \
     -o -name 'requirements*.txt' -o -name 'Cargo.toml' -o -name 'go.mod' \
     -o -name 'Makefile' -o -name 'justfile' -o -name 'CMakeLists.txt' \
     -o -name 'Dockerfile' -o -name 'pom.xml' -o -name 'build.gradle*' \
     -o -name 'README*' \) 2>/dev/null | sort | head -n 30 | sed 's/^/  /'
if [ -d ".github/workflows" ]; then
  find .github/workflows -maxdepth 1 -type f \( -name '*.yml' -o -name '*.yaml' \) 2>/dev/null | sort | sed 's/^/  /'
fi

echo ""
echo "=== [3] SCALE & EXTENSION DISTRIBUTION ==="
if git rev-parse --is-inside-work-tree >/dev/null 2>&1 && [ "$(git ls-files | wc -l)" -gt 0 ]; then
  FILE_LIST_CMD=(git ls-files)
else
  FILE_LIST_CMD=(find . -type f -not -path '*/.*' -not -path './node_modules/*' -not -path './target/*' -not -path './venv/*' -not -path './dist/*' -not -path './build/*')
fi

TOTAL_FILES="$("${FILE_LIST_CMD[@]}" | wc -l | tr -d ' ')"
echo "Tracked/source files: $TOTAL_FILES"
"${FILE_LIST_CMD[@]}" | sed 's|^\./||' | awk -F/ '{print $NF}' | awk -F. 'NF>1 {print "."$NF} NF==1 {print "(no-ext)"}' | sort | uniq -c | sort -rn | head -n 10 | sed 's/^/  /'

echo ""
echo "=== [4] LARGEST SOURCE FILES & CHURN HOTSPOTS ==="
echo "Largest files (lines):"
"${FILE_LIST_CMD[@]}" \
  | grep -Ev '(\.lock$|package-lock\.json$|yarn\.lock$|pnpm-lock\.yaml$|\.min\.|\.svg$|\.png$|\.jpg$|\.pdf$|\.woff)' \
  | head -n 400 \
  | xargs -r wc -l 2>/dev/null \
  | grep -v ' total$' \
  | sort -rn \
  | head -n 10 \
  | sed 's/^/  /' || true

if git rev-parse --is-inside-work-tree >/dev/null 2>&1 && [ "${COMMITS:-0}" -gt 0 ]; then
  echo "Top churn hotspots (last 50 commits):"
  git log -n 50 --name-only --pretty=format: 2>/dev/null \
    | grep -v '^$' \
    | sort | uniq -c | sort -rn | head -n 8 | sed 's/^/  /' || true
fi

echo ""
echo "=== [5] VERIFICATION & BENCHMARK SURFACE ==="
echo "Test / Benchmark / Fuzz paths:"
"${FILE_LIST_CMD[@]}" \
  | grep -Ei '(^|/)(test|tests|spec|specs|bench|benches|benchmark|benchmarks|eval|evals|fuzz|perf)(/|_|\.|-)|(_test\.|\.test\.|\.spec\.|test_)' \
  | head -n 25 | sed 's/^/  /' || echo "  (none detected)"

if [ -f "package.json" ] && command -v python3 >/dev/null 2>&1; then
  echo "package.json scripts:"
  python3 -c 'import json; d=json.load(open("package.json")); [print(f"  {k}: {v}") for k,v in d.get("scripts",{}).items()]' 2>/dev/null || true
fi
if [ -f "Makefile" ]; then
  echo "Makefile targets:"
  grep -E '^[a-zA-Z0-9_-]+:' Makefile 2>/dev/null | cut -d: -f1 | head -n 15 | sed 's/^/  /' || true
fi

echo ""
echo "=== [6] BOTTLENECK MARKERS (TODO/FIXME/PERF/HACK) ==="
if command -v rg >/dev/null 2>&1; then
  rg -n --no-heading -m 2 '\b(TODO|FIXME|HACK|PERF|OPTIMIZE|BOTTLENECK)\b' . 2>/dev/null | head -n 12 | sed 's/^/  /' || echo "  (none)"
else
  grep -RInE '\b(TODO|FIXME|HACK|PERF|OPTIMIZE|BOTTLENECK)\b' . --exclude-dir=.git --exclude-dir=node_modules 2>/dev/null | head -n 12 | sed 's/^/  /' || echo "  (none)"
fi
