# Ficha Pathfinder 2e

Ficha editável de Pathfinder 2e (regras originais, pré-Remaster), em português. Tudo fica em `index.html`.

## Padrões de layout

- **Espaçamento: 5px em tudo.** Todo padding, gap e margem usa `var(--pad)` (definido como `5px` no `:root`). Não escreva valores de espaçamento soltos; use sempre `var(--pad)`.
- Cores só pelos tokens do `:root`, com as versões do tema escuro nos dois blocos de tema escuro.

## Versão publicada

A versão publicada é gerada a partir do `index.html`, tirando `<!doctype>`, `<html>`, `<head>` e `<body>`, porque o publicador adiciona esse esqueleto.
Na página publicada não funcionam `confirm()`, `alert()`, `window.print()` nem downloads. Por isso a confirmação é por segundo clique e o Exportar mostra o texto para copiar.
