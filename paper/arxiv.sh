#!/usr/bin/env bash
# Builds the arXiv source package of the manuscript: the .tex files, the generated
# numbers and tables, and main.bbl (arXiv does not run BibTeX). The package is
# compiled once in a clean folder before it is written, as arXiv will do.
# Usage: paper/arxiv.sh OUTDIR
set -euo pipefail
OUT=$(realpath -m "$1")
HERE=$(cd "$(dirname "$0")" && pwd)
NAME=PRISM-BO-arxiv
cd "$HERE"
latexmk -pdf -interaction=nonstopmode main.tex > /dev/null
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/$NAME/generated"
cp main.tex proofs.tex fig-*.tex main.bbl "$TMP/$NAME/"
cp generated/*.tex "$TMP/$NAME/generated/"
(cd "$TMP/$NAME" && pdflatex -interaction=nonstopmode main.tex > /dev/null && pdflatex -interaction=nonstopmode main.tex > /dev/null \
  && ! grep -E "^! |Citation .* undefined|Reference .* undefined" main.log \
  && echo "clean build: $(pdfinfo main.pdf | sed -n 's/^Pages: *//p') pages")
rm -f "$TMP/$NAME"/main.{aux,log,out,pdf}
mkdir -p "$OUT"
tar -C "$TMP" -czf "$OUT/$NAME.tar.gz" "$NAME"
echo "$OUT/$NAME.tar.gz"
