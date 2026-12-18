#!/usr/bin/env bash
# Smoke-open generated xlsx with LibreOffice (classic formulas only).
# LAMBDA/LET/dynamic-array truth still requires Microsoft 365.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
MODELS="$ROOT/models"
OUT="$ROOT/data/processed/qa_libreoffice"
mkdir -p "$OUT"

SOFFICE="$(command -v soffice || command -v libreoffice || true)"
if [[ -z "$SOFFICE" ]]; then
  echo "SKIP: LibreOffice not installed. Install soffice to run classic-formula smoke."
  echo "Primary QA target remains Microsoft 365 — see docs/sample_outputs.md"
  exit 0
fi

shopt -s nullglob
files=("$MODELS"/*.xlsx)
if [[ ${#files[@]} -eq 0 ]]; then
  echo "No models/*.xlsx — run node scripts/build/build_all.js first"
  exit 1
fi

for f in "${files[@]}"; do
  base="$(basename "$f" .xlsx)"
  echo "Converting $base ..."
  "$SOFFICE" --headless --convert-to csv --outdir "$OUT" "$f" >/dev/null 2>&1 || {
    echo "WARN: convert failed for $base (may still open in Excel 365)"
    continue
  }
done

echo "LibreOffice smoke finished. CSV extracts in $OUT"
echo "Note: conversion does not prove LAMBDA/Audit PASS strings — verify those in Excel 365."
