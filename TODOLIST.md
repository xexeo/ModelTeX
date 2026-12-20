# TODOLIST — expansão da família ModelTeX

Backlog de novas linguagens e extensões, 2026-12-20. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## Critérios de prioridade

Ordem lexicográfica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrão de referência ao qual o autor tem acesso; (4) padrão existente sem acesso; (5) artigo ou livro de referência; (6) ferramenta ou página de referência. A precedência de um critério superior não pode ser anulada por critérios inferiores.

A/M/B = potencial alto/médio/baixo de uso, estimado a partir de engenharia de software, computação, IA e game design; não constitui confirmação de uso efetivo. P = referência pública candidata (não comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; — = nenhuma norma formal identificada nesta triagem. Não classificar acesso desconhecido como ausência de acesso. A ordem abaixo é provisória: confirmar livros, disciplinas e acesso às normas, depois reordenar lexicograficamente. Dentro de empates provisórios, considerar escolhas expressas do autor e adequação ao escopo. Referências bibliográficas e versões normativas são pontos de partida, não auditoria de conformidade.

## Em desenvolvimento

- modeltex-cmmn — prioridade solicitada antes de modeltex-automata. Primeiro incremento da notação OMG CMMN 1.1.
- modeltex-sd — System Dynamics (ciclos causais e estoques e fluxos), com referência ao OASIS XMILE 1.0 e às convenções de Vensim e Stella/iThink.

## Publicados

- modeltex-automata v0.1.0 — autômatos finitos e perfil separado de Statecharts de Harel.

## Backlog priorizado

**Prioridade absoluta definida pelo autor:** implementar primeiro `modeltex-petri`, reunindo redes de Petri tradicionais e Colored Petri Nets (CPN). Esta decisão explícita prevalece sobre a ordenação provisória dos demais candidatos.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 1 | `modeltex-kg` | A | A | P | W3C RDF 1.1 / RDF-star; Hogan et al., Knowledge Graphs (2021); ISO/IEC 39075 (GQL) / Neo4j Arrows | Two profiles: W3C RDF (IRI ovals, literal boxes, blank nodes) and Labeled Property Graphs (circles with `:Label` and `{k:v}` properties); distinct from `modeltex-ontology` (OWL/VOWL) |
| 6 | `modeltex-trees` | M | A | — | Cormen et al., Introduction to Algorithms | forest; distinguish semantic API |
| 7 | `modeltex-ontology` | M | M | P | W3C OWL 2 (open, not graphical); VOWL specification | WebVOWL; coordinate with ODM |
| 8 | `modeltex-ssm` | B | B | — | Checkland, Systems Thinking, Systems Practice (1981) | Conceptual activity models only; rich pictures excluded as informal |
| 9 | `modeltex-jackson` *(v0.2.0)* | A | A | — | Jackson, Principles of Program Design (1975); Jackson, System Development (1983); UWaterloo CS446 | Completeness expansion: JSP backtracking (`posit`/`quit`/`admit`), conditions, SND & program inversion + JSD ESD, SSD (data streams, state vectors, `||` multiplicity, rough merges) and SID (scheduler, inverted processes, SV databases, buffers) |
| 10 | `modeltex-structurechart` | A | A | — | Stevens, Myers & Constantine, Structured Design (IBM Systems Journal, 1974); Yourdon & Constantine, Structured Design (1979) | Constantine & Yourdon Structure Charts: modules, predefined/library modules (sidebars), call arrows, data couples (hollow circle), control couples/flags (filled circle), conditional diamonds, and loop arcs |
| 11 | `modeltex-threat` | A | A | — | Schneier, Attack Trees (1999); STRIDE guidance | OWASP Threat Dragon; distinguish DFD-based models and attack trees |
| 10 | `modeltex-ovm` | A | A | — | Pohl, Böckle & van der Linden, Software Product Line Engineering (2005); ISO/IEC 26550 | Orthogonal Variability Models (Variation Points, Variants, constraints); complements `modeltex-feature` |
| 11 | `modeltex-sdl` | M | A | P | ITU-T Z.100 series (public availability to confirm by edition) | SDL tools; SDL/GR |
| 12 | `modeltex-msc` | M | A | P | ITU-T Z.120 (public availability to confirm by edition) | MSC tools; coordinate with SDL and UML |
| 13 | `modeltex-bayes` | M | A | — | Koller & Friedman, Probabilistic Graphical Models (2009) | Graphviz; distinguish factor graphs and plate notation |
| 14 | `modeltex-queueing` | M | A | — | Kleinrock, Queueing Systems (1975–1976) | queueing network textbook examples |
| 15 | `modeltex-argument` | M | A | — | Toulmin, The Uses of Argument (1958); Dung (1995) | Argdown; coordinate with SACM |
| 16 | `modeltex-trace` | M | A | — | Lamport, Time, Clocks, and the Ordering of Events in a Distributed System (1978) | Space-time diagrams in distributed systems literature |
| 17 | `modeltex-opm` | M | M | ? | ISO 19450; Dori, Object-Process Methodology (2002) | OPCloud |
| 18 | `modeltex-vsm` | M | M | — | Rother & Shook, Learning to See (1999) | Lean Enterprise Institute |
| 19 | `modeltex-devs` | M | M | — | Zeigler et al., Theory of Modeling and Simulation | DEVS tools |
| 20 | `modeltex-faulttree` | B | M | ? | IEC 61025 | Coordinate with RAAML; prefer extension if sufficient |
| 21 | `modeltex-eventtree` | B | M | ? | IEC 62502 | Risk analysis tools; coordinate with RAAML |
| 22 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 23 | `modeltex-bowtie` | B | M | ? | IEC 31010 (risk assessment techniques) | Bowtie tools |
| 24 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |
| 25 | `modeltex-grafcet` | B | M | ? | IEC 60848; IEC 61131-3 (SFC distinct) | Automation tools |
| 26 | `modeltex-hasse` | B | M | — | Davey & Priestley, Introduction to Lattices and Order | SageMath |
| 27 | `modeltex-block` | B | M | — | Ogata, Modern Control Engineering | Simulink |
| 28 | `modeltex-bondgraph` | B | B | — | Karnopp, Margolis & Rosenberg, System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems | 20-sim |
| 29 | `modeltex-timing` | B | B | — | Digital design textbooks; protocol-specific standards | tikz-timing; WaveDrom |
| 30 | `modeltex-sankey` | B | B | — | Sankey diagram literature; no single normative notation assumed | SankeyMATIC |

## Escopo e dependências

- Seleção expressa do autor: sd, petri (incluindo CPN), machinations, flowchart, sdl, feature, jackson, provenance, c4, threat, vsm, queueing, automata.
- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts pode ser perfil de automata; Petri/CPN constituem um único pacote, com infraestrutura compartilhada. GSN e ontologias devem ser comparados com SACM e ODM; proveniência com PPMN; confiabilidade com RAAML.
- Mind maps excluídos por informalidade. Gameflow e story permanecem candidatos condicionados a uma sintaxe de referência explícita; não presumir padronização.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso (por exemplo, implementar o perfil P/T antes do perfil CPN dentro do mesmo pacote).
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Inventário existente (não duplicar)

ModelTeX, base, uml, bpmn, er, dmn, bmm, essence, spem, ppmn, sdmn, tables, quadrants, dfd, idef, aris, archimate, pertcpm, organogram, cmmn, ifml, raaml, odm, utp2, smm, sacm, sysml, sysml2. Inventário baseado na consulta aos repositórios e ao README/TODO da branch main; não certifica completude.
