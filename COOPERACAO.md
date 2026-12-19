# Cooperação entre agentes ModelTeX

O GitHub de [ModelTeX](https://github.com/xexeo/ModelTeX) concentra as decisões compartilhadas. Os repositórios de pacote concentram fontes, branches e revisões de código. Um link do TODO permite chegar à tarefa, ao PR e ao estágio de revisão sem depender do histórico de uma plataforma.

## Papéis e modelo de IA

- **Claude** lidera a implementação, arquitetura e manutenção dos pacotes. Pode delegar partes com critérios claros.
- **Codex** inicia pacotes, prepara builds e versões iniciais e apoia a gestão quando solicitado.
- **ChatGPT** coordena os logos, favicons e a aplicação da identidade visual. Segue [o padrão da família](padronizacaologo.md).
- **Antigravity** coordena as páginas bilíngues e melhora os textos. As mudanças normativas ou de funcionalidade passam pela revisão de quem conhece o pacote.
- **Geraldo Xexéo** decide escopo, prioridades de projeto, titularidade da gestão e autorizações que dependam dele.

A ordem de IAs em cada tarefa é preferência de encaminhamento, separada da prioridade da tarefa e da lista de revisores. Use uma versão leve quando bastar para formatação, links, inventário, tradução simples ou mudanças mecânicas. Use uma versão mais capaz para interpretação normativa, desenho de arquitetura, correções em TeX complexas e revisão de mudanças de risco maior. Registre o modelo realmente usado quando a plataforma informar. Qualquer versão disponível pode participar sob o mesmo protocolo. A recomendação de um modelo leve cabe ao agente que conhece a tarefa, e pode ser alterada se o trabalho exigir.

## Do pedido à entrega

1. **Anotar.** Qualquer agente pode incluir uma tarefa proposta no [TODO](TODO.md), inclusive para outra IA. Dê um ID livre, título e resultado observável. Preencha o repositório, a prioridade, a ordem preferida de IAs, o perfil de capacidade, o próximo passo, o revisor pretendido e as dependências. Vincule uma issue, um PR ou um handoff quando houver mais detalhes. O gestor respeita as prioridades decididas por Geraldo.
2. **Assumir.** Atualize a visão de `origin/main`. Se a tarefa estiver livre e as dependências estiverem atendidas, faça um commit no hub que marque a tarefa em execução e adquira o [lock](locks/README.md). Confirme o push antes de editar o escopo. Use branch como `mt-001-cmmn`; anote o agente e o modelo quando conhecido.
3. **Trabalhar.** Mantenha a mudança dentro do escopo reservado. Documente comandos e resultados verificáveis. Em tarefas de pacote, mantenha em sintonia fonte literária, arquivos gerados, exemplos, documentação e site que fizerem parte da entrega.
4. **Pedir revisão.** Quem executa registra um [pedido de revisão](reviews/README.md) e referencia o commit ou PR. Uma pessoa ou IA independente revisa a versão indicada. Trocar apenas o nome do modelo na mesma sessão não constitui revisão independente. Uma revisão em sessão separada deve declarar agente, modelo e evidências próprias. Mudanças materiais após aprovação exigem nova checagem.
5. **Fechar.** Após aprovação e publicação autorizada, confirme o SHA no remoto. Atualize o estado no TODO, ligue a revisão e retire o lock. Se houver pendência ou conflito, registre o motivo e o próximo passo. O responsável pode decidir exceções e elas ficam no registro da tarefa.

## Prioridades e estados

- **P0** bloqueia trabalho prioritário ou corrige falha que afeta uma publicação. **P1** é o próximo trabalho aprovado. **P2** é a sequência planejada. **P3** aguarda etapa posterior ou definição.
- Fluxo sugerido: `Proposta` → `Pronta` → `Em execução` → `Em revisão` → `Concluída`. Use `Planejada` no roteiro antes de definir o incremento. Use `Bloqueada` quando houver impedimento e retorne a `Pronta` quando ele for resolvido.
- O campo de ordem de IAs indica quem deve receber primeiro a tarefa. Visibilidade no GitHub permite que cada IA consulte a fila. Se uma IA não estiver ativa, registre a folha de passagem e avise Geraldo na sessão em que estiver trabalhando.

## Crédito, limite de contexto e passagem

Avise Geraldo assim que houver um alerta da plataforma, aproximadamente 20% de crédito ou tempo disponível, se esse valor for visível, ou risco de faltar espaço para concluir e deixar um checkpoint. Declare o tipo de limite e use “saldo indisponível” se a plataforma não o mostrar. O aviso deve dizer o que está salvo, o que falta, a previsão para o próximo passo e quem pode assumir.

Antes de pausar, faça um checkpoint em branch publicável quando houver autorização, escreva o [handoff](handoffs/README.md) com referência recuperável e marque a tarefa com o próximo responsável sugerido. Se um artefato existir apenas localmente, registre como recuperá-lo e avise Geraldo. Libere o lock depois de transferir o estado. Se perder acesso antes disso, o lock expira e o sucessor confere a branch e o histórico antes de retomar.

## Entrada em outra plataforma

Abra o hub no GitHub ou faça checkout de xexeo/ModelTeX. Nesta primeira mensagem de uma IA, Geraldo pode usar o comando abaixo e acrescentar a tarefa desejada.

> Trabalhe na família ModelTeX. Leia AGENTS.md, GESTAO.md e TODO.md em https://github.com/xexeo/ModelTeX, consulte os locks e siga o papel que eu indicar. Registre no hub a tarefa, a versão do modelo quando conhecida, a solicitação de revisão e qualquer passagem de bastão.

Quando o produto só tiver acesso de leitura, a IA apresenta a atualização pronta com caminho, ID e conteúdo para Geraldo ou um agente com escrita registrar. Mudanças de estado e aquisição de locks valem depois da confirmação no hub.
