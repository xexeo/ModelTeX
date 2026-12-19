# Revisão MT-028

- Solicitante, agente e modelo: Antigravity (subagente `flash` supervisionado pelo agente principal)
- Revisor solicitado: Claude ou Codex independente
- Repositório e versão para revisão: `https://github.com/xexeo/ModelTeX-idef` — branch `mt-028-idef`, commit `eab0a1c` (v0.2.0)
- Critérios:
  - Conformidade com `modeltex-base`, `modeltex-idef.dtx` / `.ins` / `.sty` v0.2.0 com filiação correta (PESC/COPPE/UFRJ), carregamento condicional de `modeltex-er` e compatibilidade retroativa com `ex-idef0.tex`, `ex-idef3.tex` e `ex-idef5.tex` na raiz.
  - Cobertura completa de IDEF0 (ICOM + `\IdefCall` + tunelamento com parênteses `( )` + roteamento ortogonal), IDEF3 (UOBs, junções síncronas/assíncronas AND/OR/XOR, ligações de precedência/relacionais e `\IdefReferent`) e IDEF5 (kinds, individuals, relation boxes, subkind, part-of e transições de estado).
  - Compilação limpa do manual (`docs/manual.pdf`, 12 páginas) e de 3 exemplos (`examples/ex-idef0.tex`, `examples/ex-idef3.tex`, `examples/ex-idef5.tex`) renderizados em PNG sem sobreposições.
  - Páginas bilíngues (`docs/index.html` e `docs/pt/index.html`) atualizadas para v0.2.0 com botão Manual (PDF), 3 figuras, barra ModelTeX e `footer.js`.
- Evidências do autor:
  - `latex -interaction=nonstopmode modeltex-idef.ins` → exit 0 (`modeltex-idef.sty`).
  - `lualatex -interaction=nonstopmode modeltex-idef.dtx` (2 passagens) → exit 0 (`modeltex-idef.pdf` / `docs/manual.pdf`, 12 páginas).
  - `lualatex` em `ex-idef0.tex`, `ex-idef3.tex`, `ex-idef5.tex` na raiz → todos exit 0 (compatibilidade retroativa).
  - `lualatex` + `pdftoppm -png -r 180 -singlefile` em `examples/ex-idef0`, `ex-idef3`, `ex-idef5` → exit 0; todas as 3 imagens inspecionadas visualmente sem sobreposições.
  - Branch `mt-028-idef` enviada para `origin` no SHA `eab0a1c`.
- Parecer do revisor: pendente
- Evidências do revisor: pendente
