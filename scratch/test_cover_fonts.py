import subprocess, os

fonts = {
    "montserrat": r"""
\usepackage[defaultfam,scale=0.95]{montserrat}
\newcommand{\titlefont}{\fontfamily{Montserrat-LF}\fontseries{eb}\selectfont}
\newcommand{\subfont}{\fontfamily{Montserrat-LF}\fontseries{m}\selectfont}
""",
    "cinzel": r"""
\usepackage{cinzel}
\newcommand{\titlefont}{\cinzel\bfseries}
\newcommand{\subfont}{\fontfamily{qhv}\selectfont}
""",
    "didot": r"""
\usepackage{gfsdidot}
\newcommand{\titlefont}{\fontfamily{udidot}\bfseries\selectfont}
\newcommand{\subfont}{\fontfamily{qhv}\selectfont}
""",
    "adventor": r"""
\usepackage{tgadventor}
\newcommand{\titlefont}{\fontfamily{qag}\bfseries\selectfont}
\newcommand{\subfont}{\fontfamily{qag}\selectfont}
""",
    "garamond": r"""
\usepackage{ebgaramond}
\newcommand{\titlefont}{\fontfamily{EBGaramond-LF}\bfseries\selectfont}
\newcommand{\subfont}{\fontfamily{qhv}\selectfont}
""",
    "raleway": r"""
\usepackage{raleway}
\newcommand{\titlefont}{\fontfamily{Raleway-LF}\fontseries{eb}\selectfont}
\newcommand{\subfont}{\fontfamily{Raleway-LF}\selectfont}
"""
}

# We will test which of these compile without error
for name, preamble in fonts.items():
    tex_code = rf"""\documentclass[11pt,a4paper,openany]{{book}}
\input{{config/packages.tex}}
\input{{config/styles.tex}}
{preamble}
\begin{{document}}
\thispagestyle{{empty}}
\begin{{tikzpicture}}[remember picture, overlay]
  \node[anchor=north west, inner sep=0] at ([xshift=28mm, yshift=-27mm]current page.north west) {{
    \begin{{minipage}}{{154mm}}
      {{\fontsize{{7.5}}{{9}}\subfont\color{{black!50}}\textls[200]{{1º DE BACHILLERATO \textbullet\ CIENCIAS Y TECNOLOGÍA}}\hfill\textls[120]{{CURSO 2026--2027}}}}
      \vspace{{0.75em}}
      {{\fontsize{{36}}{{40}}\titlefont\color{{black!95}}\textls[90]{{MATEMÁTICAS}}\hspace{{0.75em}}\textls[40]{{I}}}}
      \vspace{{0.45em}}
      {{\color{{black!90}}\rule{{\linewidth}}{{1.2pt}}}}\\[0.22em]
      {{\color{{black!25}}\rule{{\linewidth}}{{0.4pt}}}}
    \end{{minipage}}
  }};
  \begin{{scope}}[shift={{([xshift=0mm, yshift=-9mm]current page.center)}}]
    \draw[black!30] (0,0) circle (3cm);
  \end{{scope}}
\end{{tikzpicture}}
\end{{document}}
"""
    with open(f"scratch/test_{name}.tex", "w") as f:
        f.write(tex_code)
    
    p = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", f"scratch/test_{name}.tex"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Font {name}: {'OK' if p.returncode == 0 else 'FAIL'}")
