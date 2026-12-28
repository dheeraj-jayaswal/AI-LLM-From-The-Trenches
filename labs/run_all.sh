#!/usr/bin/env bash
# Run every lab's vulnerable_* and fixed_* entry point and report PASS/FAIL.
#
# - Pure Python 3 stdlib only; no API key, no network, no dependencies.
# - Each script is run from INSIDE its own lab directory so local helper imports
#   (harness.py, governance.py, mock_imds.py, etc.) resolve.
# - Optional real-model files (real_model_optional.py) are intentionally NOT run here
#   (they need a local Ollama) so this harness and CI stay green offline.
#
# Usage:  bash labs/run_all.sh
# Exit code: 0 if all pass, 1 if any script errors (used as the CI gate).
set -u
cd "$(dirname "$0")"            # -> labs/

total=0; fail=0
for dir in */; do
  dir="${dir%/}"
  [ -d "$dir" ] || continue
  shopt -s nullglob
  for f in "$dir"/vulnerable_*.py "$dir"/fixed_*.py; do
    base="$(basename "$f")"
    total=$((total+1))
    if (cd "$dir" && python3 "$base" >/dev/null 2>&1); then
      echo "PASS  $f"
    else
      echo "FAIL  $f"
      fail=$((fail+1))
    fi
  done
  shopt -u nullglob
done

echo "---------------------------------------------"
echo "ran $total lab scripts across $(ls -d */ | wc -l | tr -d ' ') labs; failures: $fail"
[ "$fail" -eq 0 ] && { echo "ALL LABS OK"; exit 0; } || { echo "SOME LABS FAILED"; exit 1; }
