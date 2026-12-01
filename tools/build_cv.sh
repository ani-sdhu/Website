#!/usr/bin/env bash
# Builds the CV from cv/sandhu_cv.tex and copies the PDF to files/cv.pdf,
# the file the website links to. Run from the repository root:
#   bash tools/build_cv.sh
set -euo pipefail
cd "$(dirname "$0")/../cv"
# Reproducible builds: stamp the PDF with the source file's date instead of "now",
# so rebuilding an unchanged CV gives an identical file and an unchanged link.
export SOURCE_DATE_EPOCH="$(stat -c %Y sandhu_cv.tex 2>/dev/null || stat -f %m sandhu_cv.tex)"
export FORCE_SOURCE_DATE=1
pdflatex -interaction=nonstopmode -halt-on-error sandhu_cv.tex >/dev/null
pdflatex -interaction=nonstopmode -halt-on-error sandhu_cv.tex >/dev/null   # second pass settles layout
cp sandhu_cv.pdf ../files/cv.pdf
rm -f sandhu_cv.aux sandhu_cv.log sandhu_cv.out sandhu_cv.pdf
python3 ../tools/build_pages.py >/dev/null   # refresh the CV links on every page
echo "files/cv.pdf updated; pages rebuilt with the new CV link"
