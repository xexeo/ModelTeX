![ModelTeX logo](logo.svg)

# ModelTeX

A family of open-source LaTeX/TikZ packages for software engineering, business process, enterprise architecture, and project management diagrams.

- **Website (EN):** https://xexeo.github.io/ModelTeX/
- **Website (PT-BR):** https://xexeo.github.io/ModelTeX/pt/

[Roteiro técnico da família](TODO.md) · [Plano dos diagramas UML](uml/PLANO.md)

## Overview

**ModelTeX** brings together modular LaTeX/TikZ packages for authoring technical modeling diagrams directly inside the source of papers, books, theses, and slides. Every package follows three design principles:

1. **Two integrated languages:** a concise modeling syntax written in reading order, built on a modular TikZ layer of styles and macros for full visual control.
2. **Shared core (`ModelTeX-base`):** proportional figure inclusion (`\diagram`, `\diagramfit`), straight, curved, and orthogonal routing, and consistent arrow-label placement (`label pos`, `label at`, `label align`, `label rotate`).
3. **Literate source and open licensing:** each package builds from a single `.dtx` file (code, manual, and examples), runs on both pdfLaTeX and LuaLaTeX, and releases under **LPPL 1.3c**.

## Packages in the Family

The catalog currently lists 61 packages.

[Coverage and validation of SPEM, PPMN and SDMN](COBERTURA-OMG.md)

| Package | Focus | Status | Website |
| --- | --- | --- | --- |
| **ModelTeX-archimate** | Complete Open Group ArchiMate 3.2 enterprise architecture diagrams: all 60 elements across 7 layers, corner notation icons, 3D nodes & plateaus, automatic layer bands, and 11 normative relationships. | v1.0.0 · Complete | https://xexeo.github.io/ModelTeX-archimate/ |
| **ModelTeX-argument** | Argumentation Diagrams — Toulmin's Model of Argument, Dung's Abstract & Bipolar Argumentation Frameworks, and Structured Argument Maps on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-argument/ |
| **ModelTeX-aris** | ARIS diagrams for LaTeX/TikZ: Event-driven Process Chains (EPC, eEPC), Function Allocation Diagrams (FAD), Value Chains, ARIS House, and Org Chart views. | v0.6.0 · Released | https://xexeo.github.io/ModelTeX-aris/ |
| **ModelTeX-automata** | Finite automata and Harel Statecharts in LaTeX/TikZ, with separate profiles. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-automata/ |
| **ModelTeX-base** | Shared foundation for the ModelTeX suite: smart figure sizing (\diagram, \diagramfit), base nodes/links, straight/curved/orthogonal routes and universal arrow-label keys. | v0.6.1 · Core Library | https://xexeo.github.io/ModelTeX-base/ |
| **ModelTeX-bayes** | Probabilistic Graphical Models — Bayesian Networks (DAGs), Markov Random Fields, Factor Graphs, and Nested Plate Notation on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-bayes/ |
| **ModelTeX-block** | Control Systems Block Diagrams (Ogata / Åström & Murray / Simulink) — Transfer Functions, Summing Junctions, Gains, Nonlinear blocks, and Feedback Loops, plus simulation blocks, on OMG DD 1.1. | v0.2.0 · Released | https://xexeo.github.io/ModelTeX-block/ |
| **ModelTeX-bmm** | OMG BMM 1.3 Business Motivation Model diagrams: ends (vision, goals, objectives), means (mission, strategies, tactics), influencers, assessments, and labelled links. | v0.3.1 · Released | https://xexeo.github.io/ModelTeX-bmm/ |
| **ModelTeX-bondgraph** | Bond Graphs for Multi-Domain Physical & Mechatronic Systems (Paynter; Karnopp et al.) — Sources, R/C/I, 0/1 Junctions, TF/GY, Half-Arrow Bonds, and Causal Strokes. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-bondgraph/ |
| **ModelTeX-bowtie** | Bowtie Risk Analysis Diagrams (IEC 31010 / CCPS & Energy Institute) — Hazard, Top Event, Threats, Prevention & Mitigation Barriers, Consequences, Degradation Factors & Controls on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-bowtie/ |
| **ModelTeX-bpmn** | OMG BPMN 2.0 process and collaboration diagrams in LaTeX/TikZ, with swimlanes, pools, gateways, boundary events, LuaLaTeX .bpmn/.bpm import and Python converter. | Stable · BPMN 2.0 | https://xexeo.github.io/ModelTeX-bpmn/ |
| **ModelTeX-c4** | C4 software architecture diagrams (System Context, Containers, Components, Dynamic, and Deployment) in LaTeX/TikZ on modeltex-base OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-c4/ |
| **ModelTeX-cloud** | Network Topology & Cloud Architecture diagrams with 5 profiles (Card, AWS Architecture Icons, Google Cloud Product Cards, Microsoft Azure, Cisco Spine–Leaf), numbered flow steps, interface ports, and nested VPC/VNet/Subnet zones on OMG DD 1.1. | v0.2.0 · Released | https://xexeo.github.io/ModelTeX-cloud/ |
| **ModelTeX-cmmn** | OMG CMMN 1.1 case management diagrams with stages, milestones and criteria. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-cmmn/ |
| **ModelTeX-concept** | Novak & Gowin (1984) / CmapTools Concept Maps with focus questions, hierarchical concepts, propositional linking phrases, and cross-links on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-concept/ |
| **ModelTeX-decision** | Decision Analysis diagrams — Raiffa Decision Trees and Howard–Matheson Influence Diagrams — with probabilities, payoffs, and pruned branches on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-decision/ |
| **ModelTeX-devs** | Discrete Event System Specification (Classic & Parallel DEVS, Zeigler et al.) — Atomic state-transition diagrams and Coupled block-and-port diagrams on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-devs/ |
| **ModelTeX-dfd** | Data Flow Diagrams (DFD) supporting Yourdon/DeMarco, Ward–Mellor, Gane & Sarson, and SSADM v4 notations, with hierarchical numbering and DeMarco data dictionaries. | v1.0.0 · Complete | https://xexeo.github.io/ModelTeX-dfd/ |
| **ModelTeX-digital** | Digital Logic Design & Boolean Synthesis (IEEE Std 91 / IEC 60617): auto-generated truth tables, 2--4 variable Karnaugh maps with wrap-around loops, Quine--McCluskey charts, ANSI/IEC gates, flip-flops, pin-configurable chips (`\LogicChip`), and ROBDDs. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-digital/ |
| **ModelTeX-dimensional** | Dimensional modeling for data warehouses, with star, snowflake, and fact constellation schemas, DFM, BEAM*, Kimball bus matrices, OLAP cubes, and bridge tables. | v0.2.2 · Released | https://xexeo.github.io/ModelTeX-dimensional/ |
| **ModelTeX-dmn** | OMG DMN 1.6 Decision Requirements Diagrams (DRD), typed dependencies (information, knowledge, authority), and presentation decision tables on modeltex-table-basic. | v0.3.1 · Released | https://xexeo.github.io/ModelTeX-dmn/ |
| **ModelTeX-dsm** | Declarative Design Structure Matrices (DSM — Steward / Browning, IR & IC conventions, weighted marks, clusters) and Lano N² interface charts on modeltex-table-basic. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-dsm/ |
| **ModelTeX-er** | Entity-relationship diagrams in Chen, crow's foot (Information Engineering), UML, and IDEF1X notations from a single description, with custom TikZ cardinality arrow tips. | v0.3.0 · Released | https://xexeo.github.io/ModelTeX-er/ |
| **ModelTeX-essence** | OMG Essence 1.2 (SEMAT) diagrams and printable state cards: alphas, state graphs, work products, activities, competencies, and practices in LaTeX/TikZ. | v0.3.0 · Released | https://xexeo.github.io/ModelTeX-essence/ |
| **ModelTeX-eventstorming** | Event Storming Diagrams (Alberto Brandolini / DDD) — Domain & Pivotal Events, Commands, Actors, Aggregates, Policies, Read Models, External Systems, Hotspots, Bounded Contexts, and Timelines on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-eventstorming/ |
| **ModelTeX-eventtree** | Event Tree Analysis (IEC 62502): initiating event, barriers, sequences, conditional probabilities and computed frequencies. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-eventtree/ |
| **ModelTeX-faulttree** | Fault Tree Analysis (IEC 61025:2006 & NASA FTA) — Top/Basic/Undeveloped/House/Transfer events and AND, OR, PAND, XOR, Voting, and Inhibit gates on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-faulttree/ |
| **ModelTeX-feature** | FODA feature models (Kang et al. 1990 / FeatureIDE) for Software Product Lines with mandatory, optional, XOR/OR groups, and cross-tree constraints. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-feature/ |
| **ModelTeX-flowchart** | Traditional ISO 5807:1985 data, program, and system flowcharts built natively on OMG DD 1.1 (modeltex-base): all 23 normative symbols, zigzag comm links, forward references, and waypoints. | v0.2.0 · ISO 5807 | https://xexeo.github.io/ModelTeX-flowchart/ |
| **ModelTeX-gameflow** | Game design core/meta gameplay loops, level progression maps with unlock gates, and game screen flows on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-gameflow/ |
| **ModelTeX-gantt** | Declarative Gantt charts with grouped time headers, summary phases, completion progress, critical path, milestones, status dates, and typed dependencies on modeltex-table-basic. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-gantt/ |
| **ModelTeX-goals** | Goal-Oriented Requirements Engineering (iStar 2.0, ITU-T Z.151 GRL, and KAOS) with actors, goals, softgoals, tasks, obstacles, and dependencies on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-goals/ |
| **ModelTeX-grafcet** | IEC 60848 GRAFCET (Sequential Function Charts) — Initial/Normal/Macro Steps, Actions, Transitions & Receptivities, and AND/OR branches on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-grafcet/ |
| **ModelTeX-grammar** | Syntax and railroad diagrams (Wirth 1977 / EBNF / SQLite style) with terminals, non-terminals, choices, optionals, and separator loops in LaTeX/TikZ. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-grammar/ |
| **ModelTeX-hasse** | Hasse Diagrams for Posets, Lattices, and Boolean Algebras (Davey & Priestley) — rank grids, covering edges, chains, antichains, ideals, and filters on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-hasse/ |
| **ModelTeX-ibis** | IBIS, gIBIS, Compendium, and QOC design rationale diagrams with Issues, Positions, Pros, Cons, Decisions, Questions, Options, and Criteria. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-ibis/ |
| **ModelTeX-idef** | The IDEF modeling collection for LaTeX/TikZ — IDEF0 functional diagrams with ICOM arrows, IDEF1, IDEF1X data modeling, IDEF3 process capture, and IDEF5 ontologies. | v0.3.0 · Released | https://xexeo.github.io/ModelTeX-idef/ |
| **ModelTeX-jackson** | Complete Jackson Structured Programming (DSD, PSD with backtracking, conditions & ops) and Jackson System Development (ESD, SSD/Network with data streams, state vectors, rough merges & \|\| multiplicity). | v0.2.0 · Released | https://xexeo.github.io/ModelTeX-jackson/ |
| **ModelTeX-kg** | Knowledge Graphs in two canonical profiles — W3C RDF 1.1 / RDF-star (IRI ovals, literals, blank nodes, named graphs) and Labeled Property Graphs (LPG / Neo4j Arrows / ISO GQL) — on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-kg/ |
| **ModelTeX-machinations** | Machinations game economy diagrams (Dormans 2010) with Sources, Pools, Drains, Converters, Traders, Gates, Delays, Registers, and resource/state flows. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-machinations/ |
| **ModelTeX-msc** | ITU-T Z.120 Message Sequence Charts — instance lifelines, foot bars, messages, frame gates, hexagonal conditions, hourglass timers, coregions, and inline expressions on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-msc/ |
| **ModelTeX-nassi** | Nassi–Shneiderman structograms (DIN 66261) for structured algorithms—sequences, selections, switches, loops, and parallel blocks—in LaTeX/TikZ. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-nassi/ |
| **ModelTeX-neural** | Neural network diagrams with computed tensor shapes and parameter counts, validation, and neuron, RNN, LSTM and GRU cell views. | v0.3.0 · Released | https://xexeo.github.io/ModelTeX-neural/ |
| **ModelTeX-ontology** | W3C OWL 2 ontology diagrams in VOWL 2.0 notation — class circles, datatypes, blue/green property boxes, set operators, and cardinalities on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-ontology/ |
| **ModelTeX-opm** | Object-Process Methodology (ISO 19450 / Dov Dori) — Objects, Processes, States, Structural & Procedural Links, and SD→SD1 In-Zooming on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-opm/ |
| **ModelTeX-organogram** | Organizational charts (organogramas), WBS trees, and reporting hierarchies generated from a concise description, with orthogonal connectors and staff roles. | v0.2.0 · Released | https://xexeo.github.io/ModelTeX-organogram/ |
| **ModelTeX-ovm** | Orthogonal Variability Models (Pohl et al. 2005 / ISO/IEC 26550) with Variation Point triangles, Variants, [min..max] choice arcs, and requires/excludes constraints on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-ovm/ |
| **ModelTeX-pertcpm** | PERT and CPM project scheduling network diagrams with customizable activity-on-node boxes, slack calculation display and critical path emphasis. | v0.2.0 · Released | https://xexeo.github.io/ModelTeX-pertcpm/ |
| **ModelTeX-petri** | Place/Transition (P/T) Petri Nets and Colored Petri Nets (CPN) in LaTeX/TikZ with tokens, capacities, inhibitor arcs, guards, and arc inscriptions. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-petri/ |
| **ModelTeX-ppmn** | Track entities, activities and participants from source data to a derived artifact. | v0.2.0 · Coverage in progress | https://xexeo.github.io/ModelTeX-ppmn/ |
| **ModelTeX-provenance** | W3C PROV-DM / PROV-N data provenance diagrams with Entity ovals, Activity rectangles, Agent pentagons, Bundles, and core provenance relations. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-provenance/ |
| **ModelTeX-quadrants** | Four-quadrant charts with configurable scales and split points, plus three-criterion analysis cubes with labeled data points. | v0.2.0 · ModelTeX-basic | https://xexeo.github.io/ModelTeX-quadrants/ |
| **ModelTeX-queueing** | Queueing Systems & Networks (Kleinrock 1975–1976; Kendall; Jackson) with open-left buffers, M/M/1 & M/M/c stations, delay centers, and routing probabilities on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-queueing/ |
| **ModelTeX-sankey** | Sankey Proportional Flow Diagrams (Schmidt / SankeyMATIC) — auto-sized node bars, stacked cubic Bézier ribbons, conservation checks, and downward loss branches. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-sankey/ |
| **ModelTeX-sd** | System Dynamics causal loops and stock and flow diagrams with Vensim and Stella views. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-sd/ |
| **ModelTeX-sdl** | ITU-T Z.100 SDL/GR process diagrams — Start, State, concave Input, convex Output, Save, Task/Timer, Decision, Procedure Call, Create, and Stop on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-sdl/ |
| **ModelTeX-sdmn** | Draw shared data items, their definitions and their use across BPMN, CMMN and DMN. | v0.3.0 · Coverage in progress | https://xexeo.github.io/ModelTeX-sdmn/ |
| **ModelTeX-serviceblueprint** | Service Blueprints (Shostack 1984; Bitner et al. 2008) with the 5 canonical lanes, Lines of Interaction/Visibility/Internal Interaction, failpoints & wait times, plus Customer Journey Maps with Emotion Curves on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-serviceblueprint/ |
| **ModelTeX-spem** | SPEM 2.0 process views with workflows, roles, work products, and component ports. | v0.4.0 · Five process views | https://xexeo.github.io/ModelTeX-spem/ |
| **ModelTeX-ssm** | Soft Systems Methodology (Checkland, 1981/2000) conceptual activity models with numbered bubbles, logical dependencies, system boundaries, and 3E/5E control loops on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-ssm/ |
| **ModelTeX-story** | Interactive narrative and branching story graphs (Twine passages, choices, condition gates, hubs, and endings) on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-story/ |
| **ModelTeX-storymap** | Declarative User Story Maps (Patton) and Kanban Boards (Anderson) with two-level backbones, release slices, swimlanes, and automatic WIP alerts in native LaTeX on modeltex-table-basic. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-storymap/ |
| **ModelTeX-structurechart** | Constantine & Yourdon Structure Charts — modules, library sidebars, parallel descending/ascending data & control couples, conditional diamonds, and loop arcs on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-structurechart/ |
| **ModelTeX-sysml** | All 9 OMG SysML 1.7 diagrams (BDD, IBD, Requirement, Parametric, Package, Activity, State, Sequence, Use Case) with standard frames, ports, item flows, and allocations on top of modeltex-uml and modeltex-table-basic. | v0.3.1 · SysML 1.7 | https://xexeo.github.io/ModelTeX-sysml/ |
| **ModelTeX-tables** | Declarative grid core (`modeltex-table-basic` v0.2.0: publication/subtle themes, spans, CSS-Grid areas, multipage, panels, `\TableBar`) plus SWOT, GUT, RACI, CRUD, risk matrices, and QFD. | v0.4.0 · Released | https://xexeo.github.io/ModelTeX-tables/ |
| **ModelTeX-threat** | Security threat modeling with Attack–Defense Trees (OR, AND, SAND gates, countermeasures, cost/difficulty) and STRIDE trust-boundary diagrams on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-threat/ |
| **ModelTeX-timing** | Digital Timing Diagrams (IEEE 1164/1800 & WaveDrom) — Clocks, Binary signals, High-Z, Hatched X, Multi-bit Buses, Setup/Hold measurements, and Causal Triggers. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-timing/ |
| **ModelTeX-trace** | Distributed Systems Space-Time Diagrams — Lamport logical clocks, Vector Clocks, causal message ordering, and Chandy–Lamport consistent/inconsistent cuts on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-trace/ |
| **ModelTeX-trees** | Data structure and algorithm trees (BST, AVL with balance factors, Red-Black trees, multi-key B-Trees, Binary Heaps, and Tries) on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-trees/ |
| **ModelTeX-uml** | All 14 UML 2.5.1 diagram types from the OMG specification, Jacobson stereotypes, UML in Color, user-defined stereotypes, plus Lua and Python XMI readers. | v1.1.0 · Complete | https://xexeo.github.io/ModelTeX-uml/ |
| **ModelTeX-vsm** | Lean Value Stream Mapping (Rother & Shook, Learning to See) — Process & Data Boxes, Inventories, Supermarkets, Push/Pull/Kanban, Heijunka, Kaizen Bursts, and Timeline Ladder. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-vsm/ |
| **ModelTeX-wardley** | Wardley Maps (Simon Wardley / E. Alex Hudson) — Value Chain × Evolution canvas, Anchors, Components, Build/Buy/Outsource rings, Inertia, Evolution arrows, Obsolete markers, and Pipelines on OMG DD 1.1. | v0.1.0 · Released | https://xexeo.github.io/ModelTeX-wardley/ |

## Author

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

License: LPPL 1.3c.
