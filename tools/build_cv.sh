#!/usr/bin/env bash
# Builds the CV from cv/sandhu_cv.tex and copies the PDF to files/cv.pdf,
# the file the website links to. Run from the repository root:
#   bash tools/build_cv.sh
set -euo pipefail
cd "$(dirname "$0")/../cv"
pdflatex -interaction=nonstopmode -halt-on-error sandhu_cv.tex >/dev/null
pdflatex -interaction=nonstopmode -halt-on-error sandhu_cv.tex >/dev/null   # second pass settles layout
cp sandhu_cv.pdf ../files/cv.pdf
rm -f sandhu_cv.aux sandhu_cv.log sandhu_cv.out sandhu_cv.pdf
echo "files/cv.pdf updated"
