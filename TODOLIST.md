# TODOLIST — expansão da família ModelTeX

Backlog de novas linguagens e extensões, 2026-12-20. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## Critérios de prioridade

Ordem lexicográfica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrão de referência ao qual o autor tem acesso; (4) padrão existente sem acesso; (5) artigo ou livro de referência; (6) ferramenta ou página de referência. A precedência de um critério superior não pode ser anulada por critérios inferiores.

A/M/B = potencial alto/médio/baixo de uso, estimado a partir de engenharia de software, computação, IA e game design; não constitui confirmação de uso efetivo. P = referência pública candidata (não comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; — = nenhuma norma formal identificada nesta triagem. Não classificar acesso desconhecido como ausência de acesso. A ordem abaixo é provisória: confirmar livros, disciplinas e acesso às normas, depois reordenar lexicograficamente. Dentro de empates provisórios, considerar escolhas expressas do autor e adequação ao escopo. Referências bibliográficas e versões normativas são pontos de partida, não auditoria de conformidade.

## Backlog priorizado

**Prioridade absoluta definida pelo autor:** implementar primeiro `modeltex-petri`, reunindo redes de Petri tradicionais e Colored Petri Nets (CPN). Esta decisão explícita prevalece sobre a ordenação provisória dos demais candidatos.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 1 | `modeltex-petri` (P/T + CPN) | A | A | ? | ISO/IEC 15909; Murata (1989); Jensen & Kristensen (2009) | CPN Tools; PNML; pacote único com perfis P/T e Colored Petri Nets |
| 2 | `modeltex-sd` | A | A | P | OASIS XMILE 1.0 (open; primarily stock-flow interchange) | Vensim; Stella/iThink |
| 3 | `modeltex-c4` | A | A | P | C4 model public specification/guidance (not a formal standard) | c4model.com |
| 4 | `modeltex-flowchart` | A | A | ? | ISO 5807 | ISO catalogue; full text access unconfirmed |
| 5 | `modeltex-nassi` | A | A | ? | DIN 66261; Nassi & Shneiderman (1973) | Structorizer |
| 6 | `modeltex-grammar` | A | A | ? | ISO/IEC 14977 (EBNF, not graphical notation); Wirth, What Can We Do About the Unnecessary Diversity of Notation for Syntactic Definitions? (1977) | SQLite syntax diagrams |
| 7 | `modeltex-machinations` | A | A | — | Dormans, Engineering Emergence (2010); Machinations documentation | machinations.io |
| 8 | `modeltex-automata` | A | A | — | Hopcroft, Motwani & Ullman, Introduction to Automata Theory, Languages, and Computation | JFLAP; include Harel statecharts as distinct profile |
| 9 | `modeltex-feature` | A | A | — | Kang et al., Feature-Oriented Domain Analysis (1990) | FeatureIDE |
| 10 | `modeltex-jackson` | A | A | — | Jackson, Principles of Program Design (1975) | JSP diagrams in reference book |
| 11 | `modeltex-threat` | A | A | — | Schneier, Attack Trees (1999); STRIDE guidance | OWASP Threat Dragon; distinguish DFD-based models and attack trees |
| 12 | `modeltex-provenance` | A | M | P | W3C PROV-DM and PROV-N (open; graphical conventions need separate definition) | W3C PROV examples; coordinate with PPMN |
| 13 | `modeltex-sdl` | M | A | P | ITU-T Z.100 series (public availability to confirm by edition) | SDL tools; SDL/GR |
| 14 | `modeltex-msc` | M | A | P | ITU-T Z.120 (public availability to confirm by edition) | MSC tools; coordinate with SDL and UML |
| 15 | `modeltex-bayes` | M | A | — | Koller & Friedman, Probabilistic Graphical Models (2009) | Graphviz; distinguish factor graphs and plate notation |
| 16 | `modeltex-queueing` | M | A | — | Kleinrock, Queueing Systems (1975–1976) | queueing network textbook examples |
| 17 | `modeltex-gameflow` | M | A | — | No dominant diagram standard identified; define scope | Game design progression maps |
| 18 | `modeltex-story` | M | A | — | Interactive narrative literature; no dominant diagram standard identified | Twine |
| 19 | `modeltex-argument` | M | A | — | Toulmin, The Uses of Argument (1958); Dung (1995) | Argdown; coordinate with SACM |
| 20 | `modeltex-trace` | M | A | — | Lamport, Time, Clocks, and the Ordering of Events in a Distributed System (1978) | Space-time diagrams in distributed systems literature |
| 21 | `modeltex-trees` | M | A | — | Cormen et al., Introduction to Algorithms | forest; distinguish semantic API |
| 22 | `modeltex-decision` | M | A | — | Raiffa, Decision Analysis (1968) | Decision analysis tools; distinguish DMN |
| 23 | `modeltex-goals` | M | M | P | ITU-T Z.151 (GRL); iStar 2.0 guide; KAOS literature | jUCMNav; separate profiles |
| 24 | `modeltex-ontology` | M | M | P | W3C OWL 2 (open, not graphical); VOWL specification | WebVOWL; coordinate with ODM |
| 25 | `modeltex-opm` | M | M | ? | ISO 19450; Dori, Object-Process Methodology (2002) | OPCloud |
| 26 | `modeltex-vsm` | M | M | — | Rother & Shook, Learning to See (1999) | Lean Enterprise Institute |
| 27 | `modeltex-devs` | M | M | — | Zeigler et al., Theory of Modeling and Simulation | DEVS tools |
| 28 | `modeltex-concept` | M | M | — | Novak & Gowin, Learning How to Learn (1984) | CmapTools |
| 29 | `modeltex-faulttree` | B | M | ? | IEC 61025 | Coordinate with RAAML; prefer extension if sufficient |
| 30 | `modeltex-eventtree` | B | M | ? | IEC 62502 | Risk analysis tools; coordinate with RAAML |
| 31 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 32 | `modeltex-bowtie` | B | M | ? | IEC 31010 (risk assessment techniques) | Bowtie tools |
| 33 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |
| 34 | `modeltex-grafcet` | B | M | ? | IEC 60848; IEC 61131-3 (SFC distinct) | Automation tools |
| 35 | `modeltex-hasse` | B | M | — | Davey & Priestley, Introduction to Lattices and Order | SageMath |
| 36 | `modeltex-block` | B | M | — | Ogata, Modern Control Engineering | Simulink |
| 37 | `modeltex-bondgraph` | B | B | — | Karnopp, Margolis & Rosenberg, System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems | 20-sim |
| 38 | `modeltex-timing` | B | B | — | Digital design textbooks; protocol-specific standards | tikz-timing; WaveDrom |
| 39 | `modeltex-sankey` | B | B | — | Sankey diagram literature; no single normative notation assumed | SankeyMATIC |
| 40 | `modeltex-ssm` | B | B | — | Checkland, Systems Thinking, Systems Practice (1981) | Conceptual activity models only; rich pictures excluded as informal |

## Escopo e dependências

- Seleção expressa do autor: sd, petri (incluindo CPN), machinations, flowchart, sdl, feature, jackson, provenance, c4, threat, vsm, queueing, automata.
- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts pode ser perfil de automata; Petri/CPN constituem um único pacote, com infraestrutura compartilhada. GSN e ontologias devem ser comparados com SACM e ODM; proveniência com PPMN; confiabilidade com RAAML.
- Mind maps excluídos por informalidade. Gameflow e story permanecem candidatos condicionados a uma sintaxe de referência explícita; não presumir padronização.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso (por exemplo, implementar o perfil P/T antes do perfil CPN dentro do mesmo pacote).
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Inventário existente (não duplicar)

ModelTeX, base, uml, bpmn, er, dmn, bmm, essence, spem, ppmn, sdmn, tables, quadrants, dfd, idef, aris, archimate, pertcpm, organogram, cmmn, ifml, raaml, odm, utp2, smm, sacm, sysml, sysml2. Inventário baseado na consulta aos repositórios e ao README/TODO da branch main; não certifica completude.
