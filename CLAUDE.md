# Ficha Pathfinder 2e

Ficha editável de Pathfinder 2e (regras originais, pré-Remaster), em português. Tudo fica em `index.html`.

## Padrões de layout

- **Espaçamento: 5px em tudo.** Todo padding, gap e margem usa `var(--pad)` (definido como `5px` no `:root`). Não escreva valores de espaçamento soltos; use sempre `var(--pad)`.
- **Exceção: entre os grupos (blocos/seções) o espaço é 10px**, via `var(--group-gap)` (= 2 × `--pad`).
- Cores só pelos tokens do `:root`, com as versões do tema escuro nos dois blocos de tema escuro.

## Onde a ficha roda

A ficha roda em dois lugares, e **toda mudança vai para os dois**:

**Ordem: artefato primeiro, GitHub depois.** Publique a mudança no artefato e espere o usuário validar. Só depois rode `tools/versao.py`, faça o commit e o push do `index.html`.

1. **Página web do grupo:** o `index.html` no GitHub Pages (https://osmarjunior0710.github.io/Pathfinder-Sheet/), atualizado por commit e push na branch.
   **Antes de cada commit que muda a ficha, rode `python3 tools/versao.py`.** Ele troca o `APP_VERSION` no `index.html`. A página aberta compara esse valor com o do servidor e mostra o aviso "Tem uma versão nova da ficha" só com o botão Atualizar (não dá para fechar). Sem o carimbo, o aviso não aparece para quem está com a ficha aberta.
2. **Artefato para testes rápidos:** https://claude.ai/artifact/CXRW8V6cS5UYivVmF9q8Xx. Gere o arquivo com `python3 tools/gerar_artefato.py <saida.html>`, que tira `<!doctype>`, `<html>`, `<head>` e `<body>` porque o publicador adiciona esse esqueleto. Depois publique esse arquivo no mesmo link.

Como a ficha funciona:
- **Salvamento:** a ficha salva sozinha no `localStorage` do navegador.
- **Várias fichas:** cada ficha fica em `pf2-ficha-v1-f-<id>` e a última aberta em `pf2-ficha-v1-atual` (volta sozinha). A engrenagem → "Fichas" lista, abre, cria e apaga (o Apagar pede um segundo clique; apagar a última abre uma ficha em branco). A ficha única antiga (`pf2-ficha-v1`) vira a primeira. Importar abre o arquivo como ficha nova. Tema, aba, favoritos e recolhidos continuam por aparelho.
- **Exportar:** na página, baixa um arquivo `ficha-<nome>-<data>.json`. Dentro do artefato (um iframe que bloqueia downloads), mostra o texto da ficha com o botão Copiar.
- **Importar:** abre o seletor de arquivos e preenche a ficha inteira com o arquivo escolhido.
- **Favoritos:** cada grupo (`<section>` com `data-tab`) ganha sozinho um alfinete no título e um id `data-sec` (aba + título). A aba Favoritos mostra os grupos fixados, na ordem escolhida, usando os mesmos elementos (não é cópia). A lista fica no `localStorage` (`pf2-ficha-v1-favoritos`), fora da ficha exportada. Grupo novo precisa de um `<h2>` como primeiro título. Ao renomear um grupo, acrescente o id antigo em `RENAMED_SECS` para não perder favoritos e recolhidos.
- **Favoritos por card (Ataques e Magias):** esses dois grupos não têm alfinete no título; cada card tem o seu (ícone ao lado do nome). A aba Favoritos mostra só os cards fixados (`pf2-ficha-v1-favoritos-ataques` e `pf2-ficha-v1-favoritos-magias`, fora da ficha exportada), e o grupo entra sozinho nos favoritos enquanto tiver algum card fixado. Na aba Favoritos as magias fixadas aparecem com os mesmos grupos e a mesma ordem da aba Magias.
- **Magias:** a lista é agrupada em Preparadas e Inativas (grupos que abrem e fecham, estado em `pf2-ficha-v1-magias-recolhidas`), com subgrupos por tipo (Truques, Magias, Foco, Inata) e ordem alfabética (ao sair do campo de nome a magia vai para o lugar certo, esperando o toque terminar).
- **Recolher grupos:** a setinha no título recolhe o grupo e deixa só o `<h2>` e o que tiver `class="keep"` (por exemplo, a barra −5/−1/Digitar/+1/+5 dos Pontos de Vida). A lista fica no `localStorage` (`pf2-ficha-v1-recolhidos`).
- **Pontos de Vida:** PV atual vazio conta como cheio. Cura acima do máximo vira PV temporário (regra da casa). Dano sai primeiro do temporário. Com temporário, o título mostra (atual + temp)/(máx + temp) em azul (`--temp`).
- **Confirmações:** `confirm()`, `alert()` e `window.print()` não funcionam no artefato. Os botões Remover/Apagar (classe `remove`) pedem para segurar 3 segundos (`HOLD_MS`), com o preenchimento escuro crescendo no botão. Um toque rápido só mostra a dica "Segure o botão por 3 segundos para apagar". Botão novo de apagar usa `class="remove"` e entra no `startHold`.
