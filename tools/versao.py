"""Carimba uma versão nova no index.html (APP_VERSION).

Rode antes de cada commit que muda a ficha. A página web compara esse valor
com o do servidor e mostra o aviso "Tem uma versão nova da ficha".

Uso: python3 tools/versao.py
"""
import re
from datetime import datetime, timezone
from pathlib import Path

arq = Path(__file__).resolve().parent.parent / 'index.html'
html = arq.read_text(encoding='utf-8')
nova = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
html, n = re.subn(r"const APP_VERSION = '[^']*';", f"const APP_VERSION = '{nova}';", html)
if n != 1:
    raise SystemExit('Não achei a linha const APP_VERSION no index.html.')
arq.write_text(html, encoding='utf-8')
print('Versão', nova)
