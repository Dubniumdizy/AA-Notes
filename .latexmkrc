# Default to LuaLaTeX for this project so fontspec-based documents compile correctly.
$pdf_mode = 4;
$lualatex = 'lualatex -interaction=nonstopmode -synctex=1 %O %S';
$pdflatex = 'lualatex -interaction=nonstopmode -synctex=1 %O %S';
