#!/bin/bash
set -e

create_and_compile() {
  local name=$1
  local font_code=$2

  cat << EOK > "scratch/pkg_${name}.tex"
${font_code}
\usepackage[spanish,es-nodecimaldot]{babel}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm,amsfonts}
\usepackage{mathtools}
\usepackage{geometry}
\usepackage{xcolor}
\usepackage{yfonts}
\usepackage{tikz}
\usepackage{pgfplots}
\usepackage{tcolorbox}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{titletoc}
\usepackage{enumitem}
\usepackage{microtype}
\usepackage{fontawesome5}
\usepackage{multicol}
\usepackage{tabularx}
\usepackage{booktabs}
\usepackage{array}
\usepackage{cancel}
\usepackage{eurosym}
\usepackage[hidelinks,pdfencoding=auto]{hyperref}

\geometry{
  a4paper,
  top=22mm,
  bottom=22mm,
  left=20mm,
  right=20mm,
  headheight=26pt,
  headsep=12pt,
  footskip=20pt
}
\usetikzlibrary{babel,calc,shapes.geometric,angles,quotes,intersections,decorations.markings,arrows.meta}
\pgfplotsset{compat=1.18}
\tcbuselibrary{skins,breakable}
EOK

  cat << EOD > "scratch/doc_${name}.tex"
\documentclass[11pt,a4paper,openany]{book}
\input{scratch/pkg_${name}.tex}
\input{config/styles.tex}
\input{config/environments.tex}
\begin{document}
\setcounter{chapter}{1}
\input{bloques/bloque1_algebra/tema01_reales.tex}
\end{document}
EOD

  echo "Compiling $name..."
  /Library/TeX/texbin/pdflatex -interaction=nonstopmode "scratch/doc_${name}.tex" > /dev/null 2>&1 || true
  if [ -f "doc_${name}.pdf" ]; then
    echo "Rendering $name..."
    /opt/homebrew/bin/pdftoppm -png -r 150 -f 2 -l 2 "doc_${name}.pdf" "/Users/david/.gemini/antigravity-ide/brain/d908dfca-a27d-440f-8f07-4dbb59c5ebf9/scratch/font_test_${name}"
  else
    echo "ERROR: doc_${name}.pdf not created"
  fi
}

# 1. Charter
create_and_compile "charter" '\usepackage[scaled=0.98]{XCharter} \usepackage[charter,vvarbb,scaled=0.98]{newtxmath} \usepackage{tgheros}'

# 2. KpFonts
create_and_compile "kpfonts" '\usepackage[lighttext,nomath]{kpfonts} \usepackage{tgheros}'

# 3. Sans-Serif Moderno (Fira / Heros + sansmathfonts)
create_and_compile "sans_heros" '\usepackage{tgheros} \renewcommand{\familydefault}{\sfdefault} \usepackage{sansmathfonts}'

# 4. Roboto (Sans moderno escolar Google / Santillana)
create_and_compile "roboto" '\usepackage[sfdefault]{roboto} \usepackage{sansmathfonts}'

