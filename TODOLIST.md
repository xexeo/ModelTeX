# TODOLIST — expansão da família ModelTeX

Backlog de novas linguagens e extensões, revisado em 2026-12-27. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## Critérios de prioridade

Ordem lexicográfica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrão de referência ao qual o autor tem acesso; (4) padrão existente sem acesso; (5) artigo ou livro de referência; (6) ferramenta ou página de referência. A precedência de um critério superior não pode ser anulada por critérios inferiores.

A/M/B = potencial alto/médio/baixo de uso, estimado a partir de engenharia de software, computação, IA e game design; não constitui confirmação de uso efetivo. P = referência pública candidata (não comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; — = nenhuma norma formal identificada nesta triagem. Não classificar acesso desconhecido como ausência de acesso. A ordem abaixo é provisória: confirmar livros, disciplinas e acesso às normas, depois reordenar lexicograficamente. Escolhas expressas do autor para a fila de implementação (a fila) prevalecem sobre essa ordem. Dentro de empates provisórios, considerar escolhas expressas do autor e adequação ao escopo. Referências bibliográficas e versões normativas são pontos de partida, não auditoria de conformidade.

## Em desenvolvimento

- **`modeltex-3ddice` (roadmap `v0.1.1` → `v0.2.0`, ver `packages/3ddice/ROADMAP.md`):**
  - [x] **Rodada 1 (`v0.1.1`):** Sólidos de Catalan e $D_x$ altos usados em jogos (`d32` icosaedro truncado, `d36`, `d48` octaedro disdyakis, `d50` Zocchi, `d60` hexecontaedro deltoidal, `d120` triacontaedro disdyakis).
  - [ ] **Rodada 2 (`v0.1.2`):** Chave `result=<k>`, comando `\DiceRoll` para conjuntos/lançamentos e variantes de mesa (`d100t` dezenas `00–90`, `backgammon`, `poker`, `rapa`, `teetotum6`, `teetotum8`).
  - [ ] **Rodada 3 (`v0.1.3`):** GNFA históricos poliédricos/convexos em 3D (`ur`, `ur1`, `pachisi`, `daldos`, `senet`, `yut`, `yutb`, `hakata1`–`hakata4`).
  - [ ] **Rodada 4 (`v0.2.0`):** Motor $k$-partes ordenado por profundidade + GNFA orgânicos e em cadeia (`cowrie`, `patolli`, `peachpit`, `obi`, `astragalus`, `opele` + `\OpeleThreeD{8-bit}`).
- ~~`table-basic` (concluída)~~ — Camada base declarativa (`modeltex-table-basic` v0.2.0), migração de `modeltex-tables` v0.4.0, `bmm` v0.3.1, `dmn` v0.3.1, `sysml` v0.3.1 e `dimensional` v0.2.2, e os três novos pacotes `modeltex-gantt` v0.1.0, `modeltex-dsm` v0.1.0 e `modeltex-storymap` v0.1.0.

### Fila expressa do autor (2026-12-25)

- **Derivados de OMG DD (concluída):** ~~`modeltex-bowtie` (v0.1.0)~~ → ~~`modeltex-eventstorming` (v0.2.0)~~ → ~~`modeltex-wardley` (v0.1.0)~~ → ~~`modeltex-serviceblueprint` (v0.1.0)~~ → ~~`modeltex-cloud` (v0.1.0)~~.
- **Família de grades (concluída):** ~~`table-basic` (v0.2.0) + `modeltex-tables` (v0.4.0)~~ → ~~`modeltex-gantt` (v0.1.0)~~ → ~~`modeltex-dsm` (v0.1.0)~~ → ~~`modeltex-storymap` (v0.1.0)~~.

### Fila expressa do autor (2026-12-28 — um por vez)

1. ~~`modeltex-pyramid` (v0.1.0 concluído)~~ — Pirâmides conceituais em camadas (DIKW, Maslow, Valor, Engenharia de Software, testes) e funis invertidos.
2. ~~`modeltex-oohistory` (v0.1.0 concluído)~~ — Notações históricas de OO (OMT, Booch, OOSE/Objectory, Coad–Yourdon, Shlaer–Mellor, cartões CRC).
3. ~~**`modeltex-base` (v0.9.0 concluído — `ac5ae2d`):**~~ suporte nativo a imagens/artes importadas (`DG::Image`: `modeltex image=`, `fit=contain|cover|fill`, recorte e dimensionamento automático ao tamanho do nó) em qualquer nó de qualquer pacote ModelTeX.
4. ~~**`modeltex-playingcards` (v0.1.0 `2d5bda5` + v0.2.0 `6dcd095` + v0.3.0 `9d9395b` + v0.4.0 concluído):**~~ motor nativo de cartas de jogos, baralhos tradicionais (francês 2/4 cores, espanhol com *pintas* e índices espelhados, Tarot completo 22 Maiores em vetor + 56 Menores + Tarot francês, Hanafuda 12 meses), **sistemas universais de cartas** (*The Decktet*, *The Everdeck*, *The Badger Deck*, *9-Suit Extended Deck*), modelos com subáreas (TCG Magic/Pokémon, Super Trunfo, Monopoly Sorte/Título e Símbolos/Personagens), `image=`, leques, baralhos, tableaus, `manual.pdf` e `quickref.pdf`.
5. ~~**`modeltex-boardgame` (v0.3.0 `efc673a` + v0.4.0 `ff6869a` concluído):**~~ muros e portas (`- - -`), Carcassonne 1→5 peças + ligações internas porta-a-porta, tesselações triangulares e pentagonal do Cairo, laços/anéis concêntricos/trilhas configuráveis (Monopoly clássico/Jr, Talisman, Ratrace, Jogo da Vida), salas estilo Clue com portas e passagens secretas, sub-tabuleiros Euro, canvas medido, redes Pandemic/Ticket to Ride, regiões curvas sem frestas (*Small World*), `manual.pdf` (capa `modeltex-doc` + referência completa) e `quickref.pdf`.
6. ~~**`modeltex-tiles` (v0.1.0 `163813d` → v0.2.0 concluído) e `modeltex-dice` (v0.1.0 `237596c` → v0.2.0 concluído):**~~ dominós clássicos, triominós, Mahjong, blocos Scrabble/Rummikub, Hive empilhável, tiles **Piecepack** e tiles-nós de caminho; dados planos RPG/Zocchi (D3–D30, D100), 16 randomizadores históricos/culturais, roletas, moedas, tokens, fichas de pôquer tradicionais (\$1–\$5000), componentes **Piecepack** (moedas, dados, peões), pirâmides aninháveis **Icehouse Pieces / Looney Pyramids** e peças padrão de tabuleiro.
7. ~~**`modeltex-agents` (v0.1.0 concluído — `b2bd302`):**~~ Arquiteturas LLM/Agentic e RAG (Augmented LLM, Tool/MCP, Vector/Memory Store, Router, Guardrail, Human-in-the-Loop, Evaluator loop, Orchestrator–Worker, Multi-Agent handoff; taxonomia Anthropic + grafos de estado LangGraph).
8. ~~**`modeltex-requirements` (v0.1.0 concluído):**~~ Modelos RML (Objective Chain, Feature Tree, Ecosystem Map, Roles/Permissions, Event-Response), Impact Mapping e especificações/rastreabilidade Volere (sem misturar com CanvasKit).
9. ~~`modeltex-charts` (v0.1.0 concluído — Layer 2):~~ Motor compartilhado de gráficos quantitativos e qualitativos com estilos prontos baseados em Stephen Few (*Show Me the Numbers*, 2ª ed. — paletas Light/Medium/Dark&Bright, eixo zero obrigatório em barras, rótulos diretos, faixas de referência, bullet charts, small multiples) e Edward Tufte (range-frame, sparklines, tabelas limpas), além de modo `[monochrome]` estrito. Inclui o ambiente declarativo **`qualchart`** (QSIM de Kuipers + modos de referência de Dinâmica de Sistemas): eixos qualitativos com polos e *landmarks* (`\QAxisX`, `\QAxisY`), curvas por arquétipo (`\QCurve`: `linear`, `exp-growth`, `exp-decay`, `goal-seeking`, `s-curve`, `bathtub`, `bell`, `hockey-stick`, `overshoot-collapse`, `oscillation`, `damped`, `step`, `j-curve`, `spikes`, `waypoints` com `label pos=`), zonas/regimes e lacunas (`\QZone`, `\QGap`), limiares/assíntotas (`\QThreshold`) e marcadores semânticos (`\QCrossing`, `\QShift`).
10. ~~`modeltex-spc` (v0.1.0 concluído — Layer 3):~~ Gráficos de Pareto em escala dupla (`\ParetoChart`: contagem e custo, ordenação estável decrescente ou `sort=none`, linha de corte em 80%) e controle estatístico de processos (Shewhart `\ControlChart` para $\bar{X}, R, s, p, np, c, u$, cartas Run, pares empilhados `\XbarRChart` com zonas $\pm 1\sigma/2\sigma/3\sigma$ e detecção automática de regras de Western Electric R1/R2, além de `\CapabilityHistogram` com LSL/USL/Target, ajuste gaussiano e $C_p/C_{pk}$) sobre `modeltex-charts` (sem duplicar `ishikawa` ou `flowchart`).
11. ~~`modeltex-projectcharts` (v0.1.0 concluído — Layer 3):~~ EVM (`\EVMChart`: PV/EV/AC, data de corte `cut=`, `BAC`, `EAC`, variância `SV` e indicadores `CPI/SPI`), Sprint Burndown (`\BurndownChart`), Release Burnup (`\BurnupChart` com escopo variável em degraus), Velocity (`\VelocityChart`) e Cumulative Flow (`\CFDChart`) sobre `modeltex-charts`.
12. `modeltex-cgt` *(upgrade v0.2.0)* — Inclusão dos diagramas de *Teoria dos Jogos Combinatórios em Grafos* (IMPA, 2025): boliche linear/circular $B_n$ e $B_n^*$ em estilo grafo com vértices circulares, DAGs de Grundy/mex com retrocesso P/N, jogos em grafos (Ramsey/Maker–Breaker, simetria/transversais em Hex, envoltórias de convexidade, Cops & Robbers, Soldados de Conway), árvore de aniversários surreais, nuvens infinitesimais e termógrafos integrados a `modeltex-charts`.
13. **Upgrade de gráficos nos módulos existentes (sobre `modeltex-charts`) e consolidação `ir` → `datastructures`:** `sd` (gráficos BOT e funções lookup), `circuits` (Bode, curvas I–V, resposta transiente), `block` (step/Bode/Nyquist/curvas não lineares), `bondgraph`, `queueing` (curva $\rho \to 1$), `machinations` (nó Chart), `bayes`/`causal` (barras de crença), `neural` (funções de ativação, loss, ROC/PR), `decision`/`eventtree`/`faulttree`/`rbd`/`raaml` (tornado, curva da banheira, $R(t)$), `vsm`/`pertcpm`/`storymap`, `research` (forest/funnel/Kaplan–Meier), `markov` ($P_i(t)$), `smm` (sparklines/bullet) e integração dos comandos gerais de `ir` (entradas de dicionário, *postings lists*, *skip pointers*, matrizes termo-documento) em `modeltex-datastructures` (+ curvas Precision–Recall / Zipf em `modeltex-charts`).
14. **Melhorias na fila (pacotes de referência):** `orm2`, `milsymb`/APP-6, `pid`/ISA-5.1 e `ladder`/IEC 61131-3.
15. **Página principal do ModelTeX (`tools/build_site.py`, `index.html`, `pt/index.html` e `docs/modeltex-guide.tex`):** dividir o catálogo principal em **3 divisões (Tier 1 Core, Tier 2 Motores Compartilhados e Tier 3 Pacotes de Domínio)**, explicar claramente a arquitetura em 3 camadas, exibir a figura da capa do Guia atualizada com todos os pacotes novos e planejados e **agrupar os pacotes de Jogos (`games`) como um grupo/categoria dedicada** (`boardgame`, `playingcards`, `tiles`, `dice`, `cgt`, `gametree`, `gameflow`, `machinations`, `mission`, `skillatoms`, `story`).
16. **Auditoria de `quickref.pdf` em toda a família:** verificar todos os pacotes de `packages/`, gerar `docs/quickref.pdf` no padrão visual da família para todos os que ainda não possuem (incluindo `boardgame` e os 4 novos pacotes de jogos), verificar, fazer commit e push.

### Sistemas universais de jogos levantados (2026-12-28 — BGG Game Systems — concluído)

- ~~**Baralhos universais (`modeltex-playingcards` v0.4.0 concluído):**~~ *The Decktet* (6 naipes: Moons, Suns, Waves, Leaves, Wyrms, Knots; cartas binaipe/trinaipe e Excuse), *The Everdeck* (120 cartas, 8 naipes em 4 pares de cores, índices 0–9 + faces X/J/Q/K/A), *The Badger Deck* (10 naipes modulares e figuras estendidas) e *9-Suit Extended Deck* (Tau Games: 3 cores × 3 naipes + B/C/P/G).
- ~~**Peças universais de tabuleiro (`modeltex-tiles` v0.2.0 & `modeltex-dice` v0.2.0 concluídos):**~~ *Piecepack* (4 naipes Suns/Moons/Crowns/Arms × 6 valores Null..5: tiles frente e verso 2×2, moedas com espiral/seta, dados e peões) e *Icehouse Pieces* / Looney Pyramids (pirâmides ocas aninháveis de 1/2/3 pips em pilhas `view=side` e `view=top` para *Treehouse*/*Homeworlds*). Referência geral: BGG blogpost `8773/blogpost/114032/game-systems`.

## Proposta de expansão — 2026-12-27

O autor solicitou incluir as propostas abaixo no backlog. A ordem é inicial, sujeita aos critérios de prioridade acima e à verificação de sobreposição com o catálogo atual, CTAN e normas. A entrada na lista não autoriza construir todos os repositórios simultaneamente. Não se propõem bibliotecas de padrões GoF/GRASP nem layout automático.

### Extensão ortogonal publicada

- `modeltex-multiview` — definir modelos uma vez, selecionar etapas/níveis/vistas, aplicar deltas, compor painéis manualmente, ligar ocorrências por âncoras qualificadas e comparar instantâneos por IDs. Dependência obrigatória exclusiva de `modeltex-base`; sem alterações ou dependências recíprocas nos demais pacotes. Repositório: https://github.com/xexeo/ModelTeX-multiview. Comandos com prefixo MV. **Publicado v0.1.0** em 27/12/2026, com seleção, deltas, composição, correspondência e comparação de nós e arestas binárias, testes pdfLaTeX/LuaLaTeX e manual. Próximas extensões: grupos, portas e comparações semânticas, somente se justificadas.

### Novos modelos candidatos

| Pacote | Perfis e entrega inicial | Delimitação e pré-condição |
|---|---|---|
| `modeltex-graph` | Grafos dirigidos/não dirigidos, multigrafos, hiperarestas, construtores de caminho/ciclo/grade cartesiana, matrizes de adjacência e incidência, componentes, subgrafos e caminhos. | Comparar tkz-graph, tkz-berge, basic, hasse, cgt e boardgame; exigir ganho semântico, não apenas formas. |
| `modeltex-eip` | Notação de integração de mensagens: canais, endpoints, pub/sub, roteamento, splitter, aggregator, translator e gateway. | Notação para representar integrações, **não** biblioteca de padrões ou gerador de arquiteturas; comparar BPMN, C4 e cloud e verificar licença dos símbolos. |
| `modeltex-research` | PRISMA 2020 e CONSORT 2025; contagens, fontes, exclusões, braços e perdas, com validação de unidades e totais. | Comparar prisma-flow-diagram; atribuir templates conforme licença; SPIRIT e outros relatos somente após especificação. |
| `modeltex-causal` | DAGs causais e DAGitty, path analysis, SEM/PLS-SEM (perfis distintos): variáveis, latentes, indicadores, coeficientes, covariâncias. | Distinguir causalidade de probabilidade e SD, não estimar ou inferir causalidade automaticamente. |
| `modeltex-problemframes` | Problem Frames de Jackson: contexto, máquina, domínios, interfaces, fenômenos e requisitos, cinco famílias. | Não duplicar JSP/JSD; comparar exemplos do livro de Jackson (2001). |
| `modeltex-compiler` | AST/parse tree, CFG, call graph, dependência de dados/programa, dominadores, SSA, DAG de expressões. | Reusar grammar, trees e automata quando aplicável; não implementar compilador. |
| `modeltex-ir` | Índice invertido e posicional, postings, skip pointers, matriz termo-documento, etapas de interseção. | Validação de índices e posições; HNSW e recuperação híbrida posteriormente; não implementar motor de busca. |
| `modeltex-memory` | Mapa de endereços, cache, paginação, TLB, alocação, pilha e registros de ativação. | Comparar bytefield, pipeline e datastructures; não simular arquitetura completa. |
| `modeltex-datavault` | Hubs, links, satellites, chaves de negócio, histórico, origens; PIT/bridge posterior. | Verificar se extensão de ER/dimensional é suficiente; não repetir estrela/OLAP. |
| `modeltex-semnet` | Redes semânticas, frames e grafos conceituais de Sowa; slots, relações e tipos/instâncias. | Comparar KG, ontology, concept e ODM; não repetir RDF/LPG/VOWL. |
| `modeltex-sets` | Diagramas de Venn, Euler, UpSet, regiões e contagens de interseções. | Comparar venndiagram; não inventar proporções nem cálculo automático de regiões. |
| `modeltex-wireframe` | Wireframes de baixa fidelidade desktop/móvel, componentes, grupos, formulários e estados. | Não repetir navigation, IFML ou taskmodels; sem reconstrução de interfaces proprietárias. |

### Novos perfis e melhorias de pacotes existentes

- `modeltex-petri`: primeiro marcações e disparos explícitos P/T ordinária; depois matrizes Pre/Post/incidência, grafo de alcançabilidade limitado, árvores de cobertura para classes admissíveis, workflow nets e PNML. Diferenciar semânticas de P/T, CPN, inibidor, reset e redes temporizadas. Multiview apenas opcional no documento.
- `modeltex-automata`: PDA, Mealy/Moore, máquinas de Turing, transdutores e Büchi, com configurações sucessivas opcionais.
- `modeltex-trees`: B+, k-d, R, Huffman e árvores de busca; perfis de árvores de álgebra relacional e planos físicos de consultas (scan, sort, join, aggregate). Avaliar `modeltex-queryplan` separado somente se a extensão de trees não bastar; EXPLAIN JSON posterior, custos e cardinalidades fornecidos, não inventados.
- `modeltex-datastructures`: skip lists, Union-Find, hashing aberto/cuckoo, Bloom filters, suffix arrays, matrizes esparsas.
- `modeltex-gametree` e `modeltex-cgt`: minimax, alfa-beta, MCTS, forma normal e melhores respostas, valores Sprague–Grundy para casos finitos acíclicos; coordenar com trees.
- `modeltex-boardgame`: topologia comum, estados de ocupação, conservação de IDs, movimentos e setas entre posições; sem simulação genérica de regras.
- `modeltex-sacm`: avaliar perfis GSN e CAE, preservando seus símbolos e semântica.
- `modeltex-quadrants` e `modeltex-tables`: BCG, Eisenhower, poder/interesse, impacto/esforço, Ansoff, GE–McKinsey, Pugh, AHP, rastreabilidade; usar table-basic onde adequado.
- `modeltex-concept`: V epistemológico de Gowin (domínios conceitual e metodológico); avaliar perfil ou pacote educacional próprio.
- `modeltex-uml`, `modeltex-trace` e `modeltex-msc`: avaliar AUML/FIPA, diferenças evolutivas e protocolos distribuídos; ICONIX apenas se houver lacuna além dos estereótipos existentes.

A especificação de 27/12/2026 contém os contratos, validações, exemplos e referências de partida para cada item (documento de trabalho `ModelTeX_Especificacao_Expansao.md`).

## Backlog fundamentado na auditoria dos livros — 2026-12-27

O autor aprovou a inclusão das propostas derivadas da auditoria de [xexeo/Livros](https://github.com/xexeo/Livros/tree/318104991c03d94648860e74e0c5e644787515ab). Foram examinados 362 ambientes de figura nos fontes alcançáveis pelos livros e apostilas, incluindo 40 figuras TikZ no estudo de caso de empréstimos, além de imagens externas e tabelas. A auditoria de fontes e legendas não equivale a uma inspeção visual de todas as imagens binárias; seis capítulos de representações de texto referenciados estavam ausentes. A prioridade decorre do uso efetivo nos livros, não de uma avaliação abstrata do número de diagramas possíveis. Confirmar API e lacunas no catálogo atual antes de implementar. O nome de cada novo pacote é candidato, não promessa de implementação.

### Novos pacotes / perfis a especificar

| Prioridade | Candidato | Evidência nos livros e escopo | Delimitação |
|---|---|---|---|
| Muito alta | `modeltex-pyramid` | DIKW (`120_dikw.tex`), pirâmides de Maslow, de valor B2C/B2B, do escopo de Engenharia de Software e de testes. Níveis ordenados, subdivisões de níveis, rótulos internos/externos, legenda e opção monocromática. | Diferenciar pirâmide hierárquica de triângulo de restrições (prazo, custo, escopo); avaliar este último como perfil de `basic`, não impor hierarquia inexistente. |
| Muito alta | `modeltex-projectcharts` | EVM (PV, EV, AC, data de corte, valores e variâncias fornecidos), burndown e burnup (escopo variável, referência, realizado, restante), nos capítulos de gerência e de empréstimos. | Usar PGFPlots ou renderizador equivalente como infraestrutura; não reconstruí-lo. Explicitar unidades, calendários e convenções, preservar dados reais e não inventar medidas. |
| Alta | `modeltex-lifecycle` | Modelo em V (relações de verificação/validação), espiral de Boehm, RUP, prototipagem, Scrum, XP, CRISP-DM e ciclos de vida de dados (Wing). | Comparar `spem`, `flowchart`, `bpmn` e `basic` primeiro. Fazer perfis tipados apenas quando houver semântica e visualização distintas; não criar biblioteca de padrões de projeto. |
| Alta | Perfil Pareto | `ParetoSimples.tex` e `ParetoCusto.tex`: categorias, valores, ordenação, percentual acumulado, duas escalas e critérios de empate. | Avaliar módulo próprio ou perfil de gráficos; usar PGFPlots, não duplicar a infraestrutura de plotagem. |
| Média | Perfil de curvas qualitativas | OLTP/OLAP, custo e influência de partes interessadas, curvas de falha de hardware/software, dívida técnica, complexidade de Lehman, COCOMO II, TCO, barras comparativas. | Distinguir curvas conceituais sem dados de gráficos quantitativos; não inventar escalas/dados. Histogramas, pizza e treemap só justificam perfil se houver ganho semântico; preservar exemplos de Tableau/Excel. |

### Extensões e casos de validação de módulos existentes

| Prioridade | Módulo | Tarefa sustentada pelos livros |
|---|---|---|
| Alta | `gantt` | Verificar e, se faltar, especificar linha de base, execução realizada e previsão restante sobrepostas na mesma linha, datas de corte, progresso, resumos, marcos, calendários de dias úteis e caminho crítico. Confrontar cronogramas e redes `pertcpm` dos exemplos reais, preservando as convenções de datas. |
| Alta | `uml`, `bpmn`, `er`, `c4`, `trace` | Usar os 40 desenhos do caso de empréstimos para verificar cobertura: 16 sequências (UC01–UC16, mensagens, retornos, fragmentos/alternativas, lifelines), casos de uso, classes, BCE, estados, componentes, implantação, BPMN, contexto, modelo lógico e rastreabilidade. Converter em primeiro lugar o que já está coberto; registrar lacunas comprovadas, sem duplicar notações. |
| Alta | `dimensional` + `multiview` | BEAM*: reconstruir tabelas de histórias e dimensões, hierarquias, matriz de eventos e sequência de descoberta das informações a partir de um modelo e etapas/IDs estáveis. Usar as vistas nativas de dimensional quando suficientes. Avaliar composição e deltas com multiview apenas no documento, sem dependência obrigatória ou recíproca; sem layout automático. |
| Alta | `ishikawa`, `causal`, `multiview` | Converter os três diagramas de espinha de peixe (completo, resumido, expandido) e a causa raiz vertical; investigar vistas por níveis com IDs compartilhados. Preservar a distinção entre hipótese causal e causalidade demonstrada. |
| Média | `organogram` | Perfil radial/circular com grupos de direção colegiada; avaliar orientação invertida com o organograma do Poder Judiciário. Subordinação e assessoria convencionais já têm fontes ModelTeX no livro. |
| Média | `graph` | Perfil de histórico Git: commits identificáveis, arestas de precedência, ramos, merge, referências, forma linear ou divergente; preservar sentido das arestas e permitir posições manuais. Validar com o fluxo de integração do caso de empréstimos. |
| Média | `sets` / `quadrants` | Modelo de saliência de partes interessadas de Mitchell, Agle e Wood (poder, legitimidade, urgência), com interseções rotuladas; matriz de tratamento/interesse/poder. Reusar Venn de três conjuntos e quadrantes existentes antes de criar extensões. |
| Média | `tables` / `table-basic` | Matriz arquitetural de Zachman, níveis/áreas CMMI e planilha de pontos de função. Definir rótulos, eixos, células, legenda e impressão monocromática; não duplicar tabelas já suportadas. |
| Média | `essence` | Kernel, espaços de atividades e competências SEMAT: confrontar com as figuras do livro e o catálogo atual, verificar se é possível produzir as vistas completas sem recriação manual. |
| Média | `concept`, `basic`, `goals`, `bmm`, `flowchart`, `aris`, `archimate`, `nassi`, `pipeline` | Testar modelos conceituais, hierarquias de qualidade (McCall, ISO 25010, SWEBOK), virtualização, modelos de requisitos, objetivos aspiracionais, regras, cadeia de valor, componentes/fontes de DW, arquitetura, fluxogramas e Nassi–Shneiderman com exemplos reais. Não criar pacote de mapa mental. |
| Baixa | `storymap` e cartões | Cartões Volere, história de usuário e anotações didáticas; testar suporte existente antes de propor uma extensão. Story Map e Kanban já pertencem a storymap. |
| Baixa | `wireframe` | Avaliar apenas esboços conceituais de baixa fidelidade quando desejado; preservar capturas de tela das implementações reais. |

### Migração e validação em Livros (trabalho de aplicação, não novos pacotes)

- [ ] [Aplicação de empréstimos](https://github.com/xexeo/Livros/blob/main/ConteudoNovo/appemprestimo.tex): 40 figuras TikZ, incluindo 16 sequências UML e 24 outras (rastreabilidade, contexto, ciclo de trabalho, Story Map, PERT/CPM, Gantt de base e acompanhamento, Kanban, EVM, Canvas, causas, circulação, BPMN, caso de uso parcial, banco lógico, BCE, duas máquinas de estados, classes, duas vistas de componentes/implantação, integração Git, manutenção e encerramento). Preservar as figuras ER, EAP e UC já feitas com ModelTeX. 
- [ ] [Gerência de projetos](https://github.com/xexeo/Livros/blob/main/ConteudoNovo/GerenciaDeProjetos_revisao_cronogramas.tex): substituir redes de precedência, Gantt, marcos, resumos/calendários, acompanhamento, EVM, Kanban, burndown e burnup por fontes declarativas quando houver cobertura. Manter capturas de MS Project e ProjectLibre que ensinam as ferramentas.
- [ ] [BEAM*](https://github.com/xexeo/Livros/blob/main/Conteudo/Beam.tex): cerca de 30 imagens distintas (7W, modelstorming, processos de descoberta e modelagem, tabelas de histórias e dimensões, hierarquias, matriz de eventos), separar original documental de desenho didático; favorecer um modelo reutilizável e vistas por etapa.
- [ ] [Organização das figuras TikZ](https://github.com/xexeo/Livros/tree/main/FigurasTikz): 45 arquivos referenciados, dos quais 32 já usam comandos/estilos ModelTeX; reclassificar sem duplicar. Dos 13 restantes, reapontar as chamadas de `430_orgsimpleshie1.tikz` para `org-vendas.tex`, `430_orgsimpls2.tikz` para `org-operacoes.tex`, e `ch003_3dolappivot.tikz` para `dim-cubo-8-15.tex`, após comparação visual e correção dos caminhos absolutos. Converter os dez restantes quando o pacote suportar a notação: DIKW, dois Pareto, causa raiz, cadeia de valor, duas cargas OLTP/OLAP, influência/custo, modelo fuzzy de Rocha e triângulo de restrições.
- [ ] Converter figuras TikZ internas dos capítulos de situação de DW, qualidade, processo de software, gestão de riscos, testes, manutenção e equipes: pizza, curvas qualitativas, modelo em V, estrutura de riscos de Boehm, propagação de falha, pirâmide de testes, reengenharia, esforço de manutenção e paradigmas de equipes. Mapa do grêmio somente com `concept` ou `graph` se adequado.
- [ ] Converter imagens conceituais externas onde houver ganho: qualidade/SEMAT/SWEBOK, processo de software, arquitetura, organizações, valor, partes interessadas, requisitos, casos de uso, análise de problemas, estimativas, análise de dados e DW; testar nos capítulos correspondentes. Considerar fluxos de elicitação, cartões, diagramas de regras, saliência, curvas, pirâmides e diagramas hierárquicos com base nos arquivos já auditados.
- [ ] Converter as tabelas de símbolos BPMN (41 PDFs distintos) em exemplares gerados pelo pacote e avaliar os catálogos eEPC; preservar exemplos históricos e específicos de ferramentas quando documentalmente relevantes.
- [ ] Vincular o Canvas e as vistas parciais de preenchimento a [canvaskit](https://github.com/xexeo/latex-canvas), conforme README de `modeltex-tables`; não criar um pacote de Canvas duplicado.
- [ ] Auditar as referências das figuras antigas, corrigir caminhos absolutos (ex.: `D:/GitHub/Livros` em `dim-cubo-8-15.tex`) e manter builds reproduzíveis em caminhos relativos. Os PDFs `figm-*.pdf` e os quadrantes gerados pelos scripts já são saídas ModelTeX; não tratar como pendências de conversão.
- [ ] Validar todas as substituições com compilação do fonte e do trecho/capítulo usando pdfLaTeX e LuaLaTeX quando aplicável; inspecionar os desenhos renderizados em tamanho de impressão, checar rótulos, cardinalidades, mensagens, setas, dados e legibilidade; preservar legendas, rótulos, citações, significado e versões originais pertinentes. Relatar por figura qualquer opção ausente, com módulo, exemplo mínimo reproduzível, comportamento esperado e impacto. Não modificar pacotes automaticamente para contornar lacunas.

A regra de arquitetura continua sendo a de [OMGDD.md](OMGDD.md) e [AGENTS.md](AGENTS.md): sem funcionalidades específicas no núcleo OMG DD, sem codependências entre pacotes, sem layout automático. Alterações em módulos futuros devem seguir a programação literária, exemplos, testes, verificação dual-engine e documentação EN/PT, incluindo exemplo estritamente monocromático. Na ausência de uma opção, primeiro demonstrar a lacuna e propor a menor mudança no módulo apropriado. O backlog registra necessidades e não inicia ou reserva desenvolvimento simultâneo.


## Notas do ModelTeX-dimensional

O [ModelTeX-dimensional v0.1.0](https://xexeo.github.io/ModelTeX/dimensional/pt/) implementa vistas de Kimball, BEAM* e DFM sobre um modelo comum.

**Uso nos livros do autor:** o livro de Data Warehouse (`MaterialEducacional/LivroDataWarehouse.pdf`) usa o Modelo Estrela de Kimball e o método BEAM*. Partir das notações e exemplos dele.

**Perfis a especificar:** estrela, floco de neve e constelação (lógico); Dimensional Fact Model (conceitual); BEAM* (estrela aumentada com *short codes*, matriz de eventos, carta de hierarquia e linha de tempo); matriz de barramento de Kimball; tabelas ponte. Comparar com `modeltex-er`, `modeltex-sdmn` e `modeltex-tables` para não duplicar.

### Referências usadas no livro do autor

- Kimball, R.; Ross, M. (2013). *The Data Warehouse Toolkit*, 3ª ed. Wiley. ISBN 1118530802.
- Kimball, R. et al. (2008). *The Data Warehouse Lifecycle Toolkit*, 2ª ed. Wiley.
- Corr, L.; Stagnitto, J. (2012, ano como citado no livro). *Agile Data Warehouse Design* (BEAM*).
- Inmon, W. H. (2005). *Building the Data Warehouse*, 4ª ed. Wiley. ISBN 978-0-7645-9944-6.

### Referências com DOI conferido em busca na web

- Golfarelli, M.; Maio, D.; Rizzi, S. (1998). The Dimensional Fact Model: a conceptual model for data warehouses. *IJCIS* 7(2–3), 215–247. https://doi.org/10.1142/S0218843098000118
- Golfarelli, M.; Maio, D.; Rizzi, S. (1998). Conceptual design of data warehouses from E/R schemes. HICSS-31. https://doi.org/10.1109/HICSS.1998.649228
- Sapia, C.; Blaschka, M.; Höfling, G.; Dinter, B. Extending the E/R model for the multidimensional paradigm. LNCS 1552 (ME/R). https://doi.org/10.1007/978-3-540-49121-7_9
- Tryfona, N.; Busborg, F.; Christiansen, J. G. B. (1999). starER: a conceptual model for data warehouse design. DOLAP. https://doi.org/10.1145/319757.319776
- Luján-Mora, S.; Trujillo, J.; Song, I.-Y. (2006). A UML profile for multidimensional modeling in data warehouses. *DKE* 59(3), 725–769. https://doi.org/10.1016/j.datak.2005.11.004
- Vaisman, A.; Zimányi, E. (2022). *Data Warehouse Systems: Design and Implementation*, 2ª ed. (MultiDim). Springer. https://doi.org/10.1007/978-3-662-65167-4

### Referências ainda a conferir

- Golfarelli, M.; Rizzi, S. (2009). *Data Warehouse Design: Modern Principles and Methodologies*. McGraw-Hill.
- Malinowski, E.; Zimányi, E. (2008). *Advanced Data Warehouse Design*. Springer.
- Husemann, B.; Lechtenbörger, J.; Vossen, G. (2000). Conceptual data warehouse design. DMDW.
- Adamson, C. (2010). *Star Schema: The Complete Reference*. McGraw-Hill.
- OMG. *Common Warehouse Metamodel* (CWM) 1.1.
- Linstedt, D.; Olschimke, M. (2015). *Building a Scalable Data Warehouse with Data Vault 2.0* (para delimitar o escopo).

## Em seguida (itens 8 a 14 — concluídos)

Todos os itens 12–14 foram concluídos e publicados em v0.1.0:
- ~~12. `modeltex-ifml`~~ (v0.1.0) — https://xexeo.github.io/ModelTeX/ifml/
- ~~13. `modeltex-navigation`~~ (v0.1.0) — https://xexeo.github.io/ModelTeX/navigation/
- ~~14. `modeltex-uaf`~~ (v0.1.0) — https://xexeo.github.io/ModelTeX/uaf/

## Backlog priorizado (itens 16 a 35 — concluídos)

Todos os itens 16–35 do backlog priorizado foram concluídos, verificados em pdfLaTeX e LuaLaTeX, inspecionados visualmente e publicados no catálogo (98/98 lançados):

| Ordem | Pacote | Versão | Site |
|---:|---|---|---|
| 16 | `modeltex-rbd` | v0.1.0 | https://xexeo.github.io/ModelTeX/rbd/ |
| 18 | `modeltex-aadl` | v0.1.0 | https://xexeo.github.io/ModelTeX/aadl/ |
| 19 | `modeltex-usecasemap` | v0.1.0 | https://xexeo.github.io/ModelTeX/usecasemap/ |
| 20 | `modeltex-stpa` | v0.1.0 | https://xexeo.github.io/ModelTeX/stpa/ |
| 21 | `modeltex-ishikawa` | v0.1.0 | https://xexeo.github.io/ModelTeX/ishikawa/ |
| 22 | `modeltex-datastructures` | v0.1.0 | https://xexeo.github.io/ModelTeX/datastructures/ |
| 23 | `modeltex-pipeline` | v0.1.0 | https://xexeo.github.io/ModelTeX/pipeline/ |
| 24 | `modeltex-expressg` | v0.1.0 | https://xexeo.github.io/ModelTeX/expressg/ |
| 25 | `modeltex-yang` | v0.1.0 | https://xexeo.github.io/ModelTeX/yang/ |
| 26 | `modeltex-iec61499` | v0.1.0 | https://xexeo.github.io/ModelTeX/iec61499/ |
| 27 | `modeltex-kinematic` | v0.1.0 | https://xexeo.github.io/ModelTeX/kinematic/ |
| 28 | `modeltex-ffbd` | v0.1.0 | https://xexeo.github.io/ModelTeX/ffbd/ |
| 29 | `modeltex-contextmap` | v0.1.0 | https://xexeo.github.io/ModelTeX/contextmap/ |
| 30 | `modeltex-timedautomata` | v0.1.0 | https://xexeo.github.io/ModelTeX/timedautomata/ |
| 32 | `modeltex-taskmodels` | v0.1.0 | https://xexeo.github.io/ModelTeX/taskmodels/ |
| 33 | `modeltex-fram` | v0.1.0 | https://xexeo.github.io/ModelTeX/fram/ |
| 34 | `modeltex-demo` | v0.1.0 | https://xexeo.github.io/ModelTeX/demo/ |
| 35 | `modeltex-e3value` | v0.1.0 | https://xexeo.github.io/ModelTeX/e3value/ |

## Escopo e dependências

- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts é perfil de automata; Petri/CPN estão em um único pacote. GSN deve ser comparado com SACM; ontologias com `modeltex-ontology` e ODM; proveniência com PPMN e `modeltex-provenance`; confiabilidade com RAAML e `modeltex-faulttree`. SACM, ODM e RAAML ainda não têm implementação.
- Mind maps excluídos por informalidade.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso.
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Repositórios OMG preparados (concluídos — v0.1.0)

Todos os 6 pacotes OMG (`ModelTeX-odm`, `ModelTeX-raaml`, `ModelTeX-sacm`, `ModelTeX-smm`, `ModelTeX-sysml2`, `ModelTeX-utp2`) foram verificados em `pdfLaTeX` e `LuaLaTeX`, publicados no GitHub Pages e registrados no catálogo (**104/104 lançados**).

## Possibilidades futuras em discussão

Ideias anotadas a pedido do autor. Não estão na fila nem no backlog, e não autorizam implementação.

- `modeltex-oohistory` — Notações históricas de orientação a objetos, um perfil por método: Booch, OMT (Rumbaugh), OOSE/Objectory (Jacobson), Coad–Yourdon, Shlaer–Mellor, Martin–Odell e cartões CRC; começar por OMT e Booch. Booch, OMT, Coad e Shlaer são citados nos livros do autor de Análise de Sistemas e de Engenharia de Software (conferido por busca de nomes; falta ver se há diagramas). Datas e referências a conferir.
- Perfil de busca no `modeltex-trees` — Árvores de busca, minimax, poda alfa-beta e A* com custos. Especificar junto com `modeltex-gametree` para não duplicar minimax.
- Redes semânticas e grafos conceituais foram movidos para a proposta de expansão de 27/12/2026 (`modeltex-semnet`).
- `modeltex-agents` — Fluxos de LLM, RAG, ferramentas e sistemas multiagente; não se achou notação estável.
- Diagramas de requisitos ainda não explorados (levantados em 2026-12-21; referências de memória, a conferir; falta pesquisar se já há pacotes LaTeX):
  - *Problem Frames* (M. Jackson, 2001): movido para a proposta de expansão de 27/12/2026 (`modeltex-problemframes`).
  - Mapa de histórias, *user story mapping* (Patton, 2014): atividades, tarefas e fatias de entrega; pacote ou canvaskit.
  - *Event Storming* (Brandolini): eventos, comandos, atores e políticas em linha do tempo.
  - *Impact Mapping* (Adzic, 2012): objetivo, atores, impactos e entregas; talvez perfil de `modeltex-goals`.
  - Modelos RML (Beatty e Chen, 2012, *Visual Models for Software Requirements*): conferir antes a sobreposição com pacotes existentes.
  - *Service Blueprint* (Shostack, 1984): jornada ligada aos processos internos; canvaskit ou pacote.
  - *Example Mapping* (Wynne): cartões de regra, exemplo e dúvida; canvaskit.

## Não fazer: já há bons pacotes LaTeX

Usar o pacote indicado em vez de criar um no ModelTeX, salvo decisão expressa do autor. A divisão segue o critério: o pacote oferece uma linguagem como a do ModelTeX (comandos que nomeiam os elementos do modelo, em sintaxe concisa) ou apenas formas e desenho em nível baixo? A classificação é uma avaliação preliminar, sem teste dos pacotes. "Conferido" indica que a existência do pacote apareceu em busca na web em 2026-12-21; "a conferir" vem de memória.

### Já usam uma linguagem como a nossa

| Diagrama | Pacote | Situação | Linguagem / observação |
|---|---|---|---|
| Feynman | `tikz-feynman` | Conferido | Vértices e tipos de linha; posicionamento automático requer LuaLaTeX (a conferir) |
| Gantt | `pgfgantt` | Conferido | Barras, marcos, grupos e ligações |
| Circuitos elétricos e eletrônicos | `circuitikz` | Conferido | Componentes nomeados sobre caminhos TikZ |
| Circuitos quânticos | `quantikz` | A conferir | Portas em grade |
| Formatos de pacotes e campos de bits | `bytefield` | A conferir | Campos e palavras |
| Estruturas químicas e mecanismos | `chemfig` | A conferir | Notação compacta de ligações |
| Árvores de dependência sintática | `tikz-dependency` | A conferir | Palavras e arcos; árvores sintáticas: `forest` |

### Poderiam ser melhorados

Há pacote, mas um ModelTeX poderia acrescentar linguagem de modelo, atualização de norma ou integração com `modeltex-base`. Constar aqui não coloca o item na fila.

| Diagrama | Pacote | Situação | O que melhorar |
|---|---|---|---|
| ORM 2 | `tkz-orm` | Conferido | Estilos TikZ; versão de 2016 |
| Símbolos militares de mapa (APP-6) | `milsymb` | Conferido | Cobre APP-6(C), edição anterior à atual; testado só com LaTeX |
| P&ID e fluxogramas de processo | `chempid` (ISO 10628-2), `pfdicons` | Conferido | Ligações entre equipamentos em nível de modelo; não se achou pacote para ISA-5.1 |
| Ladder (IEC 61131-3) | `tikz-ladder` | Conferido | Construído como biblioteca de circuitos, por caminhos; falta linguagem de degraus |
| Feynman (alternativas antigas) | `axodraw2`, `feynmf` | Conferido | Não refazer: preferir `tikz-feynman` |
| EXPRESS-G | `expressg` | Conferido | Cobertura da ISO 10303-11 não confirmada; `modeltex-expressg` segue no backlog |

## Publicados (66, conforme o catálogo)

- modeltex-archimate v1.0.0 — Especificação completa Open Group ArchiMate 3.2: todos os 60 elementos nas 7 camadas, ícones normativos de canto, nós e platôs 3D, faixas automáticas de camada e 11 relacionamentos.
- modeltex-argument v0.1.0 — Diagramas de Argumentação — Modelo de Toulmin, Frameworks de Argumentação Abstrata e Bipolar de Dung e Mapas Estruturados de Argumentos sobre OMG DD 1.1.
- modeltex-aris v0.6.0 — Diagramas ARIS para LaTeX/TikZ: Cadeias de Processos (EPC, eEPC), Alocação de Funções (FAD), Cadeias de Valor, Casa ARIS e organogramas.
- modeltex-automata v0.1.0 — Autômatos finitos e Statecharts de Harel em LaTeX/TikZ, com perfis distintos.
- modeltex-base v0.6.1 — Base compartilhada do ecossistema ModelTeX: inclusão proporcional de figuras (\diagram, \diagramfit), nós/ligações base, rotas retas/curvas/ortogonais e chaves de rótulo.
- modeltex-bayes v0.1.0 — Modelos Gráficos Probabilísticos — Redes Bayesianas (DAGs), Campos Aleatórios de Markov, Grafos de Fatores e Notação de Placas Aninhadas sobre OMG DD 1.1.
- modeltex-block v0.2.0 — Diagramas de Blocos de Sistemas de Controle (Ogata / Åström & Murray / Simulink) — Funções de Transferência, Somadores, Ganhos, blocos Não Lineares e Realimentação sobre OMG DD 1.1. Desde a 0.2.0, blocos de simulação no estilo Simulink/Xcos (fontes, integrador, atraso, mux/demux, scope e tabela de consulta).
- modeltex-bmm v0.2.0 — Diagramas OMG BMM 1.3 (Business Motivation Model): fins (visão, metas, objetivos), meios (missão, estratégias, táticas), influenciadores, avaliações e relações.
- modeltex-bondgraph v0.1.0 — Bond Graphs para Sistemas Físicos e Mecatrônicos Multidomínio (Paynter; Karnopp et al.) — Fontes, R/C/I, Junções 0/1, TF/GY, Meias-Setas e Traços Causais.
- modeltex-bowtie v0.1.0 — Diagramas Bowtie de Análise de Riscos (IEC 31010 / CCPS) — Perigo, Evento de Topo, Ameaças, Barreiras Preventivas e Mitigadoras, Consequências, Fatores e Controles de Degradação sobre OMG DD 1.1.
- modeltex-bpmn — Diagramas de processos e colaboração OMG BPMN 2.0 em LaTeX/TikZ, com raias, pools, gateways, eventos de borda, importação LuaLaTeX (.bpmn/.bpm) e conversor Python.
- modeltex-c4 v0.1.0 — Diagramas de arquitetura de software do modelo C4 (Contexto, Contêineres, Componentes, Dinâmicos e Implantação) em LaTeX/TikZ sobre modeltex-base OMG DD 1.1.
- modeltex-cmmn v0.1.0 — Diagramas de gestão de casos OMG CMMN 1.1, com estágios, marcos e critérios.
- modeltex-concept v0.1.0 — Mapas Conceituais (Novak & Gowin, 1984 / CmapTools) com pergunta focal, conceitos hierárquicos, frases de ligação e ligações cruzadas sobre OMG DD 1.1.
- modeltex-decision v0.1.0 — Diagramas de Análise de Decisão — Árvores de Decisão de Raiffa e Diagramas de Influência de Howard e Matheson — sobre OMG DD 1.1.
- modeltex-devs v0.1.0 — Especificação de Sistemas a Eventos Discretos (DEVS Clássico e Paralelo, Zeigler et al.) — diagramas Atômicos de estados e Acoplados de blocos e portas sobre OMG DD 1.1.
- modeltex-dimensional v0.1.0 — Modelagem dimensional de data warehouses com vistas Kimball, BEAM* e DFM a partir da mesma descrição.
- modeltex-dfd v1.0.0 — Diagramas de Fluxo de Dados (DFD) nas notações Yourdon/DeMarco, Ward–Mellor, Gane & Sarson e SSADM v4, com numeração hierárquica e dicionário de dados DeMarco.
- modeltex-dmn v0.2.0 — Diagramas de Requisitos de Decisão (DRD) OMG DMN 1.6, dependências tipadas (informação, conhecimento, autoridade) e tabelas de decisão em LaTeX/TikZ.
- modeltex-er v0.3.0 — Diagramas entidade-relacionamento nas notações Chen, pé-de-galinha (crow's foot), UML e IDEF1X a partir de uma única descrição, com pontas de cardinalidade em TikZ.
- modeltex-essence v0.3.0 — Diagramas e cartões de estado imprimíveis OMG Essence 1.2 (SEMAT): alfas, grafos de estados, produtos de trabalho, atividades e práticas em LaTeX/TikZ.
- modeltex-eventstorming v0.1.0 — Diagramas de Event Storming (Alberto Brandolini / DDD) — Eventos de Domínio e Pivotais, Comandos, Atores, Agregados, Políticas, Modelos de Leitura, Sistemas Externos, Hotspots, Contextos Delimitados e Linha do Tempo sobre OMG DD 1.1.
- modeltex-eventtree v0.1.0 — Árvores de eventos (IEC 62502): evento iniciador, barreiras binárias ou com vários estados, probabilidades condicionais, sequências e frequências calculadas.
- modeltex-faulttree v0.1.0 — Análise por Árvore de Falhas (IEC 61025:2006 e NASA FTA) — eventos Topo/Básico/Não Desenvolvido/Casa/Transferência e portas AND, OR, PAND, XOR, Votação e Inibição sobre OMG DD 1.1.
- modeltex-feature v0.1.0 — Modelos de características FODA (Kang et al. 1990 / FeatureIDE) para Linhas de Produtos de Software com relações obrigatórias, opcionais, XOR/OR e restrições transversais.
- modeltex-flowchart v0.2.0 — Fluxogramas tradicionais ISO 5807:1985 de dados, programas e sistemas construídos nativamente sobre OMG DD 1.1 (modeltex-base): todos os 23 símbolos normativos, links zigue-zague e waypoints.
- modeltex-gameflow v0.1.0 — Loops centrais e meta de jogabilidade, mapas de progressão com portões de desbloqueio e fluxos de telas de jogos sobre OMG DD 1.1.
- modeltex-goals v0.1.0 — Engenharia de Requisitos Orientada a Objetivos (iStar 2.0, ITU-T Z.151 GRL e KAOS) com atores, objetivos, softgoals, tarefas, obstáculos e dependências sobre OMG DD 1.1.
- modeltex-grafcet v0.1.0 — GRAFCET (IEC 60848 / Sequential Function Charts) — Etapas Iniciais/Normais/Macro, Ações, Transições com Receptividades e ramos AND/OR sobre OMG DD 1.1.
- modeltex-grammar v0.1.0 — Diagramas sintáticos e ferroviários (Wirth 1977 / EBNF / estilo SQLite) com terminais, não-terminais, escolhas, opcionais e laços em LaTeX/TikZ.
- modeltex-hasse v0.1.0 — Diagramas de Hasse para Posets, Reticulados e Álgebras Booleanas (Davey & Priestley) — grade de níveis, coberturas, cadeias, anticadeias, ideais e filtros sobre OMG DD 1.1.
- modeltex-ibis v0.1.0 — Diagramas de design rationale IBIS, gIBIS, Compendium e QOC com Questões, Posições, Prós, Contras, Decisões, Opções e Critérios.
- modeltex-idef v0.3.0 — Coleção IDEF para LaTeX/TikZ — diagramas funcionais IDEF0 com setas ICOM, IDEF1, modelagem de dados IDEF1X, processos IDEF3 e ontologias IDEF5.
- modeltex-jackson v0.2.0 — Jackson Structured Programming (DSD, PSD com backtracking, condições e operações) e Jackson System Development (ESD, SSD/Network com fluxos de dados, vetores de estado, rough merges e multiplicidade ||).
- modeltex-kg v0.1.0 — Grafos de Conhecimento em dois perfis — W3C RDF 1.1 / RDF-star (ovais de IRI, literais, nós anônimos, grafos nomeados) e Labeled Property Graphs (LPG / Neo4j Arrows / ISO GQL) — sobre OMG DD 1.1.
- modeltex-machinations v0.1.0 — Diagramas Machinations de economia interna de jogos (Dormans 2010) com Fontes, Poços, Drenos, Conversores, Traders, Portões, Atrasos e fluxos de recursos/estado.
- modeltex-msc v0.1.0 — Message Sequence Charts (ITU-T Z.120) — linhas de vida, barras de término, mensagens, gates de moldura, condições hexagonais, timers ampulheta, corregions e expressões inline sobre OMG DD 1.1.
- modeltex-nassi v0.1.0 — Diagramas Nassi–Shneiderman (estrutogramas / DIN 66261) para algoritmos estruturados — sequências, seleções, casos, laços e paralelismo — em LaTeX/TikZ.
- modeltex-neural v0.3.0 — Redes neurais: camadas com formas e parâmetros calculados, vistas por neurônios, volumes e grafo, células RNN/LSTM/GRU, transformer por primitivas ou pronto, blocos reutilizáveis, colapso e zoom. Falta roteamento automático (ver o manual do pacote).
- modeltex-ontology v0.1.0 — Diagramas de ontologias W3C OWL 2 na notação VOWL 2.0 — círculos de classes, datatypes, caixas de propriedades azuis/verdes, operadores e cardinalidades sobre OMG DD 1.1.
- modeltex-opm v0.1.0 — Metodologia Objeto-Processo (ISO 19450 / Dov Dori) — Objetos, Processos, Estados, Enlaces Estruturais e Procedurais e In-Zooming SD→SD1 sobre OMG DD 1.1.
- modeltex-organogram v0.2.0 — Organogramas, árvores EAP/WBS e hierarquias organizacionais gerados a partir de descrições concisas, com conexões ortogonais e papéis de assessoria.
- modeltex-ovm v0.1.0 — Modelos de Variabilidade Ortogonal (Pohl et al. 2005 / ISO/IEC 26550) com triângulos de Pontos de Variação, Variantes, arcos [min..max] e restrições requires/excludes sobre OMG DD 1.1.
- modeltex-pertcpm v0.2.0 — Diagramas de rede PERT e CPM para cronogramas de projetos com caixas de atividade configuráveis, folgas e destaque do caminho crítico.
- modeltex-petri v0.1.0 — Redes de Petri Lugar/Transição (P/T) e Redes de Petri Coloridas (CPN) em LaTeX/TikZ com fichas, capacidades, arcos inibidores, guardas e inscrições de arco.
- modeltex-ppmn v0.2.0 — Rastreie entidades, atividades e responsáveis desde os dados de origem até o artefato derivado.
- modeltex-provenance v0.1.0 — Diagramas de proveniência de dados W3C PROV-DM / PROV-N com Entidades ovais, Atividades retangulares, Agentes pentagonais, Bundles e relações PROV.
- modeltex-quadrants v0.2.0 — Gráficos de quatro quadrantes com escalas e divisões configuráveis, além de cubos de análise com três critérios e pontos rotulados.
- modeltex-queueing v0.1.0 — Sistemas e Redes de Filas (Kleinrock 1975–1976; Kendall; Jackson) com buffers abertos à esquerda, estações M/M/1 e M/M/c, centros de atraso e roteamento sobre OMG DD 1.1.
- modeltex-sankey v0.1.0 — Diagramas de Fluxo Proporcional de Sankey (Schmidt / SankeyMATIC) — barras proporcionais, fitas Bézier empilhadas, conservação e ramos descendentes de perdas.
- modeltex-sd v0.1.0 — Ciclos causais e diagramas de estoques e fluxos de Dinâmica de Sistemas com vistas Vensim e Stella.
- modeltex-sdl v0.1.0 — Diagramas de processo ITU-T Z.100 SDL/GR — Start, State, Input côncavo, Output convexo, Save, Task/Timer, Decision, Procedure Call, Create e Stop sobre OMG DD 1.1.
- modeltex-sdmn v0.3.0 — Desenhe itens de dados compartilhados, suas definições e seu uso em BPMN, CMMN e DMN.
- modeltex-spem v0.4.0 — Vistas de processo do SPEM 2.0 com fluxos, papéis, produtos de trabalho e portas de componentes.
- modeltex-ssm v0.1.0 — Modelos conceituais de atividades da Soft Systems Methodology (Checkland, 1981/2000) com bolhas numeradas, dependências lógicas, fronteiras e controle 3E/5E sobre OMG DD 1.1.
- modeltex-story v0.1.0 — Grafos de narrativa interativa e histórias ramificadas (passagens Twine, escolhas, condições, hubs e finais) sobre OMG DD 1.1.
- modeltex-structurechart v0.1.0 — Diagramas de Estrutura de Constantine e Yourdon — módulos, bibliotecas com barras laterais, acoplamentos paralelos de dados/controle, losangos condicionais e arcos de laço sobre OMG DD 1.1.
- modeltex-sysml v0.3.0 — Todos os 9 diagramas OMG SysML 1.7 (BDD, IBD, Requisitos, Paramétrico, Pacotes, Atividade, Estados, Sequência e Casos de Uso) com molduras padrão, portas, fluxos e alocações sobre modeltex-uml.
- modeltex-tables v0.3.0 — Tabelas nativas LaTeX para SWOT, GUT, RACI, CRUD, matrizes de risco e QFD, com tabelas multipágina e painéis opcionais de correlação.
- modeltex-threat v0.1.0 — Modelagem de ameaças com Árvores de Ataque–Defesa (portas OR, AND, SAND, contramedidas, custo/dificuldade) e diagramas STRIDE com fronteiras de confiança sobre OMG DD 1.1.
- modeltex-timing v0.1.0 — Diagramas de Temporização Digital (IEEE 1164/1800 e WaveDrom) — Clocks, sinais binários, High-Z, X hachurado, barramentos multi-bit, Setup/Hold e setas causais.
- modeltex-trace v0.1.0 — Diagramas Espaço-Tempo de Sistemas Distribuídos — Relógios de Lamport, Relógios Vetoriais, ordenação causal e cortes consistentes/inconsistentes de Chandy–Lamport sobre OMG DD 1.1.
- modeltex-trees v0.1.0 — Árvores de estruturas de dados e algoritmos (BST, AVL com fatores de balanceamento, Rubro-Negras, Árvores B multi-chave, Heaps Binários e Tries) sobre OMG DD 1.1.
- modeltex-ufo v0.1.0 — Diagramas de classes OntoUML fundamentados na UFO sobre `modeltex-uml` — um comando por estereótipo de classe e de associação, cores por natureza ontológica, verificação de conformidade com a especificação, listagens em Tonto e monocromático estrito.
- modeltex-uml v1.1.0 — Todos os 14 tipos de diagrama UML 2.5.1 da especificação OMG, estereótipos de Jacobson, UML in Color, estereótipos customizados e leitores XMI em Lua e Python.
- modeltex-vsm v0.1.0 — Mapeamento de Fluxo de Valor Lean (Rother & Shook, Learning to See) — Caixas de Processo e Dados, Estoques, Supermercados, Push/Pull/Kanban, Heijunka, Kaizen e Escada de Tempo.
- modeltex-wardley v0.1.0 — Mapas de Wardley (Simon Wardley / E. Alex Hudson) — Cadeia de Valor × Evolução, Âncoras, Componentes, Build/Buy/Outsource, Inércia, Evolução, Obsoletos e Pipelines sobre OMG DD 1.1.
