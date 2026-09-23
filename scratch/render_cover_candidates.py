import subprocess, os

# Read the full cover TikZ code from scratch/test_cover.tex
with open("scratch/test_cover.tex", "r") as f:
    orig = f.read()

# Candidate configurations:
candidates = {
    "montserrat": {
        "desc": "Montserrat (Arquitectónico y geométrico moderno)",
        "preamble": r"\usepackage{montserrat}",
        "title_style": r"\fontfamily{Montserrat-LF}\fontseries{eb}\selectfont",
        "sub_style": r"\fontfamily{Montserrat-LF}\fontseries{m}\selectfont",
        "num_style": r"\fontfamily{Montserrat-LF}\fontseries{el}\selectfont",
        "title_ls": "90",
        "sub_ls": "180"
    },
    "cinzel": {
        "desc": "Cinzel (Monumento epigráfico clásico / Lapidario romano)",
        "preamble": r"\usepackage{cinzel}",
        "title_style": r"\cinzel\fontseries{b}\selectfont",
        "sub_style": r"\sffamily",
        "num_style": r"\cinzel",
        "title_ls": "100",
        "sub_ls": "180"
    },
    "adventor": {
        "desc": "TeX Gyre Adventor (Bauhaus / Avant-Garde geométrico)",
        "preamble": r"\usepackage{tgadventor}",
        "title_style": r"\fontfamily{qag}\fontseries{b}\selectfont",
        "sub_style": r"\fontfamily{qag}\selectfont",
        "num_style": r"\fontfamily{qag}\fontseries{b}\selectfont",
        "title_ls": "110",
        "sub_ls": "160"
    },
    "garamond": {
        "desc": "EB Garamond (Editorial clásico humanista de prestigio)",
        "preamble": r"\usepackage{ebgaramond}",
        "title_style": r"\fontfamily{EBGaramond-LF}\fontseries{b}\selectfont",
        "sub_style": r"\sffamily",
        "num_style": r"\fontfamily{EBGaramond-LF}\selectfont",
        "title_ls": "80",
        "sub_ls": "180"
    }
}

for name, cfg in candidates.items():
    # Construct complete document
    # In test_cover.tex:
    # replace the title and sub lines
    doc = orig
    # insert preamble before \begin{document}
    doc = doc.replace(r"\begin{document}", cfg["preamble"] + "\n" + r"\begin{document}")
    
    # replace the title block
    old_sub = r"{\fontsize{7.5}{9}\selectfont\sffamily\bfseries\color{black!50}\textls[220]{1º DE BACHILLERATO \textbullet\ CIENCIAS Y TECNOLOGÍA}}"
    new_sub = rf"{{\fontsize{{7.5}}{{9}}\selectfont{cfg['sub_style']}\color{{black!55}}\textls[{cfg['sub_ls']}]{{1º DE BACHILLERATO \textbullet\ CIENCIAS Y TECNOLOGÍA}}}}"
    doc = doc.replace(old_sub, new_sub)
    
    old_year = r"{\fontsize{7.5}{9}\selectfont\sffamily\color{black!40}\textls[120]{CURSO 2026--2027}}"
    new_year = rf"{{\fontsize{{7.5}}{{9}}\selectfont{cfg['sub_style']}\color{{black!45}}\textls[100]{{CURSO 2026--2027}}}}"
    doc = doc.replace(old_year, new_year)
    
    old_title = r"{\fontsize{37}{40}\selectfont\sffamily\bfseries\color{black!95}\textls[85]{MATEMÁTICAS}\hspace{0.75em}\textls[40]{I}}"
    new_title = rf"{{\fontsize{{37}}{{40}}\selectfont{cfg['title_style']}\color{{black!95}}\textls[{cfg['title_ls']}]{{MATEMÁTICAS}}\hspace{{0.6em}}{cfg['num_style']}\textls[30]{{I}}}}"
    doc = doc.replace(old_title, new_title)
    
    tex_path = f"scratch/cand_{name}.tex"
    with open(tex_path, "w") as f:
        f.write(doc)
    
    print(f"Compiling {name}...")
    subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", tex_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    png_prefix = f"/Users/david/.gemini/antigravity-ide/brain/d908dfca-a27d-440f-8f07-4dbb59c5ebf9/scratch/cover_cand_{name}"
    subprocess.run(["/opt/homebrew/bin/pdftoppm", "-png", "-r", "150", f"cand_{name}.pdf", png_prefix],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Rendered {name}")
