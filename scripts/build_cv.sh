#!/usr/bin/env bash
# Compile a LaTeX CV to PDF without touching the source file.
# Usage: build_cv.sh <cv.tex> <output_dir>
#
# The template uses pdfTeX-only commands (glyphtounicode, T1/lmodern). Tectonic runs XeTeX, so a
# temporary copy gets those lines removed and Latin Modern OTF fonts with ligatures off
# (otherwise "fi"/"fl" are extracted as single glyphs, which hurts ATS keyword matching).
# Output matches a pdfLaTeX build: same page, same fonts, same text.
# Set TECTONIC=/path/to/tectonic if it is not on PATH.
set -euo pipefail

SRC="${1:?usage: build_cv.sh <cv.tex> <output_dir>}"
OUT="${2:?usage: build_cv.sh <cv.tex> <output_dir>}"
TECTONIC="${TECTONIC:-$(command -v tectonic || true)}"
[ -n "$TECTONIC" ] && [ -x "$TECTONIC" ] || {
  echo "tectonic not found. Install it (see README) or set TECTONIC=/path/to/tectonic." >&2
  exit 1
}
for tool in pdfinfo pdftotext; do
  command -v "$tool" >/dev/null || { echo "$tool not found. Install Poppler (see README)." >&2; exit 1; }
done

NAME="$(basename "$SRC" .tex)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$OUT"

FONTS='\\usepackage{fontspec}\\defaultfontfeatures{Ligatures=NoCommon}\\setmainfont[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]{lmroman10}\\setsansfont[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-oblique,BoldItalicFont=*-boldoblique]{lmsans10}'

sed -E \
  -e '/\\input\{glyphtounicode\}/d' \
  -e '/\\pdfgentounicode/d' \
  -e '/\\usepackage\[T1\]\{fontenc\}/d' \
  -e '/\\usepackage\[utf8\]\{inputenc\}/d' \
  -e "s/\\\\usepackage\\{lmodern\\}/${FONTS}/" \
  "$SRC" > "$WORK/$NAME.tex"

( cd "$WORK" && "$TECTONIC" -X compile "$NAME.tex" >"$WORK/build.log" 2>&1 ) || {
  echo "BUILD FAILED. Last lines of the log:" >&2
  grep -E "^error|^!|rror" "$WORK/build.log" | head -10 >&2
  exit 1
}

cp "$WORK/$NAME.pdf" "$OUT/$NAME.pdf"
PAGES="$(pdfinfo "$OUT/$NAME.pdf" | awk '/^Pages:/{print $2}')"
LIGS="$(pdftotext "$OUT/$NAME.pdf" - | grep -c $'\xef\xac' || true)"
echo "built: $OUT/$NAME.pdf  pages=$PAGES  ligature-glyphs=$LIGS"
[ "$PAGES" = "1" ] || echo "WARNING: CV is $PAGES pages; it must be 1 unless the user chose otherwise." >&2
[ "$LIGS" = "0" ] || echo "WARNING: ligature glyphs found in extracted text." >&2
