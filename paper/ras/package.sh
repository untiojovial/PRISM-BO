#!/usr/bin/env bash
# Builds the submission package for Robotics and Autonomous Systems (Elsevier):
# the manuscript (PDF and single self-contained .tex), highlights, cover letter,
# declaration of interests and, for later, the author vitae. Numbered in the
# order the submission system asks for them.
# Usage: paper/ras/package.sh OUTDIR
set -euo pipefail
OUT=$(realpath -m "$1")
HERE=$(cd "$(dirname "$0")" && pwd)
NAME=PRISM-BO_RAS_submission
PKG=$OUT/$NAME
rm -rf "$PKG" "$OUT/$NAME.zip"; mkdir -p "$PKG"
cd "$HERE"
python3 make.py > /dev/null
latexmk -pdf -interaction=nonstopmode ras.tex > /dev/null
python3 bundle.py "$PKG/tmp" > /dev/null
mv "$PKG/tmp/manuscript.pdf" "$PKG/1-manuscript.pdf"
mv "$PKG/tmp/manuscript.tex" "$PKG/2-manuscript-source.tex"
rmdir "$PKG/tmp"
pandoc highlights.txt -f markdown -o "$PKG/3-highlights.docx"
cp highlights.txt "$PKG/3-highlights.txt"
pandoc submission/cover-letter.md -o "$PKG/4-cover-letter.pdf" --pdf-engine=pdflatex
pandoc submission/cover-letter.md -o "$PKG/4-cover-letter.docx"
pandoc submission/declaration-of-interest.md -o "$PKG/5-declaration-of-interest.docx"
mkdir -p "$PKG/later-only-if-accepted"
pandoc submission/vitae.md -o "$PKG/later-only-if-accepted/vitae.docx"
cp ../submission/abstract.txt "$PKG/6-abstract.txt"  # the abstract is the same as in the IEEE version
printf '%s\n' "Visual SLAM" "Benchmarking" "Parameter tuning" "Competitive analysis" \
  "Explorable uncertainty" "Preregistration" "Nondeterminism" > "$PKG/7-keywords.txt"
cp ai-declaration.txt "$PKG/8-ai-declaration.txt"
cp data-availability.txt "$PKG/9-data-availability.txt"
cat > "$PKG/LEEME.txt" <<'EOF'
Ficheros para el envío a Robotics and Autonomous Systems (Elsevier). Sigue docs/pasos-envio.md.

1-manuscript.pdf              El artículo. Súbelo como "Manuscript".
2-manuscript-source.tex       El mismo artículo en LaTeX, un solo fichero. Súbelo solo si te lo piden
                              ("LaTeX source files"); no necesita ningún otro fichero.
3-highlights.docx (y .txt)    Los "Highlights". Súbelo como "Highlights".
4-cover-letter.pdf (y .docx)  La carta al editor. Súbela como "Cover Letter".
5-declaration-of-interest.docx  Súbela como "Declaration of Interest Statement" si te la piden.
6-abstract.txt                El resumen, para copiar y pegar en el formulario.
7-keywords.txt                Las 7 palabras clave, una por línea, para copiar y pegar.
8-ai-declaration.txt          La declaración de uso de IA, para copiar y pegar si el formulario la pide.
9-data-availability.txt       Dónde están el código y los datos, para copiar y pegar si lo piden.
later-only-if-accepted/       La biografía ("vitae"). Solo si aceptan el artículo.
EOF
(cd "$OUT" && zip -q -r -X "$NAME.zip" "$NAME")
echo "$OUT/$NAME.zip"
