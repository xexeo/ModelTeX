# Programação literária na família ModelTeX (OMG DD 1.1)

Esta seção rege o trabalho de migração e desenvolvimento em todos os módulos da família ModelTeX sobre o núcleo `modeltex-base` (v0.6.1+, OMG Diagram Definition 1.1) e o front-end `modeltex-basic`. Mantenha o arquivo `.dtx` como fonte única do manual, dos exemplos, dos testes e da implementação distribuída.

Consulte [OMGDD.md](OMGDD.md) para os contratos do núcleo (`DC`/`DI`/`DG`), as fábricas públicas (`\ModelTeXDefineShapeCommand`, `\ModelTeXDefineConnectorCommand`, `\ModelTeXResolveEndpoint`) e os exemplos de migração.

### Ordem de trabalho

1. **Especifique no manual.** O manual deve ter pelo menos quatro fases, cada uma com possivelmente múltiplas seções: a primeira é uma introdução ao pacote, a segunda é uma introdução aos modelos já com exemplos, a terceira é o manual propriamente dito (com seção dedicada de verificação) e a quarta é o código comentado. Apresente o problema, os conceitos e a divisão de responsabilidades. Antes de escrever a implementação, descreva o contrato do comportamento novo ou alterado, as entradas e saídas, as opções e seus valores padrão, o escopo do estado e os diagnósticos. Antecipe casos-limite e a interação com os comandos existentes.
2. **Escreva os exemplos.** Para cada tipo de diagrama do pacote, mostre no manual o código LaTeX e a figura que ele efetivamente produz. Inclua um exemplo mínimo e um exemplo complexo que combine os recursos do tipo de diagrama. **Em todo manual e em toda página web, inclua pelo menos um exemplo estritamente preto e branco (fundo branco e primeiro plano preto, sem nenhuma outra cor, usando `[monochrome]` ou `\ModelTeXSetStyle`)** para demonstrar uso pronto para impressão acadêmica. Use exemplos intermediários quando ajudarem a entender uma técnica ou opção. Cubra também os comandos e opções na referência com exemplos de uso. Intercale trechos curtos de código, explicações e figuras e indique quais linhas ou opções produzem os efeitos observados.
3. **Escreva e rode os testes antes da implementação.** Dê aos testes uma seção própria no manual. Para cada teste, explique a preparação, a execução, o resultado esperado e o que uma falha demonstraria. Extraia os testes do `.dtx` por DocStrip para um arquivo de texto executável como LaTeX, por exemplo `modeltex-<pacote>-tests.tex`. Reserve uma guarda distinta da guarda que gera o `.sty`. Registre o resultado na versão de partida e confirme que o teste novo detecta a lacuna prevista quando o comportamento ainda precisa ser implementado.
4. **Escreva a implementação por último.** Antes de cada rotina nova ou pequeno conjunto coeso de comandos, explique por que existe, como funciona, quem o chama, quais rotinas chama e como deve ser usado. Para um auxiliar privado, exemplifique o caminho pela API pública que o aciona. Mantenha a explicação junto ao código no `.dtx`. Use os arquivos extraídos como produtos de geração.
5. **Verifique a entrega.** Regenere os produtos DocStrip, execute os testes e compile o manual e os exemplos com pdfLaTeX e LuaLaTeX. Confira as figuras produzidas e a correspondência com os trechos publicados. Registre os comandos utilizados e os resultados.

### Escopo em TeX e PGF/TikZ

O estado de uma figura deve acabar com o grupo da figura. Use atribuições locais para opções, registros, contadores e estilos de instância. Quando a duração do estado precisar ser maior, explique o proprietário, o tempo de vida e a razão no contrato. Nomeie rotinas privadas com prefixo do pacote e mantenha chaves PGF em famílias próprias. Use estilos de nome explícito, com prefixos do pacote, e aplique-os nas figuras que os solicitam. Ao mexer em estado ou estilos compartilhados, teste duas figuras sucessivas com opções diferentes e uma figura TikZ comum no mesmo documento. Isso permite verificar vazamento de opções, nomes e estilos entre usos.

### Critérios de qualidade do código

- **Contrato verificável.** Toda rotina pública deve ter um propósito preciso e uma explicação de quem a chama. Descreva efeitos sobre o estado, a precedência de opções e o comportamento em caso de erro. Faça os nomes refletirem o vocabulário do modelo ou da notação correspondente.
- **Responsabilidade e reuso.** Separe a interpretação do modelo, a construção da vista, o cálculo do layout e a emissão TikZ. Reuse as rotinas existentes sempre que preservarem o contrato. Fatore no nível compartilhado apenas o comportamento comum e documente quais pacotes passam a chamá-lo. Escolha a menor abstração que deixa o fluxo de chamadas legível.
- **Compatibilidade e falhas.** Exercite os pontos reais de entrada, incluindo documentos existentes. Preserve o significado de opções, rótulos e âncoras ao mover o código para a nova camada. Valide referências e dados antes de desenhar quando a arquitetura permitir e use diagnósticos que identifiquem o elemento e a condição encontrada.
- **Expansão e composição.** Explique onde os argumentos precisam ser expandidos, preservados como tokens ou congelados para execução posterior. Teste valores com grupos, vírgulas e comandos LaTeX onde a interface os aceite. Verifique a convivência das bibliotecas e a repetição de figuras com os mesmos identificadores.
- **Evidência de revisão.** Confira cada regra nova com um teste observável e cada exemplo com sua figura. Use comparações que verifiquem o resultado relevante. Uma compilação é evidência de que o arquivo é processável, enquanto a ordem das chamadas, a posição de um elemento ou o conteúdo de um rótulo podem exigir uma asserção própria.

---

### Leitura obrigatória antes de iniciar qualquer repositório

Antes de criar ou alterar qualquer módulo da família ModelTeX, leia **sempre** no hub (`ModelTeX`):

1. `AGENTS.md` (este documento);
2. `OMGDD.md` (contratos `DC`/`DI`/`DG` do `modeltex-base`);
3. `padronizacaologo.md` (padrão visual de `favicon.svg` e `logo.svg`, incluindo fonte e brilho dourado `#E08A2E` no canto superior direito);
4. `TODOLIST.md` (backlog compartilhado com outras IAs);
5. Um site de referência completo do padrão ModelTeX, por exemplo `packages/flowchart/docs/index.html`, `packages/flowchart/docs/pt/index.html` e `packages/flowchart/docs/style.css`.

### Coordenação no monorepositório

1. A raiz `xexeo/ModelTeX` é a fonte canônica depois da aprovação da migração. Antes do merge, trabalhar na branch `migration/monorepo`; para desenvolvimento normal, criar branches curtas `feature/<slug>-<assunto>` ou `fix/<slug>-<assunto>`. Nunca criar submódulos Git nem repositórios encaixados. Use worktrees/cópias independentes em C:\GitHub para agentes simultâneos.
2. Um modelo por vez: conferir backlog e issues/PRs, reservar a tarefa por um mecanismo explícito de coordenação, anunciar o início e trabalhar somente em `packages/<slug>/`. Não remover a linha do backlog no main nem fazer push direto no main para reservar tarefa.
3. Pacote novo: criar diretório `packages/<slug>/`, símbolo, logo, README em cada subpasta, documentação EN/PT, .dtx/.ins, testes e exemplos. Incluir uma entrada WIP no manifesto `packages.yml`. O gerador `tools/build_site.py` deriva cards e contadores nas duas línguas e as barras padrão. O site canônico será `https://xexeo.github.io/ModelTeX/<slug>/`. Não criar Pages individuais.
4. Um PR contém mudanças no módulo, manifesto e documentação afetada; mantenha o mesmo nome de pacote e os contratos de API. `modeltex-base.dtx` é a fonte única de base e basic. Multiview é opcional, sem dependências reversas. Ao alterar base ou ferramentas comuns, executar regressões de todos os dependentes.
5. Antes do merge, verificar os dois motores, os artefatos e o catálogo/site. Tags de release são qualificadas por módulo. Consultar `migration/MIGRACAO_MONOREPO.md` para organização, migração, publicação e retirada dos antigos repositórios. Não alterar o Pages de produção nem excluir repositórios antes da aprovação explícita.
6. Orientações locais em `packages/<slug>/AGENTS.md` complementam as regras centrais. Durante a migração, instruções legadas que mandem criar repositórios separados, fazer push para repositórios antigos ou editar o hub por fora não se aplicam; histórico preservado no Git. As regras de literate programming, OMG DD e verificação permanecem obrigatórias.

### Padrão obrigatório de `README.md`

- **Raiz do repositório:** todo `README.md` na raiz de um módulo ModelTeX **deve exibir o `logo.svg` do pacote** no topo (por exemplo `<p align="center"><img src="logo.svg" alt="ModelTeX-<pacote> logo" width="440"></p>`).
- **Todas as subpastas:** toda subpasta versionada do módulo (`docs/`, `docs/pt/`, `examples/`, `scripts/`, etc.) **deve possuir seu próprio `README.md`** descrevendo de forma concisa seu conteúdo e finalidade.

### Padrão obrigatório das páginas web (`docs/`)

- **Versionamento semântico (`vx.y.z`):**
  - **Atualização de manual, quick-reference ou página web** (sem alteração de código `.sty`): incrementar a revisão de patch **`vx.y.<z+1>`** (ex.: `v0.2.0` → `v0.2.1`).
  - **Atualização de código** (macros, opções, estilos ou correções no `.dtx`/`.sty`): incrementar a revisão minor **`vx.<y+1>.0`** (ou `vx.<y+1>.z`).
  - Manter a versão sincronizada em `\ProvidesPackage` (fonte única lida automaticamente por `tools/catalog_loader.py`), badges HTML, capa do manual e `quickref.pdf`.
- **Manifesto por pacote (`packages/<slug>/package.json`) e catálogo automático:** todo pacote declara seus metadados de catálogo (`short`, `category`, `accent`, `state`, `en`/`pt` `title`, `description`, `tags`, `status_label`) em `packages/<slug>/package.json`. A versão é extraída automaticamente do `\ProvidesPackage`/`\ProvidesExplPackage` do `.dtx`, e `logo.svg` é copiado automaticamente no build. A cada push em `main`, `.github/workflows/publish-pages.yml` executa `tools/build_site.py --strict` para gerar estaticamente o catálogo principal (`index.html`, `pt/index.html`), atualizar `modeltex-chrome.js` e emitir `catalog.json` para consumo dinâmico. Se precisar sincronizar o `packages.yml` legado para scripts auxiliares, execute `python tools/migrate_to_package_json.py --sync-yml`.
- **Template único da família (obrigatório para toda página nova ou atualizada):** siga exatamente o formato canônico de `packages/ovm/docs/` e `packages/archimate/docs/` nas duas línguas (`docs/index.html` e `docs/pt/index.html`): barra superior fixa branca (`<header class="site-header">` com `favicon.svg`, nome `ModelTeX-<slug>`, links de seção, pílula `ModelTeX` e seletor de idioma `EN`/`PT-BR` com bandeiras), hero claro centralizado (`<section class="hero">` com `.hero-logo-wrap`, `.badges`, `<h1>`, `.lead` e `.cta-row` — **nunca** usar banner escuro com gradiente), seções alternadas (`#overview`, `#examples` com `<details class="mtx-code-box">`, `#install`, `#quick-reference`, `#references`), folha `style.css` dedicada e os três scripts de chrome (`header.js`, `modeltex-chrome.js`, `footer.js`). Consultar `WEB_AND_MANUAL_STANDARD.md`.
- **Botões após a explicação:** coloque GitHub, Manual, Referência rápida e ModelTeX, nessa ordem, imediatamente após a explicação e antes do corpo. Use os destinos do pacote e do idioma correspondente. A referência rápida pode ser um PDF, uma página dedicada ou uma seção da página.
- **Rodapés:** depois do corpo, apresente o rodapé da família ModelTeX e em seguida o rodapé Geraldo Xexéo.
- **Chrome compartilhado:** carregar ao final do `<body>`, com `defer`:
  - `https://xexeo.github.io/assets/header.js`
  - `https://xexeo.github.io/ModelTeX/assets/modeltex-chrome.js`
  - `https://xexeo.github.io/assets/footer.js`
- **Exemplo monocromático obrigatório:** ao lançar o pacote, tanto o manual (`docs/manual.pdf`) quanto as páginas EN e PT-BR devem exibir pelo menos um exemplo estritamente preto e branco (`[monochrome]`, fundo branco e primeiro plano preto, sem nenhuma outra cor).
- **Lista de referências e padrões na página web:** ao final do corpo das páginas EN e PT-BR, inclua uma seção de **Referências, Padrões e Ferramentas** (`References, Standards & Tools`) com links que abrem em nova aba (`target="_blank" rel="noopener"`) para padrões acessíveis (OMG, W3C, ISO, ITU-T, etc.), literatura de referência (com links DOI quando existirem) e ferramentas/sites oficiais relacionados.
- **Inspeção visual obrigatória:** inspecionar visualmente todos os PNGs gerados e a capa (`Page 1`) de `docs/manual.pdf` e `docs/quickref.pdf` antes de publicar.
- **Capa e interior modernos obrigatórios no `.dtx` (`modeltex-doc` + `modeltex-quickref`):** todo arquivo `.dtx` DEVE carregar `\usepackage[interior]{modeltex-doc}`, configurar `\ModelTeXDocSetup{package=<slug>, accent=<HEX>, version=vX.Y.Z, ...}`, chamar `\DeleteShortVerb{\|}` no driver e gerar a capa com `\ModelTeXMakeCover{...}` (nunca sobrescrever `docs/manual.pdf` com `\maketitle` cru do `ltxdoc`!). O manual DEVE ser didático e conter referência completa de **todos** os comandos e opções (incluindo variações do mesmo diagrama, sequências de uso quando aplicável e exemplos de cada recurso implementado), além de gerar `docs/quickref.pdf` via `modeltex-quickref.sty`. Consultar `WEB_AND_MANUAL_STANDARD.md` §2.0.
- **Expansão segura de coordenadas (PGF):** nunca escrever `\coordinate (id) at \macro;` nem `shift={\macro}` com macros de coordenadas do `pgfkeys`; usar sempre `\ModelTeXPlaceCoordinate{\macro}{id}` e `\ModelTeXBeginShiftedScope{\macro} ... \ModelTeXEndShiftedScope` (do `modeltex-base` v0.7.1+).
