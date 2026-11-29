"""Gera a versão do artefato a partir do index.html.

O publicador de artefatos já coloca <!doctype>, <html>, <head> e <body>,
então este script tira esse esqueleto e grava o resto no caminho indicado.

Uso: python3 tools/gerar_artefato.py <arquivo-de-saida.html>
"""
import re
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
html = (raiz / 'index.html').read_text(encoding='utf-8')
html = re.sub(r'<!doctype html>\s*<html[^>]*>\s*<head>\s*<meta charset="utf-8">\s*<meta name="viewport"[^>]*>\s*', '', html)
html = html.replace('</head>\n<body>\n', '').replace('</body>\n</html>\n', '')
if '<html' in html or '<body' in html:
    sys.exit('Não consegui tirar o esqueleto HTML; confira o começo e o fim do index.html.')
Path(sys.argv[1]).write_text(html, encoding='utf-8')
print('Artefato gerado em', sys.argv[1])
