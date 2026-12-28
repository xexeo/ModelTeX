/* Central chrome for all ModelTeX sites (sub-header bar, family pre-footer, and identification note).
 *
 * One file, one place to edit: each ModelTeX page loads
 *     <script src="https://xexeo.github.io/assets/header.js" defer></script>
 *     <script src="https://xexeo.github.io/ModelTeX/assets/modeltex-chrome.js" defer></script>
 *     <script src="https://xexeo.github.io/assets/footer.js" defer></script>
 *
 * Optional attributes on this <script> tag:
 *   data-mode="hub"   : omits the ModelTeX sub-header bar (used on the ModelTeX hub itself).
 *   data-note="..."   : custom identification / AI-use note (optional).
 *
 * Order-independent mounting:
 *   - Top bar mounts immediately after `#xexeo-topbar` (or at the top of `<body>`).
 *   - Family pre-footer + identification note mount immediately before `#xexeo-footer`
 *     (or at the end of `<body>`, where `footer.js` appends after them).
 *   - Replaces any legacy static `.mtx-bar`, `section#family`, and `.ai-note` blocks.
 */
(function () {
  'use strict';
  if (document.getElementById('modeltex-chrome-loaded')) { return; }

  var script = document.currentScript || document.querySelector('script[src*="modeltex-chrome.js"]');
  var isHub = script && script.getAttribute('data-mode') === 'hub';
  var customNote = script ? script.getAttribute('data-note') : '';
  var pt = /^pt/i.test(document.documentElement.lang || '');
  var loc = (window.location.pathname || '').toLowerCase();

  var hubHref = pt ? 'https://xexeo.github.io/ModelTeX/pt/' : 'https://xexeo.github.io/ModelTeX/';
  var packages = [
    { slug: 'modeltex-aadl',       short: 'AADL',            full: 'modeltex-aadl',       url: 'https://xexeo.github.io/ModelTeX-aadl/',       hasPt: true },
    { slug: 'modeltex-archimate',  short: 'ArchiMate',       full: 'modeltex-archimate',  url: 'https://xexeo.github.io/ModelTeX-archimate/',  hasPt: true },
    { slug: 'modeltex-argument',   short: 'Argument',        full: 'modeltex-argument',   url: 'https://xexeo.github.io/ModelTeX-argument/',   hasPt: true },
    { slug: 'modeltex-aris',       short: 'ARIS',            full: 'modeltex-aris',       url: 'https://xexeo.github.io/ModelTeX-aris/',       hasPt: true },
    { slug: 'modeltex-automata', short: 'Automata', full: 'modeltex-automata', url: 'https://xexeo.github.io/ModelTeX-automata/', hasPt: true },
    { slug: 'modeltex-base',       short: 'Base',            full: 'modeltex-base',       url: 'https://xexeo.github.io/ModelTeX-base/',       hasPt: true },
    { slug: 'modeltex-bayes',      short: 'Bayes',           full: 'modeltex-bayes',      url: 'https://xexeo.github.io/ModelTeX-bayes/',      hasPt: true },
    { slug: 'modeltex-behaviortree', short: 'Behavior Tree', full: 'modeltex-behaviortree', url: 'https://xexeo.github.io/ModelTeX-behaviortree/', hasPt: true },
    { slug: 'modeltex-block',      short: 'Block',           full: 'modeltex-block',      url: 'https://xexeo.github.io/ModelTeX-block/',      hasPt: true },
    { slug: 'modeltex-bmm',        short: 'BMM',             full: 'modeltex-bmm',        url: 'https://xexeo.github.io/ModelTeX-bmm/',        hasPt: true },
    { slug: 'modeltex-boardgame',  short: 'Board Game',      full: 'modeltex-boardgame',  url: 'https://xexeo.github.io/ModelTeX-boardgame/',  hasPt: true },
    { slug: 'modeltex-bondgraph',  short: 'Bond Graph',      full: 'modeltex-bondgraph',  url: 'https://xexeo.github.io/ModelTeX-bondgraph/',  hasPt: true },
    { slug: 'modeltex-bowtie',     short: 'Bowtie',          full: 'modeltex-bowtie',     url: 'https://xexeo.github.io/ModelTeX-bowtie/',     hasPt: true },
    { slug: 'modeltex-bpmn',       short: 'BPMN',            full: 'modeltex-bpmn',       url: 'https://xexeo.github.io/ModelTeX-bpmn/',       hasPt: false },
    { slug: 'modeltex-c4',         short: 'C4',              full: 'modeltex-c4',         url: 'https://xexeo.github.io/ModelTeX-c4/',         hasPt: true },
    { slug: 'modeltex-causal', short: 'Causal / SEM', full: 'modeltex-causal', url: 'https://xexeo.github.io/ModelTeX/causal/', hasPt: true },
    { slug: 'modeltex-cgt',        short: 'CGT',             full: 'modeltex-cgt',        url: 'https://xexeo.github.io/ModelTeX-cgt/',        hasPt: true },
    { slug: 'modeltex-circuits',   short: 'Circuits',        full: 'modeltex-circuits',   url: 'https://xexeo.github.io/ModelTeX-circuits/',   hasPt: true },
    { slug: 'modeltex-cloud',      short: 'Cloud',           full: 'modeltex-cloud',      url: 'https://xexeo.github.io/ModelTeX-cloud/',      hasPt: true },
    { slug: 'modeltex-cmmn', short: 'CMMN', full: 'modeltex-cmmn', url: 'https://xexeo.github.io/ModelTeX-cmmn/', hasPt: true },
    { slug: 'modeltex-compiler', short: 'Compiler IR', full: 'modeltex-compiler', url: 'https://xexeo.github.io/ModelTeX/compiler/', hasPt: true },
    { slug: 'modeltex-concept',    short: 'Concept',         full: 'modeltex-concept',    url: 'https://xexeo.github.io/ModelTeX-concept/',    hasPt: true },
    { slug: 'modeltex-consulting', short: 'Consulting', full: 'modeltex-consulting', url: 'https://xexeo.github.io/ModelTeX/consulting/', hasPt: true },
    { slug: 'modeltex-contextmap', short: 'Context Map',     full: 'modeltex-contextmap', url: 'https://xexeo.github.io/ModelTeX-contextmap/', hasPt: true },
    { slug: 'modeltex-datastructures', short: 'Data Structures', full: 'modeltex-datastructures', url: 'https://xexeo.github.io/ModelTeX-datastructures/', hasPt: true },
    { slug: 'modeltex-datavault', short: 'Data Vault 2.0', full: 'modeltex-datavault', url: 'https://xexeo.github.io/ModelTeX/datavault/', hasPt: true },
    { slug: 'modeltex-decision',   short: 'Decision',        full: 'modeltex-decision',   url: 'https://xexeo.github.io/ModelTeX-decision/',   hasPt: true },
    { slug: 'modeltex-demo',       short: 'DEMO',            full: 'modeltex-demo',       url: 'https://xexeo.github.io/ModelTeX-demo/',       hasPt: true },
    { slug: 'modeltex-devs',       short: 'DEVS',            full: 'modeltex-devs',       url: 'https://xexeo.github.io/ModelTeX-devs/',       hasPt: true },
    { slug: 'modeltex-dfd',        short: 'DFD',             full: 'modeltex-dfd',        url: 'https://xexeo.github.io/ModelTeX-dfd/',        hasPt: true },
    { slug: 'modeltex-digital', short: 'Digital', full: 'modeltex-digital', url: 'https://xexeo.github.io/ModelTeX-digital/', hasPt: true },
    { slug: 'modeltex-dimensional', short: 'Dimensional',     full: 'modeltex-dimensional', url: 'https://xexeo.github.io/ModelTeX-dimensional/', hasPt: true },
    { slug: 'modeltex-dmn',        short: 'DMN',             full: 'modeltex-dmn',        url: 'https://xexeo.github.io/ModelTeX-dmn/',        hasPt: true },
    { slug: 'modeltex-dsm', short: 'DSM', full: 'modeltex-dsm', url: 'https://xexeo.github.io/ModelTeX-dsm/', hasPt: true },
    { slug: 'modeltex-e3value',    short: 'e3-value',        full: 'modeltex-e3value',    url: 'https://xexeo.github.io/ModelTeX-e3value/',    hasPt: true },
    { slug: 'modeltex-eip', short: 'EIP', full: 'modeltex-eip', url: 'https://xexeo.github.io/ModelTeX/eip/', hasPt: true },
    { slug: 'modeltex-er',         short: 'ER',              full: 'modeltex-er',         url: 'https://xexeo.github.io/ModelTeX-er/',         hasPt: true },
    { slug: 'modeltex-essence',      short: 'Essence',         full: 'modeltex-essence',      url: 'https://xexeo.github.io/ModelTeX-essence/',      hasPt: true },
    { slug: 'modeltex-eventstorming', short: 'Event Storming', full: 'modeltex-eventstorming', url: 'https://xexeo.github.io/ModelTeX-eventstorming/', hasPt: true },
    { slug: 'modeltex-eventtree',    short: 'Event Tree',      full: 'modeltex-eventtree',    url: 'https://xexeo.github.io/ModelTeX-eventtree/',    hasPt: true },
    { slug: 'modeltex-expressg',     short: 'EXPRESS-G',       full: 'modeltex-expressg',     url: 'https://xexeo.github.io/ModelTeX-expressg/',     hasPt: true },
    { slug: 'modeltex-faulttree',    short: 'Fault Tree',      full: 'modeltex-faulttree',    url: 'https://xexeo.github.io/ModelTeX-faulttree/',    hasPt: true },
    { slug: 'modeltex-feature',      short: 'Feature',         full: 'modeltex-feature',      url: 'https://xexeo.github.io/ModelTeX-feature/',      hasPt: true },
    { slug: 'modeltex-ffbd',         short: 'FFBD',            full: 'modeltex-ffbd',         url: 'https://xexeo.github.io/ModelTeX-ffbd/',         hasPt: true },
    { slug: 'modeltex-flowchart',    short: 'Flowchart',       full: 'modeltex-flowchart',    url: 'https://xexeo.github.io/ModelTeX-flowchart/',    hasPt: true },
    { slug: 'modeltex-fram',         short: 'FRAM',            full: 'modeltex-fram',         url: 'https://xexeo.github.io/ModelTeX-fram/',         hasPt: true },
    { slug: 'modeltex-gameflow',     short: 'Gameflow',        full: 'modeltex-gameflow',     url: 'https://xexeo.github.io/ModelTeX-gameflow/',     hasPt: true },
    { slug: 'modeltex-gametree',     short: 'GameTree',        full: 'modeltex-gametree',     url: 'https://xexeo.github.io/ModelTeX-gametree/',     hasPt: true },
    { slug: 'modeltex-gantt', short: 'Gantt', full: 'modeltex-gantt', url: 'https://xexeo.github.io/ModelTeX-gantt/', hasPt: true },
    { slug: 'modeltex-goals',        short: 'Goals',           full: 'modeltex-goals',        url: 'https://xexeo.github.io/ModelTeX-goals/',        hasPt: true },
    { slug: 'modeltex-gpss',         short: 'GPSS',            full: 'modeltex-gpss',         url: 'https://xexeo.github.io/ModelTeX-gpss/',         hasPt: true },
    { slug: 'modeltex-grafcet',      short: 'GRAFCET',         full: 'modeltex-grafcet',      url: 'https://xexeo.github.io/ModelTeX-grafcet/',      hasPt: true },
    { slug: 'modeltex-grammar',      short: 'Grammar',         full: 'modeltex-grammar',      url: 'https://xexeo.github.io/ModelTeX-grammar/',      hasPt: true },
    { slug: 'modeltex-graph', short: 'Graph', full: 'modeltex-graph', url: 'https://xexeo.github.io/ModelTeX/graph/', hasPt: true },
    { slug: 'modeltex-hasse',        short: 'Hasse',           full: 'modeltex-hasse',        url: 'https://xexeo.github.io/ModelTeX-hasse/',        hasPt: true },
    { slug: 'modeltex-hierarchy', short: 'Hierarchies', full: 'modeltex-hierarchy', url: 'https://xexeo.github.io/ModelTeX/hierarchy/', hasPt: true },
    { slug: 'modeltex-ibis',         short: 'IBIS',            full: 'modeltex-ibis',         url: 'https://xexeo.github.io/ModelTeX-ibis/',         hasPt: true },
    { slug: 'modeltex-idef',         short: 'IDEF',            full: 'modeltex-idef',         url: 'https://xexeo.github.io/ModelTeX-idef/',         hasPt: true },
    { slug: 'modeltex-iec61499',     short: 'IEC 61499',       full: 'modeltex-iec61499',     url: 'https://xexeo.github.io/ModelTeX-iec61499/',     hasPt: true },
    { slug: 'modeltex-ifml',         short: 'IFML',            full: 'modeltex-ifml',         url: 'https://xexeo.github.io/ModelTeX-ifml/',         hasPt: true },
    { slug: 'modeltex-ir', short: 'Info Retrieval', full: 'modeltex-ir', url: 'https://xexeo.github.io/ModelTeX/ir/', hasPt: true },
    { slug: 'modeltex-ishikawa',     short: 'Ishikawa',        full: 'modeltex-ishikawa',     url: 'https://xexeo.github.io/ModelTeX-ishikawa/',     hasPt: true },
    { slug: 'modeltex-jackson',      short: 'Jackson',         full: 'modeltex-jackson',      url: 'https://xexeo.github.io/ModelTeX-jackson/',      hasPt: true },
    { slug: 'modeltex-kg',           short: 'Knowledge Graph', full: 'modeltex-kg',           url: 'https://xexeo.github.io/ModelTeX-kg/',           hasPt: true },
    { slug: 'modeltex-kinematic',    short: 'Kinematic',       full: 'modeltex-kinematic',    url: 'https://xexeo.github.io/ModelTeX-kinematic/',    hasPt: true },
    { slug: 'modeltex-machinations', short: 'Machinations',    full: 'modeltex-machinations', url: 'https://xexeo.github.io/ModelTeX-machinations/', hasPt: true },
    { slug: 'modeltex-markov',       short: 'Markov',          full: 'modeltex-markov',       url: 'https://xexeo.github.io/ModelTeX-markov/',       hasPt: true },
    { slug: 'modeltex-memory', short: 'Memory Arch', full: 'modeltex-memory', url: 'https://xexeo.github.io/ModelTeX/memory/', hasPt: true },
    { slug: 'modeltex-mission',      short: 'Mission',         full: 'modeltex-mission',      url: 'https://xexeo.github.io/ModelTeX-mission/',      hasPt: true },
    { slug: 'modeltex-msc',          short: 'MSC',             full: 'modeltex-msc',          url: 'https://xexeo.github.io/ModelTeX-msc/',          hasPt: true },
    { slug: 'modeltex-multiview', short: 'Multiview', full: 'modeltex-multiview', url: 'https://xexeo.github.io/ModelTeX-multiview/', hasPt: true },
    { slug: 'modeltex-nassi',        short: 'Nassi',           full: 'modeltex-nassi',        url: 'https://xexeo.github.io/ModelTeX-nassi/',        hasPt: true },
    { slug: 'modeltex-navigation',   short: 'Navigation',      full: 'modeltex-navigation',   url: 'https://xexeo.github.io/ModelTeX-navigation/',   hasPt: true },
    { slug: 'modeltex-neural',       short: 'Neural',          full: 'modeltex-neural',       url: 'https://xexeo.github.io/ModelTeX-neural/',       hasPt: true },
    { slug: 'modeltex-odm',          short: 'ODM',             full: 'modeltex-odm',          url: 'https://xexeo.github.io/ModelTeX-odm/',          hasPt: true },
    { slug: 'modeltex-ontology',     short: 'Ontology',        full: 'modeltex-ontology',     url: 'https://xexeo.github.io/ModelTeX-ontology/',     hasPt: true },
    { slug: 'modeltex-opdesign',     short: 'OpDesign',        full: 'modeltex-opdesign',     url: 'https://xexeo.github.io/ModelTeX-opdesign/',     hasPt: true },
    { slug: 'modeltex-opm',          short: 'OPM',             full: 'modeltex-opm',          url: 'https://xexeo.github.io/ModelTeX-opm/',          hasPt: true },
    { slug: 'modeltex-organogram', short: 'Organogram',      full: 'modeltex-organogram', url: 'https://xexeo.github.io/ModelTeX-organogram/', hasPt: true },
    { slug: 'modeltex-ovm',        short: 'OVM',             full: 'modeltex-ovm',        url: 'https://xexeo.github.io/ModelTeX-ovm/',        hasPt: true },
    { slug: 'modeltex-palette', short: 'palette', full: 'modeltex-palette', url: 'https://xexeo.github.io/ModelTeX/palette/', hasPt: true },
    { slug: 'modeltex-pertcpm',    short: 'PERT/CPM',        full: 'modeltex-pertcpm',    url: 'https://xexeo.github.io/ModelTeX-pertcpm/',    hasPt: true },
    { slug: 'modeltex-petri',      short: 'Petri/CPN',       full: 'modeltex-petri',      url: 'https://xexeo.github.io/ModelTeX-petri/',      hasPt: true },
    { slug: 'modeltex-pipeline',   short: 'Pipeline',        full: 'modeltex-pipeline',   url: 'https://xexeo.github.io/ModelTeX-pipeline/',   hasPt: true },
    { slug: 'modeltex-polar',      short: 'Polar',           full: 'modeltex-polar',      url: 'https://xexeo.github.io/ModelTeX/polar/',      hasPt: true },
    { slug: 'modeltex-ppmn',         short: 'PPMN',            full: 'modeltex-ppmn',         url: 'https://xexeo.github.io/ModelTeX-ppmn/',         hasPt: true },
    { slug: 'modeltex-problemframes', short: 'Problem Frames', full: 'modeltex-problemframes', url: 'https://xexeo.github.io/ModelTeX/problemframes/', hasPt: true },
    { slug: 'modeltex-provenance',   short: 'Provenance',      full: 'modeltex-provenance',   url: 'https://xexeo.github.io/ModelTeX-provenance/',   hasPt: true },
    { slug: 'modeltex-psychometrics', short: 'Psychometrics', full: 'modeltex-psychometrics', url: 'https://xexeo.github.io/ModelTeX/psychometrics/', hasPt: true },
    { slug: 'modeltex-quadrants',    short: 'Quadrants',       full: 'modeltex-quadrants',    url: 'https://xexeo.github.io/ModelTeX-quadrants/',    hasPt: true },
    { slug: 'modeltex-queueing',     short: 'Queueing',        full: 'modeltex-queueing',     url: 'https://xexeo.github.io/ModelTeX-queueing/',     hasPt: true },
    { slug: 'modeltex-raaml',        short: 'RAAML',           full: 'modeltex-raaml',        url: 'https://xexeo.github.io/ModelTeX-raaml/',        hasPt: true },
    { slug: 'modeltex-rbd',          short: 'RBD',             full: 'modeltex-rbd',          url: 'https://xexeo.github.io/ModelTeX-rbd/',          hasPt: true },
    { slug: 'modeltex-research',   short: 'Research',        full: 'modeltex-research',   url: 'https://xexeo.github.io/ModelTeX/research/',   hasPt: true },
    { slug: 'modeltex-sacm',         short: 'SACM',            full: 'modeltex-sacm',         url: 'https://xexeo.github.io/ModelTeX-sacm/',         hasPt: true },
    { slug: 'modeltex-sankey',       short: 'Sankey',          full: 'modeltex-sankey',       url: 'https://xexeo.github.io/ModelTeX-sankey/',       hasPt: true },
    { slug: 'modeltex-sd',         short: 'System Dynamics', full: 'modeltex-sd',         url: 'https://xexeo.github.io/ModelTeX-sd/',         hasPt: true },
    { slug: 'modeltex-sdl',        short: 'SDL/GR',          full: 'modeltex-sdl',        url: 'https://xexeo.github.io/ModelTeX-sdl/',        hasPt: true },
    { slug: 'modeltex-sdmn',       short: 'SDMN',            full: 'modeltex-sdmn',       url: 'https://xexeo.github.io/ModelTeX-sdmn/',       hasPt: true },
    { slug: 'modeltex-semnet', short: 'Semantic Nets', full: 'modeltex-semnet', url: 'https://xexeo.github.io/ModelTeX/semnet/', hasPt: true },
    { slug: 'modeltex-serviceblueprint', short: 'Service Blueprint', full: 'modeltex-serviceblueprint', url: 'https://xexeo.github.io/ModelTeX-serviceblueprint/', hasPt: true },
    { slug: 'modeltex-sets',       short: 'Sets',            full: 'modeltex-sets',       url: 'https://xexeo.github.io/ModelTeX/sets/',       hasPt: true },
    { slug: 'modeltex-skillatoms', short: 'Skill Atoms',     full: 'modeltex-skillatoms', url: 'https://xexeo.github.io/ModelTeX-skillatoms/', hasPt: true },
    { slug: 'modeltex-smm',        short: 'SMM',             full: 'modeltex-smm',        url: 'https://xexeo.github.io/ModelTeX-smm/',        hasPt: true },
    { slug: 'modeltex-spem',       short: 'SPEM',            full: 'modeltex-spem',       url: 'https://xexeo.github.io/ModelTeX-spem/',       hasPt: true },
    { slug: 'modeltex-ssm',        short: 'SSM',             full: 'modeltex-ssm',        url: 'https://xexeo.github.io/ModelTeX-ssm/',        hasPt: true },
    { slug: 'modeltex-story',      short: 'Story',           full: 'modeltex-story',      url: 'https://xexeo.github.io/ModelTeX-story/',      hasPt: true },
    { slug: 'modeltex-storymap', short: 'Story Map', full: 'modeltex-storymap', url: 'https://xexeo.github.io/ModelTeX-storymap/', hasPt: true },
    { slug: 'modeltex-stpa',       short: 'STPA',            full: 'modeltex-stpa',       url: 'https://xexeo.github.io/ModelTeX-stpa/',       hasPt: true },
    { slug: 'modeltex-structurechart', short: 'Structure Chart', full: 'modeltex-structurechart', url: 'https://xexeo.github.io/ModelTeX-structurechart/', hasPt: true },
    { slug: 'modeltex-sysml',      short: 'SysML',           full: 'modeltex-sysml',      url: 'https://xexeo.github.io/ModelTeX-sysml/',      hasPt: true },
    { slug: 'modeltex-sysml2',     short: 'SysML v2',        full: 'modeltex-sysml2',     url: 'https://xexeo.github.io/ModelTeX-sysml2/',     hasPt: true },
    { slug: 'modeltex-tables',     short: 'Tables',          full: 'modeltex-tables',     url: 'https://xexeo.github.io/ModelTeX-tables/',     hasPt: true },
    { slug: 'modeltex-taskmodels', short: 'Task Models',     full: 'modeltex-taskmodels', url: 'https://xexeo.github.io/ModelTeX-taskmodels/', hasPt: true },
    { slug: 'modeltex-threat',     short: 'Threat',          full: 'modeltex-threat',     url: 'https://xexeo.github.io/ModelTeX-threat/',     hasPt: true },
    { slug: 'modeltex-timedautomata', short: 'Timed Automata', full: 'modeltex-timedautomata', url: 'https://xexeo.github.io/ModelTeX-timedautomata/', hasPt: true },
    { slug: 'modeltex-timing',     short: 'Timing',          full: 'modeltex-timing',     url: 'https://xexeo.github.io/ModelTeX-timing/',     hasPt: true },
    { slug: 'modeltex-trace',      short: 'Trace',           full: 'modeltex-trace',      url: 'https://xexeo.github.io/ModelTeX-trace/',      hasPt: true },
    { slug: 'modeltex-trees',      short: 'Trees',           full: 'modeltex-trees',      url: 'https://xexeo.github.io/ModelTeX-trees/',      hasPt: true },
    { slug: 'modeltex-uaf',        short: 'UAF',             full: 'modeltex-uaf',        url: 'https://xexeo.github.io/ModelTeX-uaf/',        hasPt: true },
    { slug: 'modeltex-uml',        short: 'UML',             full: 'modeltex-uml',        url: 'https://xexeo.github.io/ModelTeX-uml/',        hasPt: true },
    { slug: 'modeltex-usecasemap', short: 'Use Case Map',    full: 'modeltex-usecasemap', url: 'https://xexeo.github.io/ModelTeX-usecasemap/', hasPt: true },
    { slug: 'modeltex-utp2',       short: 'UTP 2',           full: 'modeltex-utp2',       url: 'https://xexeo.github.io/ModelTeX-utp2/',       hasPt: true },
    { slug: 'modeltex-vsm',        short: 'VSM',             full: 'modeltex-vsm',        url: 'https://xexeo.github.io/ModelTeX-vsm/',        hasPt: true },
    { slug: 'modeltex-wardley',    short: 'Wardley',         full: 'modeltex-wardley',    url: 'https://xexeo.github.io/ModelTeX-wardley/',    hasPt: true },
    { slug: 'modeltex-wireframe', short: 'Wireframes', full: 'modeltex-wireframe', url: 'https://xexeo.github.io/ModelTeX/wireframe/', hasPt: true },
    { slug: 'modeltex-yang',       short: 'YANG',            full: 'modeltex-yang',       url: 'https://xexeo.github.io/ModelTeX-yang/',       hasPt: true },
  ];

  function packagesByLabel(label) {
    var collator = new Intl.Collator(pt ? 'pt-BR' : 'en', { sensitivity: 'base', numeric: true });
    return packages.slice().sort(function (a, b) {
      return collator.compare(a[label], b[label]);
    });
  }

  function pkgHref(p) {
    return (pt && p.hasPt) ? (p.url + 'pt/') : p.url;
  }

  function isCurrent(p) {
    return loc.indexOf('/' + p.slug + '/') !== -1 || loc.endsWith('/' + p.slug);
  }

  var css =
    '#modeltex-bar{all:initial;display:block;box-sizing:border-box;width:100%;background:#1B2540;' +
    'border-bottom:1px solid rgba(224,138,46,.35);color:#E2E8F0;position:relative;z-index:900;' +
    'font:12.5px/1.35 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}' +
    '#modeltex-bar *{box-sizing:border-box}' +
    '#modeltex-bar .mc-wrap{max-width:1180px;margin:0 auto;padding:7px 20px;display:flex;align-items:center;' +
    'gap:10px 14px;flex-wrap:wrap}' +
    '#modeltex-bar .mc-brand{color:#FFFFFF;font-weight:800;font-size:13.5px;text-decoration:none;' +
    'letter-spacing:.01em;border-bottom:2px solid #E08A2E;padding-bottom:1px}' +
    '#modeltex-bar .mc-brand:hover{color:#F5B763}' +
    '#modeltex-bar .mc-tag{color:#94A3B8;font-size:12px;margin-right:auto}' +
    '#modeltex-bar .mc-nav{display:flex;align-items:center;gap:10px;position:relative}' +
    '#modeltex-bar .mc-nav>a{color:#CBD5E1;text-decoration:none;font-size:12.5px;font-weight:600;' +
    'padding:4px 8px;border-radius:5px;transition:background .15s,color .15s}' +
    '#modeltex-bar .mc-nav>a:hover{background:rgba(255,255,255,.1);color:#FFFFFF}' +
    '#modeltex-bar .mc-menu{position:relative}' +
    '#modeltex-bar .mc-menu>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:6px;' +
    'background:rgba(224,138,46,.18);border:1px solid rgba(224,138,46,.45);color:#FDE68A;' +
    'font-size:12.5px;font-weight:700;padding:4px 11px;border-radius:6px;user-select:none;transition:background .15s}' +
    '#modeltex-bar .mc-menu>summary::-webkit-details-marker{display:none}' +
    '#modeltex-bar .mc-menu>summary:hover,#modeltex-bar .mc-menu[open]>summary{background:rgba(224,138,46,.3);color:#FFFFFF}' +
    '#modeltex-bar .mc-dropdown{position:absolute;right:0;top:calc(100% + 8px);width:min(760px,92vw);' +
    'background:#0F172A;border:1px solid #334155;border-radius:10px;box-shadow:0 18px 42px rgba(0,0,0,.45);' +
    'padding:12px;z-index:999}' +
    '#modeltex-bar .mc-search{width:100%;padding:7px 10px;margin-bottom:10px;border-radius:6px;' +
    'border:1px solid #334155;background:#1E293B;color:#F8FAFC;font-size:13px;outline:none}' +
    '#modeltex-bar .mc-search:focus{border-color:#E08A2E}' +
    '#modeltex-bar .mc-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(135px,1fr));gap:4px 8px;' +
    'max-height:58vh;overflow-y:auto;padding-right:4px}' +
    '#modeltex-bar .mc-grid a{display:block;color:#CBD5E1;text-decoration:none;font-size:12px;font-weight:600;' +
    'padding:4px 8px;border-radius:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '#modeltex-bar .mc-grid a:hover{background:rgba(255,255,255,.1);color:#FFFFFF}' +
    '#modeltex-bar .mc-grid a.mc-active{background:rgba(224,138,46,.24);color:#FDE68A}' +

    '#modeltex-family-prefooter{all:initial;display:block;box-sizing:border-box;width:100%;background:#1B2540;' +
    'border-top:2px solid rgba(224,138,46,.45);padding:26px 20px 24px;color:#E2E8F0;' +
    'font:13px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}' +
    '#modeltex-family-prefooter *{box-sizing:border-box}' +
    '#modeltex-family-prefooter .mf-wrap{max-width:1180px;margin:0 auto}' +
    '#modeltex-family-prefooter .mf-head{display:flex;align-items:baseline;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:12px}' +
    '#modeltex-family-prefooter h2{margin:0;font-size:15px;line-height:1.25;font-weight:800;color:#FFFFFF;letter-spacing:.01em}' +
    '#modeltex-family-prefooter .mf-sub{margin:0;font-size:12.5px;color:#94A3B8}' +
    '#modeltex-family-prefooter code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:12px;' +
    'background:rgba(255,255,255,.1);color:#FDE68A;padding:1px 5px;border-radius:4px}' +
    '#modeltex-family-prefooter .mf-links{display:flex;flex-wrap:wrap;gap:4px 8px}' +
    '#modeltex-family-prefooter .mf-links a{color:#CBD5E1;text-decoration:none;font-size:12px;font-weight:600;' +
    'padding:2px 6px;border-radius:4px;transition:background .15s,color .15s}' +
    '#modeltex-family-prefooter .mf-links a:hover{background:rgba(255,255,255,.12);color:#FFFFFF}' +
    '#modeltex-family-prefooter .mf-links a.mf-hub{background:rgba(224,138,46,.22);color:#FDE68A}' +
    '#modeltex-family-prefooter .mf-links a.mf-cur{background:#E08A2E;color:#0F172A}' +

    '#modeltex-id-note{all:initial;display:block;box-sizing:border-box;width:100%;background:#F1F5F9;' +
    'border-top:1px solid #E2E8F0;padding:14px 20px;color:#475569;text-align:center;' +
    'font:12.5px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}' +
    '#modeltex-id-note *{box-sizing:border-box}' +
    '#modeltex-id-note .mi-wrap{max-width:1080px;margin:0 auto}' +
    '#modeltex-id-note a{color:#1B2540;font-weight:600;text-decoration:none}' +
    '#modeltex-id-note a:hover{text-decoration:underline}' +
    '@media (max-width:720px){#modeltex-bar .mc-tag{display:none}}';

  function buildTopBar() {
    var bar = document.createElement('div');
    bar.id = 'modeltex-bar';
    bar.setAttribute('role', 'navigation');
    bar.setAttribute('aria-label', pt ? 'Navegação da família ModelTeX' : 'ModelTeX family navigation');
    var sorted = packagesByLabel('short');
    var linksHtml = sorted.map(function (p) {
      var cls = isCurrent(p) ? ' class="mc-active" aria-current="page"' : '';
      return '<a href="' + pkgHref(p) + '"' + cls + ' data-q="' + (p.short + ' ' + p.full).toLowerCase() + '">' + p.short + '</a>';
    }).join('');
    bar.innerHTML =
      '<div class="mc-wrap">' +
        '<a class="mc-brand" href="' + hubHref + '">ModelTeX</a>' +
        '<span class="mc-tag">' + (pt ? 'Diagramas para LaTeX e TikZ' : 'Diagrams for LaTeX &amp; TikZ') + '</span>' +
        '<div class="mc-nav">' +
          '<a href="' + hubHref + '">' + (pt ? 'Catálogo' : 'Catalog') + '</a>' +
          '<a href="' + hubHref + 'faq.html">FAQ</a>' +
          '<a href="https://xexeo.github.io/ModelTeX/base/' + (pt ? 'pt/' : '') + '">Base</a>' +
          '<details class="mc-menu">' +
            '<summary>' + (pt ? 'Modelos (' + sorted.length + ') ▾' : 'Models (' + sorted.length + ') ▾') + '</summary>' +
            '<div class="mc-dropdown">' +
              '<input class="mc-search" type="search" placeholder="' + (pt ? 'Filtrar modelos...' : 'Filter models...') + '" aria-label="' + (pt ? 'Filtrar modelos' : 'Filter models') + '">' +
              '<div class="mc-grid">' + linksHtml + '</div>' +
            '</div>' +
          '</details>' +
        '</div>' +
      '</div>';
    var inp = bar.querySelector('.mc-search');
    var items = bar.querySelectorAll('.mc-grid a');
    if (inp) {
      inp.addEventListener('input', function () {
        var q = inp.value.trim().toLowerCase();
        Array.prototype.forEach.call(items, function (a) {
          a.style.display = (!q || a.getAttribute('data-q').indexOf(q) !== -1) ? '' : 'none';
        });
      });
    }
    var det = bar.querySelector('.mc-menu');
    if (det) {
      document.addEventListener('click', function (ev) {
        if (det.open && !det.contains(ev.target)) { det.open = false; }
      });
    }
    return bar;
  }

  function buildFamilyPrefooter() {
    var sec = document.createElement('section');
    sec.id = 'modeltex-family-prefooter';
    sec.setAttribute('aria-label', pt ? 'A família ModelTeX' : 'The ModelTeX family');
    var linksHtml = '<a class="mf-hub" href="' + hubHref + '">ModelTeX</a>' +
      packagesByLabel('short').map(function (p) {
        var cls = isCurrent(p) ? ' class="mf-cur" aria-current="page"' : '';
        return '<a href="' + pkgHref(p) + '"' + cls + '>' + p.short + '</a>';
      }).join('');
    sec.innerHTML =
      '<div class="mf-wrap">' +
        '<div class="mf-head">' +
          '<h2>' + (pt ? 'Família ModelTeX' : 'ModelTeX Family') + '</h2>' +
          '<p class="mf-sub">' + (pt
            ? 'Todos os modelos compartilham o núcleo <code>modeltex-base</code> (OMG DD 1.1).'
            : 'All models share the common <code>modeltex-base</code> (OMG DD 1.1) core.') + '</p>' +
        '</div>' +
        '<div class="mf-links">' + linksHtml + '</div>' +
      '</div>';
    return sec;
  }

  function buildIdNote() {
    var div = document.createElement('div');
    div.id = 'modeltex-id-note';
    var defaultText = pt
      ? 'Por <a href="https://xexeo.net" target="_blank" rel="noopener">Geraldo Xexéo</a>, Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro. Parte da família <a href="' + hubHref + '">ModelTeX</a> (código aberto, LPPL 1.3c). Declaração de uso de IA: pacotes e documentação bilíngue desenvolvidos com auxílio de IA.'
      : 'By <a href="https://xexeo.net" target="_blank" rel="noopener">Geraldo Xexéo</a>, Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro. Part of the <a href="' + hubHref + '">ModelTeX</a> family (open source, LPPL 1.3c). Declaration of AI use: packages and bilingual documentation developed with AI assistance.';
    div.innerHTML = '<div class="mi-wrap">' + (customNote || defaultText) + '</div>';
    return div;
  }

  function mount() {
    if (document.getElementById('modeltex-chrome-loaded')) { return; }
    var marker = document.createElement('meta');
    marker.id = 'modeltex-chrome-loaded';
    (document.head || document.documentElement).appendChild(marker);

    var style = document.createElement('style');
    style.id = 'modeltex-chrome-style';
    style.textContent = css;
    (document.head || document.documentElement).appendChild(style);

    // Remove legacy static duplicates so the central component is the single source of truth.
    Array.prototype.forEach.call(document.querySelectorAll('.mtx-bar, #modeltex-bar, section#family, .ai-note'), function (el) {
      if (el.parentNode) { el.parentNode.removeChild(el); }
    });

    // 1. Sub-header bar right below #xexeo-topbar (shown on both root hub and package pages)
    var bar = buildTopBar();
    var xTop = document.getElementById('xexeo-topbar');
    if (xTop && xTop.parentNode) {
      xTop.parentNode.insertBefore(bar, xTop.nextSibling);
    } else if (document.body.firstChild) {
      document.body.insertBefore(bar, document.body.firstChild);
    } else {
      document.body.appendChild(bar);
    }

    // 2. Family pre-footer + identification note right before #xexeo-footer
    var pref = buildFamilyPrefooter();
    var note = buildIdNote();
    var xFoot = document.getElementById('xexeo-footer');
    if (xFoot && xFoot.parentNode) {
      xFoot.parentNode.insertBefore(pref, xFoot);
      xFoot.parentNode.insertBefore(note, xFoot);
    } else {
      document.body.appendChild(pref);
      document.body.appendChild(note);
    }
  }

  if (document.body) { mount(); } else { document.addEventListener('DOMContentLoaded', mount); }
})();
