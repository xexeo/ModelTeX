# TODOLIST â€” expansÃ£o da famÃ­lia ModelTeX

Backlog de novas linguagens e extensÃµes, 2026-12-20. Complementa [TODO.md](TODO.md), que permanece como roteiro dos pacotes existentes.

## CritÃ©rios de prioridade

Ordem lexicogrÃ¡fica, sem soma ponderada: (1) uso nos livros do autor; (2) uso em sala de aula; (3) padrÃ£o de referÃªncia ao qual o autor tem acesso; (4) padrÃ£o existente sem acesso; (5) artigo ou livro de referÃªncia; (6) ferramenta ou pÃ¡gina de referÃªncia. A precedÃªncia de um critÃ©rio superior nÃ£o pode ser anulada por critÃ©rios inferiores.

A/M/B = potencial alto/mÃ©dio/baixo de uso, estimado a partir de engenharia de software, computaÃ§Ã£o, IA e game design; nÃ£o constitui confirmaÃ§Ã£o de uso efetivo. P = referÃªncia pÃºblica candidata (nÃ£o comprova acesso pessoal nem necessariamente norma formal); ? = norma identificada, acesso pessoal desconhecido; â€” = nenhuma norma formal identificada nesta triagem. NÃ£o classificar acesso desconhecido como ausÃªncia de acesso. A ordem abaixo Ã© provisÃ³ria: confirmar livros, disciplinas e acesso Ã s normas, depois reordenar lexicograficamente. Dentro de empates provisÃ³rios, considerar escolhas expressas do autor e adequaÃ§Ã£o ao escopo. ReferÃªncias bibliogrÃ¡ficas e versÃµes normativas sÃ£o pontos de partida, nÃ£o auditoria de conformidade.

## Backlog priorizado

**Prioridade absoluta definida pelo autor:** implementar primeiro `modeltex-petri`, reunindo redes de Petri tradicionais e Colored Petri Nets (CPN). Esta decisÃ£o explÃ­cita prevalece sobre a ordenaÃ§Ã£o provisÃ³ria dos demais candidatos.

| Ordem | Pacote candidato | Livros | Aula | Acesso | ReferÃªncia primÃ¡ria | Ferramenta / observaÃ§Ã£o |
|---:|---|:---:|:---:|:---:|---|---|
| 1 | `modeltex-petri` (P/T + CPN) | A | A | ? | ISO/IEC 15909; Murata (1989); Jensen & Kristensen (2009) | CPN Tools; PNML; pacote Ãºnico com perfis P/T e Colored Petri Nets |
| 2 | `modeltex-sd` | A | A | P | OASIS XMILE 1.0 (open; primarily stock-flow interchange) | Vensim; Stella/iThink |
| 3 | `modeltex-c4` | A | A | P | C4 model public specification/guidance (not a formal standard) | c4model.com |
| 4 | `modeltex-flowchart` | A | A | ? | ISO 5807 | ISO catalogue; full text access unconfirmed |
| 5 | `modeltex-nassi` | A | A | ? | DIN 66261; Nassi & Shneiderman (1973) | Structorizer |
| 6 | `modeltex-grammar` | A | A | ? | ISO/IEC 14977 (EBNF, not graphical notation); Wirth, What Can We Do About the Unnecessary Diversity of Notation for Syntactic Definitions? (1977) | SQLite syntax diagrams |
| 7 | `modeltex-machinations` | A | A | â€” | Dormans, Engineering Emergence (2010); Machinations documentation | machinations.io |
| 8 | `modeltex-automata` | A | A | â€” | Hopcroft, Motwani & Ullman, Introduction to Automata Theory, Languages, and Computation | JFLAP; include Harel statecharts as distinct profile |
| 9 | `modeltex-feature` | A | A | â€” | Kang et al., Feature-Oriented Domain Analysis (1990) | FeatureIDE |
| 10 | `modeltex-jackson` | A | A | â€” | Jackson, Principles of Program Design (1975) | JSP diagrams in reference book |
| 11 | `modeltex-threat` | A | A | â€” | Schneier, Attack Trees (1999); STRIDE guidance | OWASP Threat Dragon; distinguish DFD-based models and attack trees |
| 12 | `modeltex-provenance` | A | M | P | W3C PROV-DM and PROV-N (open; graphical conventions need separate definition) | W3C PROV examples; coordinate with PPMN |
| 13 | `modeltex-sdl` | M | A | P | ITU-T Z.100 series (public availability to confirm by edition) | SDL tools; SDL/GR |
| 14 | `modeltex-msc` | M | A | P | ITU-T Z.120 (public availability to confirm by edition) | MSC tools; coordinate with SDL and UML |
| 15 | `modeltex-bayes` | M | A | â€” | Koller & Friedman, Probabilistic Graphical Models (2009) | Graphviz; distinguish factor graphs and plate notation |
| 16 | `modeltex-queueing` | M | A | â€” | Kleinrock, Queueing Systems (1975â€“1976) | queueing network textbook examples |
| 17 | `modeltex-gameflow` | M | A | â€” | No dominant diagram standard identified; define scope | Game design progression maps |
| 18 | `modeltex-story` | M | A | â€” | Interactive narrative literature; no dominant diagram standard identified | Twine |
| 19 | `modeltex-argument` | M | A | â€” | Toulmin, The Uses of Argument (1958); Dung (1995) | Argdown; coordinate with SACM |
| 20 | `modeltex-trace` | M | A | â€” | Lamport, Time, Clocks, and the Ordering of Events in a Distributed System (1978) | Space-time diagrams in distributed systems literature |
| 21 | `modeltex-trees` | M | A | â€” | Cormen et al., Introduction to Algorithms | forest; distinguish semantic API |
| 22 | `modeltex-decision` | M | A | â€” | Raiffa, Decision Analysis (1968) | Decision analysis tools; distinguish DMN |
| 23 | `modeltex-goals` | M | M | P | ITU-T Z.151 (GRL); iStar 2.0 guide; KAOS literature | jUCMNav; separate profiles |
| 24 | `modeltex-ontology` | M | M | P | W3C OWL 2 (open, not graphical); VOWL specification | WebVOWL; coordinate with ODM |
| 25 | `modeltex-opm` | M | M | ? | ISO 19450; Dori, Object-Process Methodology (2002) | OPCloud |
| 26 | `modeltex-vsm` | M | M | â€” | Rother & Shook, Learning to See (1999) | Lean Enterprise Institute |
| 27 | `modeltex-devs` | M | M | â€” | Zeigler et al., Theory of Modeling and Simulation | DEVS tools |
| 28 | `modeltex-concept` | M | M | â€” | Novak & Gowin, Learning How to Learn (1984) | CmapTools |
| 29 | `modeltex-faulttree` | B | M | ? | IEC 61025 | Coordinate with RAAML; prefer extension if sufficient |
| 30 | `modeltex-eventtree` | B | M | ? | IEC 62502 | Risk analysis tools; coordinate with RAAML |
| 31 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 32 | `modeltex-bowtie` | B | M | ? | IEC 31010 (risk assessment techniques) | Bowtie tools |
| 33 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |
| 34 | `modeltex-grafcet` | B | M | ? | IEC 60848; IEC 61131-3 (SFC distinct) | Automation tools |
| 35 | `modeltex-hasse` | B | M | â€” | Davey & Priestley, Introduction to Lattices and Order | SageMath |
| 36 | `modeltex-block` | B | M | â€” | Ogata, Modern Control Engineering | Simulink |
| 37 | `modeltex-bondgraph` | B | B | â€” | Karnopp, Margolis & Rosenberg, System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems | 20-sim |
| 38 | `modeltex-timing` | B | B | â€” | Digital design textbooks; protocol-specific standards | tikz-timing; WaveDrom |
| 39 | `modeltex-sankey` | B | B | â€” | Sankey diagram literature; no single normative notation assumed | SankeyMATIC |
| 40 | `modeltex-ssm` | B | B | â€” | Checkland, Systems Thinking, Systems Practice (1981) | Conceptual activity models only; rich pictures excluded as informal |

## Escopo e dependÃªncias

- SeleÃ§Ã£o expressa do autor: sd, petri (incluindo CPN), machinations, flowchart, sdl, feature, jackson, provenance, c4, threat, vsm, queueing, automata.
- NÃ£o criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversaÃ§Ã£o a BPMN; Harel Statecharts pode ser perfil de automata; Petri/CPN constituem um Ãºnico pacote, com infraestrutura compartilhada. GSN e ontologias devem ser comparados com SACM e ODM; proveniÃªncia com PPMN; confiabilidade com RAAML.
- Mind maps excluÃ­dos por informalidade. Gameflow e story permanecem candidatos condicionados a uma sintaxe de referÃªncia explÃ­cita; nÃ£o presumir padronizaÃ§Ã£o.
- DependÃªncias tÃ©cnicas podem determinar ordem de implementaÃ§Ã£o diferente da prioridade de uso (por exemplo, implementar o perfil P/T antes do perfil CPN dentro do mesmo pacote).
- Antes de iniciar cada pacote: confirmar referÃªncia e acesso, delimitar sintaxe grÃ¡fica, inventariar elementos e relaÃ§Ãµes, verificar sobreposiÃ§Ã£o e preparar exemplos mÃ­nimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integraÃ§Ã£o com ModelTeX-base e documentaÃ§Ã£o conforme o README da famÃ­lia.
- Nenhum candidato nesta lista implica autorizaÃ§Ã£o para criar repositÃ³rios ou iniciar implementaÃ§Ã£o.

## InventÃ¡rio existente (nÃ£o duplicar)

ModelTeX, base, uml, bpmn, er, dmn, bmm, essence, spem, ppmn, sdmn, tables, quadrants, dfd, idef, aris, archimate, pertcpm, organogram, cmmn, ifml, raaml, odm, utp2, smm, sacm, sysml, sysml2. InventÃ¡rio baseado na consulta aos repositÃ³rios e ao README/TODO da branch main; nÃ£o certifica completude.
