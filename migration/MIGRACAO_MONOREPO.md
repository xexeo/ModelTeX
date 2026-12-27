# ModelTeX — especificação operacional da migração para monorepositório

**Data:** 2026-12-27 | **Branch:** `migration/monorepo` | **Repositório:** `xexeo/ModelTeX`

## Objetivo e decisões aprovadas

O ModelTeX será um produto distribuído em pacotes LaTeX independentes, mantidos em um repositório Git único. A mudança é organizacional, não uma mudança na arquitetura de OMG DD: cada pacote mantém sua API, seu `.dtx`, `.ins`, `.sty`, testes, manual, licença, exemplos, logo e versão. Não criar submódulos, sub-repositórios Git, cópias editáveis da mesma biblioteca, dependências recíprocas, novas APIs ou alterações funcionais como parte da migração.

A fonte canônica, após aprovação e merge do PR, será `xexeo/ModelTeX`.
Os repositórios individuais serão aposentados depois da validação formal; não serão mantidos como uma segunda fonte editável. O autor aceitou abandonar os endereços web antigos: nenhum alias ou redirecionamento legado é exigido. Preservar o hub em https://xexeo.github.io/ModelTeX/ e seu equivalente em português.

A migração começa em branch isolada do próprio ModelTeX e termina em PR revisável para `main`, **sem merge automático**. Não modificar nem excluir os repositórios antigos durante a construção. Não fazer force-push, squash ou rebase na branch de migração; isso poderia descartar a ancestralidade importada. Não alterar D:\GitHub.

## 1. Estrutura final

```text
ModelTeX/
  AGENTS.md                  # regras obrigatórias de desenvolvimento
  OMGDD.md                   # arquitetura DC/DI/DG
  padronizacaologo.md        # regras visuais
  TODOLIST.md                # backlog e coordenação de agentes
  packages.yml               # manifesto canônico, JSON compatível com YAML
  README.md
  packages/
    README.md
    base/
      modeltex-base.dtx      # fonte de base E basic
      modeltex-base.ins
      modeltex-base.sty
      modeltex-basic.sty
      docs/
      ...
    petri/
      modeltex-petri.dtx
      modeltex-petri.ins
      modeltex-petri.sty
      docs/
      ...
    multiview/
      modeltex-multiview.dtx
      docs/
      ...
    ...                      # demais 107 pacotes
  tools/                     # build, testes, catálogo, publicação
  migration/
    MIGRACAO_MONOREPO.md
    source-lock.json         # SHAs, árvores, commits de importação, refs originais
    README.md
  docs/                      # fonte do hub e chrome compartilhado
    index.html
    pt/index.html
    assets/
  .github/workflows/
  .build/                    # saída local, não versionar
    site/                    # site integrado gerado
    logs/
    dist/
```

Os 110 cards do catálogo foram cruzados com os 110 repositórios públicos de pacotes encontrados sob xexeo, excluindo o hub. O manifesto captura o inventário, o slug, nome do repositório original, branch padrão, categoria, situação e caminho.
Não criar uma pasta `basic/` separada: a inspeção do `modeltex-base.ins` confirma que a mesma fonte `modeltex-base.dtx` gera `modeltex-base.sty` e `modeltex-basic.sty`. Se novos produtos múltiplos forem encontrados, declarar a propriedade de cada arquivo produzido em um inventário, nunca duplicar fonte.

## 2. Workspace Windows e isolamento

Usar PowerShell e Git for Windows atualizado. Trabalhar em uma cópia nova do próprio hub, não um repositório encaixado em outro. A branch remota já existe. Se o caminho estiver ocupado, interromper e pedir autorização antes de mexer nele.

```powershell
$root = 'C:\GitHub'
$dest = Join-Path $root 'ModelTeX-monorepo'
if (Test-Path $dest) { throw "Destino já existe: $dest" }
New-Item -ItemType Directory -Path $root -Force | Out-Null
git clone --branch migration/monorepo https://github.com/xexeo/ModelTeX.git $dest
if ($LASTEXITCODE -ne 0) { throw 'Falha no clone' }
Set-Location $dest
git branch --show-current
git status --short
git remote -v
```

A cópia em C: pode coexistir com as cópias em D:, que permanecem inalteradas. Não copiar `.git` de uma pasta para outra. Não manter duas fontes de desenvolvimento depois do corte. Use branches curtas `feature/<slug>-<assunto>` ou `fix/<slug>-<assunto>` no monorepositório; cada IA trabalha em uma branch ou worktree próprio, por exemplo `C:\GitHub\ModelTeX-worktrees\petri-marking`. Evite worktree compartilhado para agentes simultâneos. O Git compartilhado é seguro para branches independentes, mas não autoriza agentes a fazer alterações concorrentes no mesmo arquivo.

## 3. Migração de código e históricos

A importação é determinística, executada pelo programa `tools/import_packages.py`. Ele não executa códigos dos pacotes, tampouco toca no `main`. Cada fonte pública catalogada é buscada por Git na branch padrão, sem shallow clone; obtém-se o SHA completo do commit e da árvore. O índice temporário começa com a árvore do hub. O programa usa `git read-tree --prefix=packages/<slug>/ <source-tree>` e cria um merge commit com `git commit-tree <new-tree> -p <previous-tip> -p <source-commit>`. Os commits de origem não são reescritos; sua autoria, datas e SHAs continuam válidos.

Após cada importação, comparar `git rev-parse <new-commit>:packages/<slug>` com o SHA da árvore original. No final, verificar a ancestralidade de todos os commits com `git merge-base --is-ancestor`, registrar `migration/source-lock.json` e fazer a atualização local somente quando todas as verificações forem aprovadas. Após nova verificação, publicar somente a branch da migração; em caso de erro não publicar uma árvore parcial. O programa foi testado com dois repositórios sintéticos, cada um com múltiplos commits, antes de executar com os 110 reais.

A execução real importou 110/110 módulos e verificou as árvores e a ancestralidade; o lock foi publicado na branch. A auditoria encontrou 34 repositórios com mais de uma referência anunciada. A etapa de backup antes da exclusão continua obrigatória.

O Git pode mostrar a história do pacote usando o SHA de origem registrado no lock ou o percurso de seus merges; comandos limitados pelo novo caminho podem não apresentar todo o histórico anterior, pois os arquivos estavam na raiz do repositório de origem. Não reescrever históricos apenas para mudar caminhos.

### 3.1 Referências além das branches principais e backup

Preservar o histórico da branch principal não garante a conservação de commits exclusivos de branches antigas, tags anotadas, assets de releases, issues, PRs, configurações Pages, wiki ou objetos Git LFS. O importador inventaria as referências anunciadas pelo remoto e rejeita gitlinks e ponteiros LFS na árvore atual. Antes de excluir qualquer repositório, produzir inventário dessas informações e backup verificável.

Em `C:\GitHub\ModelTeX-legacy-backup\`, fora do novo clone, criar `git clone --mirror` de cada repositório e então `git bundle create <slug>.bundle --all`; executar `git bundle verify` e testar restauração em uma pasta temporária. Guardar o backup em armazenamento redundante, com SHA-256 e manifesto. Expor tags legadas no novo repositório somente após revisão de colisões, preferindo nomes `legacy/<slug>/<tag>`. Branches não incorporadas devem ter sua ancestralidade salva em backup e, quando relevante, ser importadas em refs de arquivo ou commits de merge explícitos. Exportar releases e seus arquivos, issues/PRs e licenças quando necessário. O backup não é outra fonte editável: é arquivo histórico. Não apagar os antigos repositórios enquanto houver informação histórica sem recuperação verificável.

Exemplo de backup operacional (executar depois de uma revisão dos heads, em PowerShell, com Git instalado; não é parte automática do PR):

```powershell
$backup = 'C:\GitHub\ModelTeX-legacy-backup'
if (Test-Path $backup) { throw "Escolha um destino novo de backup" }
New-Item -ItemType Directory -Path $backup | Out-Null
$manifest = Get-Content packages.yml -Raw | ConvertFrom-Json
foreach ($pkg in $manifest.packages) {
    $mirror = Join-Path $backup ($pkg.slug + '.git')
    $bundle = Join-Path $backup ($pkg.slug + '.bundle')
    git clone --mirror ("https://github.com/" + $pkg.repository + ".git") $mirror
    if ($LASTEXITCODE -ne 0) { throw "Clone falhou: $($pkg.slug)" }
    git -C $mirror bundle create $bundle --all
    if ($LASTEXITCODE -ne 0) { throw "Bundle falhou: $($pkg.slug)" }
    git -C $mirror bundle verify $bundle
    if ($LASTEXITCODE -ne 0) { throw "Verificação falhou: $($pkg.slug)" }
}
Get-ChildItem $backup -Filter '*.bundle' | Get-FileHash -Algorithm SHA256 |
    Export-Csv (Join-Path $backup 'sha256.csv') -NoTypeInformation -Encoding UTF8
```

Isso preserva refs e objetos Git disponíveis no remoto, não assets de releases, Git LFS externos nem metadados de issues/PRs. A restauração deverá ser testada e os materiais não-Git exportados antes da aposentadoria.

## 4. Normas para agentes de IA

A raiz é o ponto obrigatório de entrada. Ler `AGENTS.md`, `OMGDD.md`, `padronizacaologo.md`, `TODOLIST.md`, `packages.yml` e a documentação do pacote em questão. `packages/<slug>/AGENTS.md` é opcional e deve complementar as regras comuns, sem duplicá-las nem contradizer o monorepositório. Durante a transição, regras antigas que mandam criar repositórios, publicar Pages individuais ou editar o hub em outra cópia ficam obsoletas para esta branch. Preservar sua versão histórica no Git.

Para uma tarefa: conferir `git status`, confirmar branch e caminho, reservar somente o pacote correspondente no backlog/issue, anunciar início, usar Git pull/fetch e merge apropriado sem rebases destrutivos. Desenvolver em `packages/<slug>/`, não criar sub-repositórios. Manter arquivos de regras centrais imutáveis salvo alteração deliberada. Registrar motivo, testes e evidências. Um agente trabalhando no núcleo deve coordenar mudanças transversais e testar todos os dependentes.

Manter toda a programação literária exigida: quatro partes do manual .dtx, exemplos mínimos e complexos, pelo menos um estritamente monocromático no manual e em cada língua, especificação e testes antes da implementação, código comentado, fontes/extratos DocStrip, pdfLaTeX e LuaLaTeX, UTF-8, verificação de regressões gráficas e escopo local. Não usar XeLaTeX. Mudanças em produtos gerados devem vir do .dtx. Respeitar as normas OMG DD: núcleo DC/DI/DG; notações próprias; Multiview opcional, sem dependências recíprocas nem layout automático.

O `AGENTS.md` central substitui a antiga regra de bootstrap de novo repositório: criar pasta do novo pacote, README/ícones/fontes/site, entrada no manifesto, estado WIP e testes. Um PR cria o pacote completo, atualiza o catálogo e adiciona a página automaticamente. A publicação depende do merge e dos testes. Não usar um commit/push no main como mecanismo de reserva: usar issue/PR ou edição coordenada do backlog.

## 5. Manifesto, dependências e automação

`packages.yml` deve evoluir para ser fonte única do inventário. Campos mínimos: slug, nome, caminho, versão publicada, versão em desenvolvimento quando aplicável, categorias (não exclusivas), status, título/descrição/tags EN e PT, arquivo .ins produtor, lista de produtos, dependências obrigatórias/opcionais, versão mínima, testes, exemplos, manual e URLs geradas. Durante a migração, os campos não auditados não devem ser inventados: marcá-los pendentes, identificar pelos fontes reais (`\RequirePackage`, `\usepackage`, DocStrip, carregadores de bibliotecas) e validar manualmente as exceções. Não inferir dependências de runtime a partir de exemplo ou manual. A topologia das dependências deve ser acíclica entre pacotes; base é núcleo, Basic é produto do mesmo módulo e Multiview é extensão opcional.

Automatizar:
- lint do manifesto: slugs únicos, path seguro, existência, versões, proprietário único de cada .sty, dependências conhecidas, sem ciclos ou dependências recíprocas, licenças;
- gerar fontes via DocStrip em diretórios temporários, comparar produtos com os versionados; não copiar produtos obsoletos globalmente;
- construir em ordem topológica; disponibilizar todos os .sty da branch, usando TEXINPUTS isolado e comprovando `kpsewhich` para evitar TeX instalado antigo;
- separar testes de biblioteca de testes de integração e de regressões visuais; construir manuais e exemplos antes da publicação;
- localizar pacotes afetados por arquivos modificados e dependências transitivas; modificação no base aciona verificação ampla; pacote isolado não exige incremento dos demais;
- centralizar pipelines GitHub Actions reutilizáveis, sem arquivos YAML duplicados por pacote; workflows antigos importados dentro das subpastas não são executados como workflows do hub;
- gerar releases individuais, manifestos de distribuição e o site integrado somente após validação.

## 6. Webpages — fonte, geração, validação e publicação

Esta é uma migração de publicação completa. Cada `packages/<slug>/docs/` continua sendo a fonte do microsite do pacote: index EN, pt/index.html, manual.pdf, galeria PNG/TeX, estilos, logo/favicons, README e referências. Não duplicar a fonte dos sites em `docs/<slug>/`. A raiz `docs/` contém o hub e templates/recursos compartilhados. Gerar uma árvore de site estático separada, por exemplo `.build/site`.

| Recurso | URL canônica |
|---|---|
| Hub EN | https://xexeo.github.io/ModelTeX/ |
| Hub PT | https://xexeo.github.io/ModelTeX/pt/ |
| Petri EN | https://xexeo.github.io/ModelTeX/petri/ |
| Petri PT | https://xexeo.github.io/ModelTeX/petri/pt/ |
| Manual Petri | https://xexeo.github.io/ModelTeX/petri/manual.pdf |
| Multiview EN | https://xexeo.github.io/ModelTeX/multiview/ |
| Barra da família | https://xexeo.github.io/ModelTeX/assets/modeltex-chrome.js |
| Código do pacote | https://github.com/xexeo/ModelTeX/tree/main/packages/petri |

A saída integrada preserva os arquivos e diretórios das páginas de cada pacote, apenas sob o slug. Links relativos dentro do pacote continuam válidos (ex.: pt/index.html -> ../manual.pdf). Reescrever links absolutos anteriores para os novos destinos, incluindo alternates hreflang, canonical, botões, links cruzados, logos, PNGs, arquivos .tex e referências de download. Reescrever links GitHub para paths do novo repositório, incluindo links blob/raw quando apropriados. Não alterar os arquivos binários nem converter PDFs em HTML. Se um manual antigo contém URLs antigas no conteúdo, documentar e corrigir a fonte do manual em uma atualização específica, não adulterar o PDF.

O catálogo EN/PT deve nascer do manifesto, ordenado alfabeticamente, com descrições/tags preservados, status, versões e categorias correspondentes. O total deve ser calculado dos registros e os contadores por categoria/status da classificação real; categorias podem se sobrepor. A barra e pre-footer devem usar a mesma fonte de dados e reconhecer o pacote pela nova URL `/ModelTeX/<slug>/`. Manter cabeçalho/rodapé pessoal já compartilhados em `https://xexeo.github.io/assets/header.js` e `footer.js`. Não copiar os scripts pessoais para cada pacote. O chrome do ModelTeX passa a ser servido pelo próprio site integrado, inclusive durante preview.

### 6.1 Teste local, preview e controle de qualidade

1. Construir o site em diretório vazio. Nenhuma escrita em repositórios individuais. Verificar que os 110 microsites foram copiados, e que existem os índices EN/PT, PDFs e logos apropriados a cada status.
2. Verificar a resolução de links internos (href, src, poster, CSS url, alternates e âncoras relativas). Desconsiderar mailto/tel/data/URLs externas da validação local; conferir externas em execução separada. Identificar caminhos antigos `/ModelTeX-<slug>/` e links a repositórios antigos ainda presentes em HTML/JS/CSS. Exibir arquivo e caminho, sem suprimir falhas.
3. Verificar **em ambas as línguas** a ordem de navegação e os 110 cards; consistência de contadores, títulos, textos, status e links; um exemplo preto e branco; referência completa, links DOI e ferramentas; imagens e snippets.
4. Abrir a saída local utilizando servidor HTTP que respeite o prefixo `/ModelTeX/`, não file://. A execução local recomendada é `python tools/build_site.py --output .build/preview/ModelTeX --preview --strict` seguida de `python -m http.server 8765 --directory .build/preview`; visitar `http://localhost:8765/ModelTeX/`. Inspecionar visualmente ao menos a home EN/PT, base, petri, multiview, flowchart, uml, e depois realizar amostragem de todas as demais páginas, com screenshots de desktop e viewport móvel. Validar a seleção do idioma e o destaque na barra padrão.
5. Comparar hash dos PDFs e imagens copiados com os originais. Fazer comparações visuais de figuras geradas quando reconstruir manuais; a transferência de arquivos não prova equivalência funcional.
6. Publicar somente um preview de PR/artefato, não o Pages de produção. A produção deverá ser gerada via um único workflow Pages do hub na branch `main`, com permissão mínima e branch de ambiente restrita. Só alterar o GitHub Pages de branch /docs para GitHub Actions depois da aprovação do PR e da validação da saída estática. Manter o site atual durante a migração.
7. Não criar aliases; o autor aceitou que URLs antigas de projeto serão abandonadas. Atualizar links e botões do ecossistema conhecidos para o novo endereço antes da aposentadoria. Referências externas antigas deixarão de funcionar após a retirada dos repositórios.

## 7. Testes do código e da distribuição

Fase A: comparar cada árvore importada e a ancestralidade original. Já executada com 110/110, no GitHub Actions. Fase B: validar organização, duplicações e dependências e construir todo o site integrado e verificar links, PDFs e as duas línguas. Fase C: executar um build de referência com a mesma revisão de base e dependências (sem mudar as notações); extrair .ins, executar testes positivos e negativos, compilar exemplos, manuais e testes em pdfLaTeX e LuaLaTeX. Comandos com `-interaction=nonstopmode -halt-on-error -no-shell-escape`, timeout, logs por pacote/motor, sem arquivos gerados misturados entre os pacotes/motores. Pacotes com falhas pré-existentes devem ser registrados e tratados separadamente, não mascarados. Confirmar dependências realmente carregadas; não usar XeLaTeX. 
Fase D: executar regressões selecionadas de compatibilidade entre pacotes e figuras TikZ; inspecionar exemplos de publicação e relatórios. Fase E: checar artefatos distribuíveis e instalar em árvore TeX temporária limpa, compilando exemplos fora do monorepositório. Um pacote que passa em pdfLaTeX mas não LuaLaTeX não está completamente verificado.

O relatório deve indicar matriz por pacote: origem, árvore exata, testes, motor, páginas, links, manual, versão, pendências e eventual justificativa. Nenhuma declaração ampla de sucesso quando ainda houver jobs em execução ou falhas.

## 8. Versionamento e CTAN

Os pacotes não precisam ter a mesma versão. Preservar versões públicas antigas, não incrementar automaticamente durante mera transferência. Usar tags qualificadas como `base-v0.8.2`, `petri-v1.2.0` e `multiview-v0.1.1`, sem tags globais ambíguas. Um manifesto de release descreve versões e SHAs, dependências mínimas, arquivos distribuídos, licença, notas de versão e hashes. A distribuição pode gerar um ZIP por pacote ou um bundle ModelTeX/TDS conforme as regras de CTAN; não acoplar a granularidade da distribuição à organização do Git. Pacotes gerados de uma fonte comum, como Base e Basic, são um módulo de construção e podem ter produtos distintos. Avaliar a política de CTAN antes de modificar identificadores ou submissões; preserve `\usepackage{modeltex-...}`.

## 9. PR, corte e aposentadoria

- Criar PR **draft** `migration/monorepo -> main`, com esta especificação, lista de importações e relatório de CI; evitar squash/rebase para preservar a ancestralidade. Mantê-lo draft enquanto persistirem falhas ou não forem verificados sites e publicação.
- Revisar todos os checks; obter aprovação explícita do autor; coordenar pausa curta de alterações nos antigos repositórios.
- Comparar os heads dos 110 originais com o lock; se houver mudanças após a captura, incorporar somente o delta correspondente ao monorepo preservando sua ancestralidade, revisar novamente. Não perder commits escritos por outras IAs durante a migração.
- Registrar backups e referências adicionais conforme §3.1, versões/tags/metadata. Verificar URLs novas, testar o preview e definir a operação de Pages única. Mergear apenas via merge commit (não squash/rebase).
- Depois da publicação verificada de `main`, atualizar clones/documentação de desenvolvimento, tornar monorepo fonte exclusiva e cessar edição dos antigos. Retirar os repositórios antigos somente por decisão explícita do autor após verificação dos backups. A exclusão é irreversível em termos operacionais e não faz parte do PR. Não manter aliases nem espelhos editáveis.
- Rollback pré-merge: abandonar/fechar PR ou preservar branch de diagnóstico, sem tocar em produção. Pós-merge: recuperar a árvore do hub anterior com commit de reversão e reativar a publicação original se ainda disponível; não usar force-push. Verificar antes de qualquer exclusão que o cenário de recuperação pós-aposentadoria possui backups reais.

## 10. Governança depois da migração

A raiz contém a orientação para todas as IAs; cada pacote delimita responsabilidade e possui sua documentação. Usar branches curtas e PRs independentes, com revisão de mudança em código compartilhado. O manifesto substitui a manutenção manual do inventário do hub e das barras. Manter uma única lista de tarefas do projeto e issues rotuladas por pacote/status. Regras de arquitetura e testes são compartilhadas; sem dependência recíproca. Evitar long-lived branches que congelam todos os módulos, usar tags por pacote e releases coordenados se necessário.

## 11. Referências técnicas e rastreabilidade

- [Git internals: git-read-tree](https://git-scm.com/docs/git-read-tree) e [git-commit-tree](https://git-scm.com/docs/git-commit-tree).
- [Git bundle: backup e verificação](https://git-scm.com/docs/git-bundle).
- [GitHub Pages: publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
- [GitHub Actions: billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage) — runners padrão gratuitos para repositórios públicos.
- [ModelTeX AGENTS.md](../AGENTS.md), [OMGDD.md](../OMGDD.md), [padrão visual](../padronizacaologo.md), [backlog](../TODOLIST.md), [manifesto](../packages.yml) e [lock](source-lock.json).
- [LaTeX3 development repository](https://github.com/latex3/latex3) e [PGF/TikZ](https://github.com/pgf-tikz/pgf), exemplos de gestão modular centralizada.
- Potvin, R., & Levenberg, J. (2016). Why Google stores billions of lines of code in a single repository. *Communications of the ACM, 59*(7), 78–87. https://research.google/pubs/why-google-stores-billions-of-lines-of-code-in-a-single-repository/

```bibtex
@article{potvin2016monorepo,
  author       = {Potvin, Rachel and Levenberg, Josh},
  title        = {Why {Google} Stores Billions of Lines of Code in a Single Repository},
  journaltitle = {Communications of the ACM},
  year         = {2016},
  volume       = {59},
  number       = {7},
  pages        = {78--87},
  url          = {https://research.google/pubs/why-google-stores-billions-of-lines-of-code-in-a-single-repository/}
}
```

## 12. Evidências da execução da branch

- [Importação de 110 módulos e verificação da ancestralidade](https://github.com/xexeo/ModelTeX/actions/runs/52125774875): concluída.
- [Normalização de 128 arquivos Markdown e auditoria de 112 produtos](https://github.com/xexeo/ModelTeX/actions/runs/52127616922): concluída; 112 nomes de produtos únicos, sem dependências literais de produtos inexistentes. Não equivale à análise semântica de dependências.
- [Site estático integrado](https://github.com/xexeo/ModelTeX/actions/runs/52127334743): 222 HTML; manuais BPMN/UML receberam cópia oficial byte a byte sob manual.pdf na saída.
- [Renderização com Chromium em desktop e mobile](https://github.com/xexeo/ModelTeX/actions/runs/52128153296): concluída em dez cenários; hub EN/PT, Petri EN/PT, Multiview, Flowchart, UML, BPMN e dois cenários responsivos.
- [Verificação de mudanças nos repositórios de origem](https://github.com/xexeo/ModelTeX/actions/runs/52128377515): nenhuma divergência na execução; repetir imediatamente antes do merge.
- [Matriz de compilação corrigida](https://github.com/xexeo/ModelTeX/actions/runs/52127890651): 11/12 jobs aprovados; o único documento com falha foi o manual de Dimensional em pdfLaTeX. [Reteste específico após a correção](https://github.com/xexeo/ModelTeX/actions/runs/52128895494): aprovado. Os demais documentos do shard passaram. Na matriz original, os dois drivers DFD `ex-gane.tex` e `ex-yourdon.tex` foram excluídos por dependerem do livro local; seus fontes originais foram subsequentemente incorporados em `packages/dfd/examples/`, os drivers passaram a usar caminhos relativos e a exclusão foi removida. Os ajustes de UTF-8 no manual de Quadrants e Dimensional não mudam as macros distribuídas.
- [PR #1](https://github.com/xexeo/ModelTeX/pull/1): autor aprovou a integração condicionada à portabilidade do checkout.

### Autossuficiência do checkout

Os fontes, exemplos, módulos e ferramentas de build devem estar no checkout; referências bibliográficas e normativas podem permanecer externas. TeX Live e demais ferramentas de desenvolvimento são pré-requisitos do ambiente, não arquivos proprietários dos livros. Os dois diagramas DFD foram copiados dos fontes originais do autor (proveniência em `packages/dfd/examples/README.md`). `tools/check_portability.py` audita caminhos TeX literais, gitlinks, links simbólicos externos, ponteiros Git LFS e disponibilidade dos produtos ModelTeX; o verificador compila em cópias isoladas sem herdar TEXINPUTS/LUAINPUTS externos. A auditoria não é prova de todos os caminhos construídos dinamicamente por macros; a compilação dos drivers, testes e manuais complementa o exame estático. O autor autorizou o merge na condição de autossuficiência, exclusivamente por merge commit.

- [Auditoria de portabilidade e DFD em pdfLaTeX/LuaLaTeX](https://github.com/xexeo/ModelTeX/actions/runs/52151314468): 3/3 jobs aprovados. Auditoria de 1.079 fontes TeX, 112 estilos e 3.299 caminhos versionados, zero ocorrências. Em cada motor, 1 extração DocStrip e 4 documentos/testes DFD (incluindo os dois diagramas do livro) aprovados sem exceção.
- [Conferência final de históricos, heads e site integrado](https://github.com/xexeo/ModelTeX/actions/runs/52151392695): aprovada; 110 árvores importadas e históricos preservados, nenhum head de origem alterado e build estrito do hub concluído.
- [Regressão integral após a inclusão das figuras](https://github.com/xexeo/ModelTeX/actions/runs/52151312140): 12/12 jobs aprovados, todos os 110 módulos verificados com pdfLaTeX e LuaLaTeX, sem exclusões dos drivers DFD.

## 13. Corte e preservação histórica concluídos

Consulte [LEGACY_BACKUP.md](LEGACY_BACKUP.md) para os backups completos do Git, o inventário de metadados, as verificações e a publicação integrada. O desenvolvimento já ocorre em `main` e branches de curtas de desenvolvimento. A aposentadoria dos repositórios antigos permanece uma operação administrativa separada, condicionada à decisão do autor e a nova verificação dos heads.
