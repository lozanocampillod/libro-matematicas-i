# Formularios: LuaLaTeX con las figuras de florilegium del libro
$pdf_mode = 4;
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
ensure_path('TEXINPUTS', '../config/florilegium//');
ensure_path('LUAINPUTS', '../config/florilegium//');
