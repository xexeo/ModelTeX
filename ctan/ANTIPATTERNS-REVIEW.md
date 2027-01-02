# Registro da revisão de antipadrões: `modeltex.dtx`

Protocolo: `AI-REVIEW.md` do catálogo de antipadrões, versão 0.1.0.
Cada entrada traz o identificador do padrão, o trecho original e a reformulação.
A localização é a seção do pacote no manual.

## PT-001: Oposição seca

- **gameflow**
  - Antes: It deals with what the player sees and does. The internal economy of resources is left to the Machinations package, and algorithmic control flow to the flowchart package.
  - Depois: It deals with what the player sees and does, while the internal economy of resources is left to the Machinations package and algorithmic control flow to the flowchart package.

## PT-002: Telegrama

- **behaviortree**
  - Antes: A tick travels from the root, and nodes report success, failure or running.
  - Depois: Execution is driven by a signal, the tick, which travels from the root and to which each node answers success, failure or running.
- **storymap**
  - Antes: Columns that exceed their limit are highlighted. Cards are ordinary LaTeX boxes arranged in a grid.
  - Depois: Cards are ordinary LaTeX boxes arranged in a grid, and a column that exceeds its limit is highlighted.
- **research**
  - Antes: Boxes carry counts, and check commands verify at compile time that the numbers add up across splits and merges.
  - Depois: The author places the boxes and gives their counts, and check commands verify at compile time that the numbers add up across splits and merges.
- **Licence**
  - Antes: LPPL 1.3c or later, except sixteen packages under the MIT License. The file \texttt{LICENSE.txt} lists them.
  - Depois: The family is distributed under the LPPL 1.3c or later, except for sixteen packages under the MIT License, which the file \texttt{LICENSE.txt} lists.
- **Use of generative AI**
  - Antes: The examples are checked for compilation; that does not certify conformance to the standards they cite.
  - Depois: The examples are checked only for compilation, which does not certify conformance to the standards they cite.

## PT-003: Anúncio vazio

- **sysml2**
  - Antes: Its central convention is visual: definitions are rectangles with sharp corners, usages have rounded corners.
  - Depois: It distinguishes definitions, drawn as rectangles with sharp corners, from usages, drawn with rounded corners.

## PT-005: Resposta seca

- **aadl**
  - Antes: It draws the architecture and performs no AADL analysis.
  - Depois: Analysis of the model itself is a task for an AADL tool.
- **behaviortree**
  - Antes: Use it to document the behaviour of an autonomous agent. The tree is drawn, not executed.
  - Depois: Use it to document the behaviour of an autonomous agent; executing the tree is left to the robotics or game software.
- **queueing**
  - Antes: It draws the model; it does not solve it.
  - Depois: Once the model is drawn, its performance measures must be computed with another tool.
- **raaml**
  - Antes: The trees are drawn as declared; no cut sets or probabilities are computed.
  - Depois: The trees are drawn exactly as declared, so cut sets and probabilities must come from another tool.
- **rbd**
  - Antes: and a system formula can be printed below the figure. The formula is written by the author and is not computed.
  - Depois: and a system formula written by the author, rather than computed by the package, can be printed below the figure.
- **psychometrics**
  - Antes: It only plots scores supplied by the author; it does not administer or score an instrument.
  - Depois: The package plots scores supplied by the author, who must first administer and score the instrument.
- **pipeline**
  - Antes: The stage sequence of each instruction is given by the author; the package does not schedule instructions.
  - Depois: Since the package does not schedule instructions, the author gives the stage sequence of each one.
- **petri**
  - Antes: Tokens, capacities, arc weights, guards and color sets are written by the author; the package draws the net but does not simulate or analyse it.
  - Depois: The author writes the tokens, capacities, arc weights, guards and color sets, and the package draws the net without simulating or analysing it.
- **yang**
  - Antes: The tree is declared line by line; YANG source files are not parsed.
  - Depois: The author declares the tree line by line, because the package does not parse YANG source files.
- **sets**
  - Antes: All counts are supplied by the author; region areas are not claimed to be proportional to them.
  - Depois: The author supplies all counts, which are printed as numbers because region areas are not guaranteed to be proportional to them.
- **opm**
  - Antes: The sentences are written by the author; the package places them in a block next to the diagram.
  - Depois: The author writes the sentences, and the package places them in a block next to the diagram.
- **sdmn**
  - Antes: Only the drawing is provided; model validation and interchange are outside its scope.
  - Depois: Model validation and interchange remain tasks for a modelling tool.
- **sysml2**
  - Antes: and the main relationships. It does not read the textual SysML v2 notation.
  - Depois: and the main relationships, all written as LaTeX commands because the package does not read the textual SysML v2 notation.
- **causal**
  - Antes: The package is notation only: it performs no estimation and no causal discovery. Use it to state the assumptions behind an analysis.
  - Depois: Use it to state the assumptions behind an analysis; estimation and causal discovery are tasks for statistical software.
- **iching**
  - Antes: or by a string of six lines read from the bottom. No Chinese or symbol fonts are required.
  - Depois: or by a string of six lines read from the bottom, and the document needs no Chinese or symbol fonts.

## PT-007: Não isso, mas aquilo

- **agents**
  - Antes: The vocabulary follows common industry patterns, not a formal standard.
  - Depois: The vocabulary follows common industry patterns, so it claims conformance to no formal standard.
- **graph**
  - Antes: where the figure must show the structure and not a particular modelling notation.
  - Depois: where the figure must show only the structure of the graph.
- **fram**
  - Antes: A system is described not as a linear chain of causes but as a network of functions, each shown as a hexagon with six aspects: input, output, precondition, resource, control and time.
  - Depois: Whereas linear accident models describe a chain of causes, FRAM describes a system as a network of functions, each shown as a hexagon with six aspects: input, output, precondition, resource, control and time.
- **sysml**
  - Antes: of systems that are not only software.
  - Depois: of systems that combine software with other components.
- **multiview**
  - Antes: It is not a new notation and does no automatic layout: positions are those the author gives.
  - Depois: The symbols come from the notation packages, and the positions from the author.
- **pyramid**
  - Antes: It is a presentation notation, not a formal standard.
  - Depois: It is a presentation notation, so no formal standard fixes its shapes.
- **consulting**
  - Antes: These are visual conventions of the respective firms rather than formal standards.
  - Depois: These layouts are visual conventions of the respective firms, and no formal standard defines them.
- **wireframe**
  - Antes: It follows no formal standard; it adopts the sketching conventions of paper prototyping.
  - Depois: In the absence of a formal standard, its symbols follow the sketching conventions of paper prototyping.

## PT-009: Símbolo antes da palavra

- **compiler**
  - Antes: including SSA form with phi functions
  - Depois: including static single assignment (SSA) form with phi functions
- **tables**
  - Antes: SWOT, GUT, RACI, CRUD and risk matrices
  - Depois: SWOT, GUT (gravity, urgency and tendency), RACI, CRUD and risk matrices
- **ssm**
  - Antes: assessed by the 3E or 5E criteria.
  - Depois: assessed by the 3E criteria (efficacy, efficiency and effectiveness) or the 5E criteria, which add ethicality and elegance.

## PT-012: Mudança de assunto sem aviso

- **research**
  - Antes: Use it in systematic reviews, protocols and trial reports. Box positions are set by the author.
  - Depois: Use it in systematic reviews, protocols and trial reports.
- **bayes**
  - Antes: Use it in statistics and machine learning texts. Decision trees and influence diagrams belong to the decision package. Duplicate identifiers and unknown endpoints are reported.
  - Depois: The package reports duplicate identifiers and unknown endpoints. Use it in statistics and machine learning texts; for decision trees and influence diagrams, use the decision package.
- **agents**
  - Antes: Use it to explain an agentic design in papers and technical documentation. Node positions are given by the author, and undefined references are reported before drawing.
  - Depois: The author gives the node positions, and the package reports undefined references before drawing. Use it to explain an agentic design in papers and technical documentation.
- **pertcpm**
  - Antes: Use it to teach or document scheduling; node positions are given by the author.
  - Depois: The package computes the schedule, while the author places the nodes. Use it to teach or document scheduling.

## PT-015: Afirmação sem origem

- **expressg**
  - Antes: widely met in STEP and IFC schemas
  - Depois: used in STEP and IFC schemas

## PT-020: Negação expositiva

- **palette**
  - Antes: This package is a support layer rather than a diagram notation. It provides named categorical palettes,
  - Depois: This package supplies the colors of the other packages. It provides named categorical palettes,
- **3ddice**
  - Antes: This is not a modelling notation; use it in game design,
  - Depois: Use it in game design,
- **neural**
  - Antes: No standard for drawing neural networks is followed, and no graphical conformance is claimed.
  - Depois: The figures follow no standard for drawing neural networks and therefore claim no graphical conformance.

## PT-022: Narrativa do percurso

- **block**
  - Antes: Version 0.2.0 adds sources, integrator,
  - Depois: The package also provides sources, integrator,

## PT-023: Avaliação subjetiva antecipada

- **gpss**
  - Antes: taught in the classic book by Thomas Schriber (1974)
  - Depois: taught in the book by Thomas Schriber (1974)
- **datastructures**
  - Antes: draws classic and advanced data structures as found in algorithm textbooks:
  - Depois: draws the data structures found in algorithm textbooks:
- **trees**
  - Antes: For compact automatic layout of general trees from bracket notation, the CTAN package \textsf{forest} is a better fit; here nodes are placed explicitly.
  - Depois: For automatic layout of general trees from bracket notation, use the CTAN package \textsf{forest}, since this one leaves the placement of each node to the author.

## PT-027: Verbo habilitador genérico

- **bondgraph**
  - Antes: Effort and flow sources, the R, C and I one-port elements,
  - Depois: It provides effort and flow sources, the R, C and I one-port elements,
- **bondgraph**
  - Antes: and full-arrow signal bonds are available.
  - Depois: and full-arrow signal bonds.
- **c4**
  - Antes: People, software systems, containers (including database cylinders), components, dashed boundaries, deployment nodes and labelled relationships with technology annotations are each a single command.
  - Depois: A single command draws each element: people, software systems, containers (including database cylinders), components, dashed boundaries, deployment nodes and labelled relationships with technology annotations.
- **behaviortree**
  - Antes: Sequence, fallback, parallel and decorator control nodes, conditions, actions and subtrees are provided, with optional status badges.
  - Depois: The package draws sequence, fallback, parallel and decorator control nodes, conditions, actions and subtrees, with optional status badges.
- **faulttree**
  - Antes: Top and intermediate events, basic,
  - Depois: It draws top and intermediate events, basic,
- **faulttree**
  - Antes: voting and inhibit gates are provided, with event codes
  - Depois: voting and inhibit gates, with event codes
- **feature**
  - Antes: Mandatory and optional features, alternative and inclusive-or groups, cardinality groups and cross-tree requires and excludes constraints are supported.
  - Depois: It draws mandatory and optional features, alternative and inclusive-or groups, cardinality groups and cross-tree requires and excludes constraints.
- **dfd**
  - Antes: External entities, processes, control processes, data stores and flows are supported, with automatic process numbering for levelled diagrams, and there are commands for data dictionary entries.
  - Depois: It draws external entities, processes, control processes, data stores and flows, numbers the processes of levelled diagrams automatically and typesets data dictionary entries.
- **er**
  - Antes: Attributes, keys, binary and n-ary relationships, specialisation, optional attribute icons and the archetypes of modelling in colour are supported.
  - Depois: It draws attributes, keys, binary and n-ary relationships, specialisation, optional attribute icons and the archetypes of modelling in colour.
- **vsm**
  - Antes: Process boxes with data boxes, inventories, supermarkets, FIFO lanes, push and pull arrows, shipments, kanbans and kaizen bursts are available.
  - Depois: The package draws process boxes with data boxes, inventories, supermarkets, FIFO lanes, push and pull arrows, shipments, kanbans and kaizen bursts.
- **wardley**
  - Antes: Dependencies, expected movement, inertia, pipelines, sourcing choices and annotations can be shown.
  - Depois: The map also shows dependencies, expected movement, inertia, pipelines, sourcing choices and annotations.
- **grafcet**
  - Antes: Initial steps, macro-steps and active-token marks are available, and actions may be qualified or conditional.
  - Depois: The package also draws initial steps, macro-steps and active-token marks, and actions may be qualified or conditional.

## PT-023 nas frases de fecho

- "Useful options are" e variantes passaram a "Options include" em 15 seções.

## PT-019 na releitura

- A primeira versão destas correções repetia "because the package only draws"; 16 frases foram refeitas com outras ligações.

## Ocorrências mantidas

- Aberturas "This package draws" e frases "Use it": repetidas por decisão do autor (02/01/2027).
- Negações que delimitam o escopo e já trazem contexto, como em `automata`, `sd`, `ssm` e `timedautomata`.
