#!/bin/bash
set -e

compile_opt() {
  local name=$1
  echo "=== Compiling $name ==="
  /Library/TeX/texbin/pdflatex -interaction=nonstopmode "scratch/doc_$name.tex" > "scratch/log_$name.txt" 2>&1 || true
  if [ -f "doc_$name.pdf" ]; then
    echo "Success: doc_$name.pdf generated"
    /opt/homebrew/bin/pdftoppm -png -r 150 -f 2 -l 2 "doc_$name.pdf" "/Users/david/.gemini/antigravity-ide/brain/d908dfca-a27d-440f-8f07-4dbb59c5ebf9/scratch/font_test_$name"
  else
    echo "Failed to generate PDF for $name"
    tail -n 20 "scratch/log_$name.txt"
  fi
}

compile_opt "palatino"
compile_opt "charter"
compile_opt "kpfonts"
compile_opt "sans_heros"
