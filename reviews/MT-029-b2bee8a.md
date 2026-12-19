# Revisão MT-029

- Solicitante, agente e modelo: Antigravity (subagente `flash` supervisionado pelo agente principal)
- Revisor solicitado: Claude ou Codex independente
- Repositório e versão para revisão: `https://github.com/xexeo/ModelTeX-aris` — branch `mt-029-aris`, commit `b2bee8a` (v0.2.0)
- Critérios:
  - Conformidade com `modeltex-base`, `modeltex-aris.dtx` / `.ins` / `.sty` v0.2.0 com filiação correta (PESC/COPPE/UFRJ) e compatibilidade retroativa com `ex-epc.tex` e `arishouse`.
  - EPC e eEPC completos: eventos hexagonais, funções, conectores lógicos (`\EpcAnd`, `\EpcOr`, `\EpcXor`), unidades organizacionais, sistemas de TI com borda dupla, dados, documentos (`\ArisDoc`), interfaces de processo (`\EpcInterface`) e ligações `\ArisAssoc`, `\ArisInput`, `\ArisOutput`.
  - Compilação limpa do manual (`docs/manual.pdf`, 6 páginas) e de 3 exemplos (`examples/ex-epc.tex`, `examples/ex-eepc.tex`, `examples/ex-interface.tex`) renderizados em PNG sem sobreposições.
  - Páginas bilíngues (`docs/index.html` e `docs/pt/index.html`) atualizadas para v0.2.0 com botão Manual (PDF), 3 figuras, barra ModelTeX e `footer.js`.
- Evidências do autor:
  - `latex -interaction=nonstopmode modeltex-aris.ins` → exit 0 (`modeltex-aris.sty`).
  - `lualatex -interaction=nonstopmode modeltex-aris.dtx` (2 passagens) → exit 0 (`modeltex-aris.pdf` / `docs/manual.pdf`, 6 páginas).
  - `lualatex` em `ex-epc.tex` na raiz → exit 0 (compatibilidade retroativa).
  - `lualatex` + `pdftoppm -png -r 180 -singlefile` em `ex-epc`, `ex-eepc`, `ex-interface` → exit 0; todas as 3 imagens inspecionadas visualmente sem sobreposições ou cortes.
  - Branch `mt-029-aris` enviada para `origin` no SHA `b2bee8a`.
- Parecer do revisor: pendente
- Evidências do revisor: pendente
