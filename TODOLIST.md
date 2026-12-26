# TODOLIST — expansão da família ModelTeX

Backlog de novas linguagens e extensões, revisado em 2026-12-21. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## Critérios de prioridade

Ordem lexicográfica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrão de referência ao qual o autor tem acesso; (4) padrão existente sem acesso; (5) artigo ou livro de referência; (6) ferramenta ou página de referência. A precedência de um critério superior não pode ser anulada por critérios inferiores.

A/M/B = potencial alto/médio/baixo de uso, estimado a partir de engenharia de software, computação, IA e game design; não constitui confirmação de uso efetivo. P = referência pública candidata (não comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; — = nenhuma norma formal identificada nesta triagem. Não classificar acesso desconhecido como ausência de acesso. A ordem abaixo é provisória: confirmar livros, disciplinas e acesso às normas, depois reordenar lexicograficamente. Escolhas expressas do autor para a fila de implementação (a fila) prevalecem sobre essa ordem. Dentro de empates provisórios, considerar escolhas expressas do autor e adequação ao escopo. Referências bibliográficas e versões normativas são pontos de partida, não auditoria de conformidade.

## Em desenvolvimento

- `modeltex-cloud` — Topologia de Redes & Arquitetura Cloud (nós genéricos de rede + perfis e ícones específicos para AWS, Google Cloud e Microsoft Azure) sobre OMG DD 1.1.
- `table-basic` (sessão paralela) — Camada base declarativa para grades/tabelas e revisão visual geral da família de grades (`modeltex-tables`, seguido um a um por `modeltex-gantt`, `modeltex-dsm`, `modeltex-storymap`).

### Fila expressa do autor (2026-12-25)

- **Derivados de OMG DD (um a um):** ~~`modeltex-bowtie` (v0.1.0)~~ → ~~`modeltex-eventstorming` (v0.2.0)~~ → ~~`modeltex-wardley` (v0.1.0)~~ → ~~`modeltex-serviceblueprint` (v0.1.0)~~ → `modeltex-cloud` (em andamento — Topologia de Redes & Arquitetura Cloud com perfis AWS, Google Cloud, Microsoft Azure).
- **Família de grades (um a um na sessão paralela após `table-basic`):** revisão visual geral + `modeltex-tables` → `modeltex-gantt` → `modeltex-dsm` (DSM / N²) → `modeltex-storymap` (User Story Mapping / Kanban).

## Notas do ModelTeX-dimensional

O [ModelTeX-dimensional v0.1.0](https://xexeo.github.io/ModelTeX-dimensional/pt/) implementa vistas de Kimball, BEAM* e DFM sobre um modelo comum.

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

## Em seguida (itens 4 a 14)

Incluídos por escolha expressa do autor (2026-12-21); vêm antes do backlog priorizado. A pedido do autor, estão ordenados do mais simples para o mais complexo, por estimativa (número de notações e de símbolos, dificuldade de layout e tamanho da norma), sem medição. `modeltex-dimensional` foi reservado primeiro por escolha expressa do autor. Itens marcados "a conferir" não tiveram a referência verificada na web.

4. `modeltex-skillatoms` — Cadeias de habilidades (*skill atoms* e *skill chains*). Referência a conferir: Cook, D. (2007), *The Chemistry of Game Design*.
5. `modeltex-behaviortree` — Árvores de comportamento (sequência, seletor, paralelo, decoradores, ações e condições), para jogos e robótica. Colledanchise, M.; Ögren, P. (2018), *Behavior Trees in Robotics and AI*, https://doi.org/10.1201/9780429489105 (preprint: https://arxiv.org/abs/1709.00084).
6. Perfil de `modeltex-automata` — Máquinas de estados com fluxo, no estilo Stateflow (referência a conferir). Comparar com o perfil de Statecharts e com `modeltex-flowchart`.
7. `modeltex-mission` — Grafos de missão e *lock and key*. Referências a conferir: Dormans, J. (2010), *Adventures in level design*; Adams, E.; Dormans, J. (2012), *Game Mechanics: Advanced Game Design*. Comparar com `modeltex-machinations` e `modeltex-gameflow`.
8. `modeltex-gametree` — Árvores de jogo em forma extensiva (nós de decisão e de acaso, conjuntos de informação, payoffs, subjogos). Já existe `istgame` no CTAN (TikZ, LPPL 1.3c, mantido): comparar antes de especificar. O autor mandou fazer: a existência do `istgame` não dispensa o pacote. Referência a conferir: Kuhn (1953), *Extensive games and the problem of information*.
9. `modeltex-gpss` — Simulação de eventos discretos com diagramas de blocos GPSS (referência a conferir). Comparar com `modeltex-devs` e `modeltex-queueing`.
10. `modeltex-markov` — Cadeias de Markov em tempo discreto e contínuo, nascimento e morte, HMM, MDP e POMDP. IEC 61165:2006, *Application of Markov techniques*. A conferir: Norris, *Markov Chains*; Puterman, *Markov Decision Processes*; Rabiner (1989), tutorial de HMM. Comparar com `modeltex-queueing`, `modeltex-bayes` e `modeltex-automata`.
11. `modeltex-opdesign` — Desenho operacional (linhas de esforço, centros de gravidade; JP 5-0), ciclo OODA (Boyd), cadeia de ataque e modelo diamante de intrusão (Caltagirone et al.). Referências a conferir. Símbolos de mapa APP-6 ficam fora: usar o pacote MilSymb do CTAN.
12. `modeltex-ifml` — OMG IFML 1.0 (https://www.omg.org/spec/IFML/1.0): contêineres e componentes de interface, eventos, ações e fluxos de navegação e dados. Primeiro incremento e exemplo de aceitação (busca, seleção e detalhe com parâmetros) no README do repositório `ModelTeX-ifml`, que já existe sem implementação (também listado no [TODO.md](TODO.md)). Inclui um perfil **WebML**, notação em que o IFML se inspirou (Ceri, Brambilla e Fraternali, *The history of WebML*).
13. `modeltex-navigation` — Mapas de site e ligação entre telas, um perfil por notação: fluxo de diálogo (Engenharia de Informação; documentado no CA Gen); diagramas de transição de Wasserman (1985, https://www.researchgate.net/publication/3188749_Extending_State_Transition_Diagrams_for_the_Specification_of_Human-Computer_Interaction); Dialog Flow Notation (Book e Gruhn, a conferir, https://doi.org/10.1007/978-3-540-27834-4_57); OOHDM (Schwabe e Rossi); UWE (Koch, https://www.pst.ifi.lmu.de/~kochn/JWE-final.pdf); mapa do site (Garrett, *Visual Vocabulary*, a conferir); mapa de navegação (Constantine e Lockwood, a conferir).
14. `modeltex-uaf` — Arquitetura de defesa e de sistemas de sistemas: OMG Unified Architecture Framework (versão a conferir em omg.org), com relação a DoDAF 2.02 (inclui a visão OV-1) e NAF v4. Avaliar reaproveitamento de `modeltex-sysml`.

## Backlog priorizado

### Confiabilidade, risco e arquitetura (itens 15 a 18)

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 16 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 18 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |

### Candidatos levantados em 2026-12-21 (itens 19 a 35)

Triagem por lacuna no catálogo (busca por palavras-chave nos `.dtx`). Uso em livros, uso em aula e acesso ainda não foram avaliados; as referências são pontos de partida e precisam ser confirmadas. Os itens 19 a 23 são de prioridade alta sugerida; os demais, média.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 19 | `modeltex-usecasemap` | ? | ? | ? | ITU-T Z.151 (parte UCM) | Avaliar como perfil de goals, que cobre GRL |
| 20 | `modeltex-stpa` | ? | ? | ? | Leveson & Thomas, *STPA Handbook* | Estrutura de controle |
| 21 | `modeltex-ishikawa` | ? | ? | ? | Ishikawa; ferramentas da qualidade | Causa e efeito |
| 22 | `modeltex-datastructures` | ? | ? | ? | Cormen et al. | Listas, hash, ponteiros; complementa trees |
| 23 | `modeltex-pipeline` | ? | ? | ? | Hennessy & Patterson | Pipeline e caminho de dados |
| 24 | `modeltex-expressg` | ? | ? | ? | ISO 10303-11 | Comparar com expressg (CTAN) |
| 25 | `modeltex-yang` | ? | ? | ? | RFC 8340 | Árvores de módulos YANG |
| 26 | `modeltex-iec61499` | ? | ? | ? | IEC 61499 | Blocos funcionais distribuídos |
| 27 | `modeltex-kinematic` | ? | ? | ? | ISO 3952 | Diagramas cinemáticos |
| 28 | `modeltex-ffbd` | ? | ? | ? | NASA Systems Engineering Handbook | FFBD e N²; N² talvez em tables |
| 29 | `modeltex-contextmap` | ? | ? | ? | Evans, *Domain-Driven Design* | Comparar com c4 |
| 30 | `modeltex-timedautomata` | ? | ? | ? | Alur & Dill; UPPAAL | Perfil de automata |
| 32 | `modeltex-taskmodels` | ? | ? | ? | ConcurTaskTrees; W3C MBUI | Interação humano-computador |
| 33 | `modeltex-fram` | ? | ? | ? | Hollnagel, FRAM | Nicho: segurança |
| 34 | `modeltex-demo` | ? | ? | ? | Dietz, *Enterprise Ontology* | Nicho: ontologia empresarial |
| 35 | `modeltex-e3value` | ? | ? | ? | Gordijn & Akkermans | Nicho: redes de valor |

## Escopo e dependências

- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts é perfil de automata; Petri/CPN estão em um único pacote. GSN deve ser comparado com SACM; ontologias com `modeltex-ontology` e ODM; proveniência com PPMN e `modeltex-provenance`; confiabilidade com RAAML e `modeltex-faulttree`. SACM, ODM e RAAML ainda não têm implementação.
- Mind maps excluídos por informalidade.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso.
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Repositórios preparados, sem implementação

`ModelTeX-odm`, `ModelTeX-raaml`, `ModelTeX-sacm`, `ModelTeX-smm`, `ModelTeX-sysml2` e `ModelTeX-utp2` têm apenas o `README.md` e não estão no catálogo. Ainda sem posição na fila; ver [TODO.md](TODO.md). `ModelTeX-ifml` está na mesma situação e é o item 12.

## Possibilidades futuras em discussão

Ideias anotadas a pedido do autor. Não estão na fila nem no backlog, e não autorizam implementação.

- `modeltex-oohistory` — Notações históricas de orientação a objetos, um perfil por método: Booch, OMT (Rumbaugh), OOSE/Objectory (Jacobson), Coad–Yourdon, Shlaer–Mellor, Martin–Odell e cartões CRC; começar por OMT e Booch. Booch, OMT, Coad e Shlaer são citados nos livros do autor de Análise de Sistemas e de Engenharia de Software (conferido por busca de nomes; falta ver se há diagramas). Datas e referências a conferir.
- Perfil de busca no `modeltex-trees` — Árvores de busca, minimax, poda alfa-beta e A* com custos. Especificar junto com `modeltex-gametree` para não duplicar minimax.
- `modeltex-semnet` — Redes semânticas, *frames* e grafos conceituais de Sowa.
- `modeltex-agents` — Fluxos de LLM, RAG, ferramentas e sistemas multiagente; não se achou notação estável.
- Diagramas de requisitos ainda não explorados (levantados em 2026-12-21; referências de memória, a conferir; falta pesquisar se já há pacotes LaTeX):
  - *Problem Frames* (M. Jackson, 2001): máquina, domínios do mundo e requisito. Seria o primeiro a considerar.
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
- modeltex-uml v1.1.0 — Todos os 14 tipos de diagrama UML 2.5.1 da especificação OMG, estereótipos de Jacobson, UML in Color, estereótipos customizados e leitores XMI em Lua e Python.
- modeltex-vsm v0.1.0 — Mapeamento de Fluxo de Valor Lean (Rother & Shook, Learning to See) — Caixas de Processo e Dados, Estoques, Supermercados, Push/Pull/Kanban, Heijunka, Kaizen e Escada de Tempo.
- modeltex-wardley v0.1.0 — Mapas de Wardley (Simon Wardley / E. Alex Hudson) — Cadeia de Valor × Evolução, Âncoras, Componentes, Build/Buy/Outsource, Inércia, Evolução, Obsoletos e Pipelines sobre OMG DD 1.1.
