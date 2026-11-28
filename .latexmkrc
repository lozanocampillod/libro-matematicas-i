# El margen con símbolos matemáticos (florilegium) se dibuja con Lua: hay que compilar con LuaLaTeX.
$pdf_mode = 4;
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
ensure_path('TEXINPUTS', './config/florilegium//');
ensure_path('LUAINPUTS', './config/florilegium//');
# Se generan siempre las dos versiones: main.pdf (con margen) y main-sin-simbolos.pdf (sin él).
@default_files = ('main.tex', 'main-sin-simbolos.tex');
