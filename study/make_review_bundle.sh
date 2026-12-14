#!/bin/sh
# Build a self-contained copy of the Trust Machine paper and its evidence for
# independent review. Usage: sh make_review_bundle.sh [OUT_DIR]
# The bundle holds Part I, Part II, the review brief, the sealed plans, the
# study scripts, the sealed copies, the benchmark data and the result files
# listed in REPORT-INPUTS.sha256. Nothing else is copied: no .env, no keys.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(dirname "$HERE")
OUT=${1:-${TMPDIR:-/tmp}/trust-machine-review}
rm -rf "$OUT"
mkdir -p "$OUT/study/sealed"
cd "$ROOT"
cp PAPER-TRUST-MACHINE-2026-12-12.md REPORT-TRUST-MACHINE-PART-II.md REVIEW-BRIEF.md \
   STUDY-2-TRUST-MACHINE-2026-12-11.md STUDY-4-PLAN-2026-12-12.md "$OUT/"
cd "$HERE"
cp runner.py relay.py code_study.py study4_analysis.py tasks.py rater_lines.py \
   test_code_study.py test_study.py verify_report.py make_review_bundle.sh \
   tasks.json REPORT-INPUTS.sha256 STUDY-2.sha256 STUDY-4.sha256 "$OUT/study/"
cp sealed/* "$OUT/study/sealed/"
# every input named in the manifest (data and results), keeping its path
awk '{print $2}' REPORT-INPUTS.sha256 | while read -r f; do
  mkdir -p "$OUT/study/$(dirname "$f")"
  cp "$f" "$OUT/study/$f"
done
tar -czf "$OUT.tar.gz" -C "$(dirname "$OUT")" "$(basename "$OUT")"
echo "bundle: $OUT ($(du -sh "$OUT" | cut -f1)); archive: $OUT.tar.gz"
echo "check:  cd $OUT/study && python3 verify_report.py"
