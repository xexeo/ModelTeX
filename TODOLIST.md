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

## Backlog priorizado

**Prioridade absoluta definida pelo autor:** implementar primeiro `modeltex-petri`, reunindo redes de Petri tradicionais e Colored Petri Nets (CPN). Esta decisão explícita prevalece sobre a ordenação provisória dos demais candidatos.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 21 | `modeltex-eventtree` | B | M | ? | IEC 62502 | Risk analysis tools; coordinate with RAAML |
| 22 | `modeltex-rbd` | B | M | ? | IEC 61078 | Reliability tools; coordinate with RAAML |
| 23 | `modeltex-bowtie` | B | M | ? | IEC 31010 (risk assessment techniques) | Bowtie tools |
| 24 | `modeltex-aadl` | B | M | ? | SAE AS5506 series | OSATE |

### Candidatos levantados em 2026-12-21

Triagem por lacuna no catálogo (busca por palavras-chave nos `.dtx`). Uso em livros, uso em aula e acesso ainda não foram avaliados; as referências são pontos de partida e precisam ser confirmadas. Os itens 25–30 são de prioridade alta sugerida; os demais, média.

| Ordem | Pacote candidato | Livros | Aula | Acesso | Referência primária | Ferramenta / observação |
|---:|---|:---:|:---:|:---:|---|---|
| 25 | `modeltex-usecasemap` | ? | ? | ? | ITU-T Z.151 (parte UCM) | Avaliar como perfil de goals, que cobre GRL |
| 26 | `modeltex-stpa` | ? | ? | ? | Leveson & Thomas, *STPA Handbook* | Estrutura de controle |
| 27 | `modeltex-ishikawa` | ? | ? | ? | Ishikawa; ferramentas da qualidade | Causa e efeito |
| 28 | `modeltex-dimensional` | ? | ? | ? | Kimball; DFM (Golfarelli & Rizzi) | Modelagem de data warehouse |
| 29 | `modeltex-datastructures` | ? | ? | ? | Cormen et al. | Listas, hash, ponteiros; complementa trees |
| 30 | `modeltex-pipeline` | ? | ? | ? | Hennessy & Patterson | Pipeline e caminho de dados |
| 31 | `modeltex-expressg` | ? | ? | ? | ISO 10303-11 | Comparar com expressg (CTAN) |
| 32 | `modeltex-yang` | ? | ? | ? | RFC 8340 | Árvores de módulos YANG |
| 33 | `modeltex-iec61499` | ? | ? | ? | IEC 61499 | Blocos funcionais distribuídos |
| 34 | `modeltex-kinematic` | ? | ? | ? | ISO 3952 | Diagramas cinemáticos |
| 35 | `modeltex-ffbd` | ? | ? | ? | NASA Systems Engineering Handbook | FFBD e N²; N² talvez em tables |
| 36 | `modeltex-contextmap` | ? | ? | ? | Evans, *Domain-Driven Design* | Comparar com c4 |
| 37 | `modeltex-timedautomata` | ? | ? | ? | Alur & Dill; UPPAAL | Perfil de automata |
| 38 | `modeltex-wardley` | ? | ? | ? | Wardley, *Wardley Maps* | Mapas estratégicos |
| 39 | `modeltex-taskmodels` | ? | ? | ? | ConcurTaskTrees; W3C MBUI | Interação humano-computador |
| 40 | `modeltex-fram` | ? | ? | ? | Hollnagel, FRAM | Nicho: segurança |
| 41 | `modeltex-demo` | ? | ? | ? | Dietz, *Enterprise Ontology* | Nicho: ontologia empresarial |
| 42 | `modeltex-e3value` | ? | ? | ? | Gordijn & Akkermans | Nicho: redes de valor |

## Escopo e dependências

- Seleção expressa do autor: sd, petri (incluindo CPN), machinations, flowchart, sdl, feature, jackson, provenance, c4, threat, vsm, queueing, automata.
- Não criar duplicatas de pacotes existentes: EPC/eEPC pertence a ARIS; coreografia e conversação a BPMN; Harel Statecharts pode ser perfil de automata; Petri/CPN constituem um único pacote, com infraestrutura compartilhada. GSN e ontologias devem ser comparados com SACM e ODM; proveniência com PPMN; confiabilidade com RAAML.
- Mind maps excluídos por informalidade. Gameflow e story permanecem candidatos condicionados a uma sintaxe de referência explícita; não presumir padronização.
- Dependências técnicas podem determinar ordem de implementação diferente da prioridade de uso (por exemplo, implementar o perfil P/T antes do perfil CPN dentro do mesmo pacote).
- Antes de iniciar cada pacote: confirmar referência e acesso, delimitar sintaxe gráfica, inventariar elementos e relações, verificar sobreposição e preparar exemplos mínimos e complexos. Manter compatibilidade pdfLaTeX/LuaLaTeX, integração com ModelTeX-base e documentação conforme o README da família.
- Nenhum candidato nesta lista implica autorização para criar repositórios ou iniciar implementação.

## Inventário existente (não duplicar)

ModelTeX, base, uml, bpmn, er, dmn, bmm, essence, spem, ppmn, sdmn, tables, quadrants, dfd, idef, aris, archimate, pertcpm, organogram, cmmn, ifml, raaml, odm, utp2, smm, sacm, sysml, sysml2. Inventário baseado na consulta aos repositórios e ao README/TODO da branch main; não certifica completude.
