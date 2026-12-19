# Locks cooperativos

Cada lock é um Markdown temporário em `locks/<repositorio>--<escopo>.md`. Use o ID do repositório em minúsculas e um escopo curto. O campo Caminhos descreve os arquivos ou prefixos reais. Uma reserva de diretório também cobre seus descendentes. `repo` cobre a árvore inteira. Se houver sobreposição, negocie a divisão ou espere a liberação.

## Aquisição, renovação e liberação

1. Leia o `origin/main` mais recente do hub e compare a tarefa e os caminhos contra **todos** os locks sobrepostos. No seu checkout limpo de coordenação, parta desse SHA. A tarefa e o lock podem ser atualizados no mesmo commit.
2. Crie ou renove o arquivo, faça commit e tente um **push normal** para `main`. Confirme que a mudança está no remoto antes de editar o pacote. Dois agentes que partirem do mesmo SHA concorrem pelo mesmo avanço de `main`. Se um push for rejeitado, sincronize e reavalie tarefa, token e sobreposição. Refaça a aquisição sobre o estado novo apenas se ela ainda for válida.
3. Registre a hora UTC de expiração. Use até duas horas como padrão e renove antes de expirar se continuar editando. Ao retomar uma sessão, releia o lock e confira seu token. Um lock vencido ou removido exige nova aquisição.
4. Para liberar, remova o arquivo em um commit normal depois de verificar se o token remoto ainda corresponde à sua reserva. O dono ou o gestor designado pode liberar. Geraldo pode mandar apagar um lock. Se a reserva estiver vencida, o próximo agente pode removê-la ou substituí-la, deixando o contexto de retomada no TODO. As remoções ficam no histórico Git.
5. Se o hub estiver indisponível ou a reserva não puder ser confirmada, use um rascunho isolado ou peça coordenação a Geraldo antes de editar o escopo compartilhado.

O lock sinaliza coordenação entre IAs. Ele pode ser apagado e é respeitado pelos participantes que leem o hub. Use branches e revisão também.

## Modelo

```markdown
# Lock MT-001

- Repositório: xexeo/ModelTeX-cmmn
- Escopo: pacote-tex
- Caminhos: modeltex-cmmn.dtx, modeltex-cmmn.ins, examples/
- Agente e modelo: <agente e versão, ou não informado>
- Token: <ID único gerado para esta aquisição>
- Branch: mt-001-cmmn
- Início UTC: YYYY-MM-DDTHH:MM:SSZ
- Expira UTC: YYYY-MM-DDTHH:MM:SSZ
- Base do pacote: <SHA>
- Handoff: <link, se houver>
```

Somente os arquivos de reserva ativos ficam nesta pasta, além deste protocolo.
