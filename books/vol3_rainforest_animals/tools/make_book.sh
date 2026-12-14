#!/usr/bin/env bash
# Build the finished Vol. 3 PDFs: A4 and US Letter, images shared and packed for Etsy.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/build_book.py
node tools/render.js build/book.html build/book_raw.pdf ${1:-}
python3 tools/optimize_pdf.py build/book_raw.pdf output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf
python3 tools/to_letter.py output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf output/Rainforest_Animals_of_Malaysia_Vol3_US_Letter.pdf
ls -la output/Rainforest_Animals_of_Malaysia_Vol3_*.pdf
python3 tools/sources_pdf.py
node tools/render.js build/sources.html output/Rainforest_Animals_of_Malaysia_Vol3_Sources_and_Links.pdf
ls -la output/Rainforest_Animals_of_Malaysia_Vol3_Sources_and_Links.pdf
