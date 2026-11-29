# Ficha Pathfinder 2e

Ficha editável de Pathfinder 2e (regras originais, pré-Remaster), em português. Tudo fica em `index.html`.

## Padrões de layout

- **Espaçamento: 5px em tudo.** Todo padding, gap e margem usa `var(--pad)` (definido como `5px` no `:root`). Não escreva valores de espaçamento soltos; use sempre `var(--pad)`.
- **Exceção: entre os grupos (blocos/seções) o espaço é 10px**, via `var(--group-gap)` (= 2 × `--pad`).
- Cores só pelos tokens do `:root`, com as versões do tema escuro nos dois blocos de tema escuro.

## Onde a ficha roda

O grupo usa a ficha como página web: o `index.html` aberto no navegador (por exemplo pelo GitHub Pages). O link de artefato do Claude não é usado.
- **Salvamento:** a ficha salva sozinha no `localStorage` do navegador.
- **Exportar:** baixa um arquivo `.json` com o nome `ficha-<nome>-<data>.json`.
- **Importar:** abre o seletor de arquivos e preenche a ficha inteira com o arquivo escolhido.
- **Confirmações:** "Nova ficha" e os botões de apagar pedem um segundo clique, em vez de usar `confirm()`.
