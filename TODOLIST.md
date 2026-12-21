# TODOLIST — expansão da família ModelTeX

Backlog de novas linguagens e extensões, 2026-12-20. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## Critérios de prioridade

Ordem lexicográfica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrão de referência ao qual o autor tem acesso; (4) padrão existente sem acesso; (5) artigo ou livro de referência; (6) ferramenta ou página de referência. A precedência de um critério superior não pode ser anulada por critérios inferiores.

A/M/B = potencial alto/médio/baixo de uso, estimado a partir de engenharia de software, computação, IA e game design; não constitui confirmação de uso efetivo. P = referência pública candidata (não comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; — = nenhuma norma formal identificada nesta triagem. Não classificar acesso desconhecido como ausência de acesso. A ordem abaixo é provisória: confirmar livros, disciplinas e acesso às normas, depois reordenar lexicograficamente. Dentro de empates provisórios, considerar escolhas expressas do autor e adequação ao escopo. Referências bibliográficas e versões normativas são pontos de partida, não auditoria de conformidade.

## Em desenvolvimento

## Publicados

- modeltex-argument v0.1.0 — Diagramas de Argumentação (Modelo de Toulmin, Frameworks Abstratos e Bipolares de Dung e Mapas Estruturados de Argumentos).
- modeltex-automata v0.1.0 — autômatos finitos e perfil separado de Statecharts de Harel.
- modeltex-block v0.1.0 — Diagramas de Blocos de Sistemas de Controle (Ogata / Åström & Murray / Simulink: Funções de Transferência, Somadores, Ganhos, Saturação/Relé e Realimentação).
- modeltex-bondgraph v0.1.0 — Bond Graphs para Sistemas Físicos e Mecatrônicos (Paynter; Karnopp et al.: Fontes, R/C/I, Junções 0/1, TF/GY, Meias-Setas e Traços Causais).
- modeltex-cmmn v0.1.0 — OMG CMMN 1.1 (planos de caso, estágios, marcos, sentinelas e itens de arquivo).
- modeltex-devs v0.1.0 — Discrete Event System Specification (DEVS Atômico e Acoplado, Classic & Parallel DEVS, Zeigler et al.).
- modeltex-faulttree v0.1.0 — Análise por Árvore de Falhas (IEC 61025:2006 e NASA FTA: portas AND, OR, PAND, XOR, Votação k/n e Inibição).
- modeltex-grafcet v0.1.0 — GRAFCET (IEC 60848 / Sequential Function Charts: Etapas Iniciais/Normais/Macro, Ações qualificadas, Transições e ramos AND/OR).
- modeltex-hasse v0.1.0 — Diagramas de Hasse para Posets, Reticulados e Álgebras Booleanas (Davey & Priestley, 2002).
- modeltex-opm v0.1.0 — Object-Process Methodology (ISO 19450 / Dov Dori: Objetos, Processos, Estados, Enlaces Estruturais/Procedurais e In-Zooming SD→SD1).
- modeltex-sankey v0.1.0 — Diagramas de Sankey com barras proporcionais, fitas Bézier, verificação de conservação e ramos de perda.
- modeltex-sd v0.1.0 — System Dynamics (CLD e SFD, OASIS XMILE 1.0, Vensim e Stella/iThink).
- modeltex-threat v0.1.0 — Árvores de Ataque–Defesa (OR, AND, SAND, contramedidas) e diagramas STRIDE com fronteiras de confiança.
- modeltex-timing v0.1.0 — Diagramas de temporização digital com relógios, estados 0/1/X/Z, barramentos, medições de setup/hold e setas de disparo.
- modeltex-trace v0.1.0 — Diagramas Espaço-Tempo de Sistemas Distribuídos (Relógios de Lamport, Relógios Vetoriais e cortes consistentes/inconsistentes de Chandy–Lamport).
- modeltex-vsm v0.1.0 — Value Stream Mapping (*Learning to See*, Rother & Shook 1999: Caixas de Processo/Dados, Supermercados, FIFO, Push/Pull/Kanban/Heijunka, Kaizen e Escada de Lead Time).

## Próximo pacote: `modeltex-dimensional`

Escolha expressa do autor (2026-12-21): é o próximo a ser implementado, à frente de todos os itens do backlog. Modelagem dimensional de data warehouses.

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

## Em seguida, após `modeltex-dimensional`

Incluídos por escolha expressa do autor (2026-12-21); vêm antes do backlog priorizado. A ordem entre eles é a do pedido e pode ser alterada. Itens marcados "a conferir" não tiveram a referência verificada na web.

1. `modeltex-gametree` — Árvores de jogo em forma extensiva (nós de decisão e de acaso, conjuntos de informação, payoffs, subjogos). Já existe `istgame` no CTAN (TikZ, LPPL 1.3c, mantido): comparar antes de especificar. Referência a conferir: Kuhn (1953), *Extensive games and the problem of information*.
2. `modeltex-skillatoms` — Cadeias de habilidades (*skill atoms* e *skill chains*). Referência a conferir: Cook, D. (2007), *The Chemistry of Game Design*.
3. `modeltex-mission` — Grafos de missão e *lock and key*. Referências a conferir: Dormans, J. (2010), *Adventures in level design*; Adams, E.; Dormans, J. (2012), *Game Mechanics: Advanced Game Design*. Comparar com `modeltex-machinations` e `modeltex-gameflow`.
4. `modeltex-behaviortree` — Árvores de comportamento (sequência, seletor, paralelo, decoradores, ações e condições), para jogos e robótica. Colledanchise, M.; Ögren, P. (2018), *Behavior Trees in Robotics and AI*, https://doi.org/10.1201/9780429489105 (preprint: https://arxiv.org/abs/1709.00084).
5. `modeltex-markov` — Cadeias de Markov em tempo discreto e contínuo, nascimento e morte, HMM, MDP e POMDP. IEC 61165:2006, *Application of Markov techniques*. A conferir: Norris, *Markov Chains*; Puterman, *Markov Decision Processes*; Rabiner (1989), tutorial de HMM. Comparar com `modeltex-queueing`, `modeltex-bayes` e `modeltex-automata`.
6. `modeltex-ifml` — OMG IFML 1.0 (https://www.omg.org/spec/IFML/1.0): contêineres e componentes de interface, eventos, ações e fluxos de navegação e dados. Primeiro incremento e exemplo de aceitação (busca, seleção e detalhe com parâmetros) no README do repositório `ModelTeX-ifml`, que já existe sem implementação (MT-002 no TODO.md). Inclui um perfil **WebML**, notação em que o IFML se inspirou (Ceri, Brambilla e Fraternali, *The history of WebML*).
7. `modeltex-navigation` — Mapas de site e ligação entre telas, um perfil por notação: fluxo de diálogo (Engenharia de Informação; documentado no CA Gen); diagramas de transição de Wasserman (1985, https://www.researchgate.net/publication/3188749_Extending_State_Transition_Diagrams_for_the_Specification_of_Human-Computer_Interaction); Dialog Flow Notation (Book e Gruhn, a conferir, https://doi.org/10.1007/978-3-540-27834-4_57); OOHDM (Schwabe e Rossi); UWE (Koch, https://www.pst.ifi.lmu.de/~kochn/JWE-final.pdf); mapa do site (Garrett, *Visual Vocabulary*, a conferir); mapa de navegação (Constantine e Lockwood, a conferir).
8. Ampliação do `modeltex-block` (pacote existente) — Blocos no estilo Simulink e Xcos: fontes de sinal, integrador, atraso, multiplexador e demultiplexador, scope e tabela de consulta. Confirmar no `.dtx` o que já existe antes de especificar.
9. `modeltex-gpss` — Simulação de eventos discretos com diagramas de blocos GPSS (referência a conferir). Comparar com `modeltex-devs` e `modeltex-queueing`.
10. Perfil de `modeltex-automata` — Máquinas de estados com fluxo, no estilo Stateflow (referência a conferir). Comparar com o perfil de Statecharts e com `modeltex-flowchart`.

## Backlog priorizado

**Prioridade absoluta definida pelo autor:** implementar primeiro `modeltex-petri`, reunindo redes de Petri tradicionais e Colored Petri Nets (CPN). Esta decisão explícita prevalece sobre a ordenação provisória dos demais candidatos.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 21 | `modeltex-eventtree` | B | M | ? | IEC 62502 | Risk analysis tools; coordinate with RAAML |
| 22 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 23 | `modeltex-bowtie` | B | M | ? | IEC 31010 (risk assessment techniques) | Bowtie tools |
| 24 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |

### Candidatos levantados em 2026-12-21

Triagem por lacuna no catálogo (busca por palavras-chave nos `.dtx`). Uso em livros, uso em aula e acesso ainda não foram avaliados; as referências são pontos de partida e precisam ser confirmadas. Os itens 25–29 são de prioridade alta sugerida; os demais, média.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 25 | `modeltex-usecasemap` | ? | ? | ? | ITU-T Z.151 (parte UCM) | Avaliar como perfil de goals, que cobre GRL |
| 26 | `modeltex-stpa` | ? | ? | ? | Leveson & Thomas, *STPA Handbook* | Estrutura de controle |
| 27 | `modeltex-ishikawa` | ? | ? | ? | Ishikawa; ferramentas da qualidade | Causa e efeito |
| 28 | `modeltex-datastructures` | ? | ? | ? | Cormen et al. | Listas, hash, ponteiros; complementa trees |
| 29 | `modeltex-pipeline` | ? | ? | ? | Hennessy & Patterson | Pipeline e caminho de dados |
| 30 | `modeltex-expressg` | ? | ? | ? | ISO 10303-11 | Comparar com expressg (CTAN) |
| 31 | `modeltex-yang` | ? | ? | ? | RFC 8340 | Árvores de módulos YANG |
| 32 | `modeltex-iec61499` | ? | ? | ? | IEC 61499 | Blocos funcionais distribuídos |
| 33 | `modeltex-kinematic` | ? | ? | ? | ISO 3952 | Diagramas cinemáticos |
| 34 | `modeltex-ffbd` | ? | ? | ? | NASA Systems Engineering Handbook | FFBD e N²; N² talvez em tables |
| 35 | `modeltex-contextmap` | ? | ? | ? | Evans, *Domain-Driven Design* | Comparar com c4 |
| 36 | `modeltex-timedautomata` | ? | ? | ? | Alur & Dill; UPPAAL | Perfil de automata |
| 37 | `modeltex-wardley` | ? | ? | ? | Wardley, *Wardley Maps* | Mapas estratégicos |
| 38 | `modeltex-taskmodels` | ? | ? | ? | ConcurTaskTrees; W3C MBUI | Interação humano-computador |
| 39 | `modeltex-fram` | ? | ? | ? | Hollnagel, FRAM | Nicho: segurança |
| 40 | `modeltex-demo` | ? | ? | ? | Dietz, *Enterprise Ontology* | Nicho: ontologia empresarial |
| 41 | `modeltex-e3value` | ? | ? | ? | Gordijn & Akkermans | Nicho: redes de valor |

## Escopo e dependências

- Seleção expressa do autor: sd, petri (incluindo CPN), machinations, flowchart, sdl, feature, jackson, provenance, c4, threat, vsm, queueing, automata.
- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts pode ser perfil de automata; Petri/CPN constituem um único pacote, com infraestrutura compartilhada. GSN e ontologias devem ser comparados com SACM e ODM; proveniência com PPMN; confiabilidade com RAAML.
- Mind maps excluídos por informalidade. Gameflow e story permanecem candidatos condicionados a uma sintaxe de referência explícita; não presumir padronização.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso (por exemplo, implementar o perfil P/T antes do perfil CPN dentro do mesmo pacote).
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Inventário existente (não duplicar)

ModelTeX, base, uml, bpmn, er, dmn, bmm, essence, spem, ppmn, sdmn, tables, quadrants, dfd, idef, aris, archimate, pertcpm, organogram, cmmn, raaml, odm, utp2, smm, sacm, sysml, sysml2. Inventário baseado na consulta aos repositórios e ao README/TODO da branch main; não certifica completude. `ifml` saiu desta lista em 2026-12-21: o repositório ainda não tem implementação e está na fila acima.
