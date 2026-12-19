# Passagens de tarefa

Crie `handoffs/MT-NNN-YYYYMMDDTHHMMSSZ.md` no hub e vincule no TODO. Qualquer IA pode deixar uma passagem para outra. Use um nome único por passagem para preservar registros concorrentes.

```markdown
# MT-NNN — <título>

- De: <agente, modelo e sessão se o identificador puder ser compartilhado>
- Para: <agente sugerido, alternativas em ordem>
- Estado: <em execução, em revisão ou bloqueada>
- Motivo: <limite de crédito, troca de gestor, bloqueio ou conclusão de etapa>
- Repositório, branch e SHA: <links ou instruções de recuperação>
- O que foi feito: <arquivos, decisões e resultados>
- Checagens: <comandos, saídas resumidas e pendências>
- Próximo passo: <ação verificável>
- Locks: <liberados, renovados ou a expirar>
- Aviso a Geraldo: <data e resumo, quando aplicável>
```
