# Backup histórico e publicação central — 27/12/2026

O monorepositório `xexeo/ModelTeX`, branch `main`, é a fonte canônica. Os repositórios antigos não devem receber novos commits. O backup abaixo é uma preservação histórica, não uma segunda árvore editável.

## Preservação do Git e metadados

A [execução de backup](https://github.com/xexeo/ModelTeX/actions/runs/52152602868) clonou os 110 repositórios com `git clone --mirror`, conferiu as refs anunciadas, executou `git fsck --full`, criou e verificou um bundle por repo e testou a restauração de cada bundle por novo clone mirror e comparação de todas as referências. Foram preservadas 169 refs, inclusive referências extras de 34 repositórios; os 110 heads principais coincidiram com o lock da migração. Exportaram-se os metadados de todos os repositórios (incluindo as configurações Pages), oito registros de issues/PRs e respectivos comentários/revisões/timelines; não foram identificados releases nem objetos Git LFS.

As seis partes foram copiadas para uma [release de rascunho](https://github.com/xexeo/ModelTeX/releases/tag/untagged-144f94291b5f3e6e24a7), preservando uma cópia durável fora da árvore principal. O autor também recebeu uma segunda cópia independente, `ModelTeX-Legacy-Backup-2026-12-27.zip` (137.601.454 bytes), com instruções de restauração, SHA256SUMS e inventário. SHA-256:

```
f64fc28099edbeb063c2d160a44bd27996c4b3f40c65a2cd567081d58bc2a171
```

Os seis ZIPs foram novamente verificados contra os hashes dos artefatos GitHub, os checksums dos tar.gz internos e todos os hashes de arquivos. O backup inclui metadados em JSON; não garante restauração bit a bit da interface histórica do GitHub, de estatísticas, permissões, IDs ou URLs de issues.

As 110 URLs Git das wikis não estavam disponíveis para clonagem. Uma [verificação pública independente](https://github.com/xexeo/ModelTeX/actions/runs/52153481135) constatou que as 110 páginas `/wiki` redirecionam para o repositório respectivo, coerente com wikis nunca inicializadas. O [relatório integral](legacy-wiki-report.json) registra essa evidência; não se deve descrevê-la como recuperação de conteúdo privado de wiki.

O programa de backup e a CI de verificação podem ser consultados na branch operacional [ops/legacy-archive-20261227](https://github.com/xexeo/ModelTeX/tree/ops/legacy-archive-20261227). Não reexecutar a importação original para alterar a árvore atual.

## Publicação integrada

O Pages foi configurado para GitHub Actions (antes estava configurado para main/docs). O [PR #2](https://github.com/xexeo/ModelTeX/pull/2) integrou a declaração de uso de IA, em inglês e português, imediatamente antes da barra da família, e passou no [build e regressão dos dois motores](https://github.com/xexeo/ModelTeX/actions/runs/52152784087). O [deploy de produção](https://github.com/xexeo/ModelTeX/actions/runs/52153379678) passou.

Foi conferido o site real nas duas línguas: 110 cards, 111 links na barra (hub e 110 módulos), nenhum link de card com o caminho legado. As páginas são geradas de `packages.yml` com os diretórios `packages/<slug>/docs/`.

- [Hub EN](https://xexeo.github.io/ModelTeX/)
- [Hub PT-BR](https://xexeo.github.io/ModelTeX/pt/)
- [DFD](https://xexeo.github.io/ModelTeX/dfd/) e [DFD PT-BR](https://xexeo.github.io/ModelTeX/dfd/pt/)

Alterações relevantes em main disparam o build estrito e a publicação automática. O desenvolvimento pode prosseguir em branches próprias, sem depender da aposentadoria administrativa dos repos antigos.

## Aposentadoria dos repositórios antigos

A preservação e o novo site foram verificados. Antes de arquivar ou excluir qualquer repositório antigo, confirmar a decisão do autor e conferir novamente os 110 heads contra o lock para evitar descartar trabalho posterior. A exclusão altera os metadados e URLs históricos nativos, inclusive os endereços web legados; as cópias exportadas são artefatos de preservação, não uma garantia de restauração integral da interface. Não modificar o hub nem repositórios que não constam no lock.
