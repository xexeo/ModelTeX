# TODO do ModelTeX

Cada linha tem prioridade de trabalho, estado, ordem preferida de IAs e revisor independente. A ordem abaixo registra a sequência solicitada. Tarefas planejadas passam a prontas quando suas dependências e o escopo do próximo incremento estiverem acordados. Geraldo pode mudar a ordem e designar o gestor em [GESTAO.md](GESTAO.md).

| Tarefa | Repositório | Prioridade | Estado | Ordem de IAs para executar | Perfil sugerido | Revisor solicitado ou preferido | Próximo passo e dependências |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MT-000 | [ModelTeX](https://github.com/xexeo/ModelTeX) | P1 | Em revisão | Codex → Claude | coordenação | Claude | Revisar a implantação dos protocolos, incluindo concorrência de locks, passagem de gestão e crédito. [Pedido](reviews/MT-000-bootstrap.md). |
| MT-001 | [ModelTeX-cmmn](https://github.com/xexeo/ModelTeX-cmmn) | P1 | Pronta | Codex → Claude | implementação técnica | Claude ou Codex independente | especificar implementação e conferir. Um caso de atendimento com etapas discricionárias, um marco e critérios de entrada e saída. |
| MT-002 | [ModelTeX-ifml](https://github.com/xexeo/ModelTeX-ifml) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-001 e conferir. Um fluxo de busca, seleção e exibição do detalhe com parâmetros relacionados. |
| MT-003 | [ModelTeX-spem](https://github.com/xexeo/ModelTeX-spem) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-002 e conferir. Um processo de revisão identificando papel, tarefa, entradas e saídas. |
| MT-004 | [ModelTeX-ppmn](https://github.com/xexeo/ModelTeX-ppmn) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-003 e conferir. Um artefato derivado de duas fontes, com etapas, agentes e origem rastreável. |
| MT-005 | [ModelTeX-sdmn](https://github.com/xexeo/ModelTeX-sdmn) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-004 e conferir. Um conjunto de dados compartilhado por um processo BPMN, um caso CMMN e uma decisão DMN. |
| MT-006 | [ModelTeX-raaml](https://github.com/xexeo/ModelTeX-raaml) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-005 e conferir. Uma árvore com portas AND e OR e uma tabela FMEA traçando falha, efeito e mitigação. |
| MT-007 | [ModelTeX-odm](https://github.com/xexeo/ModelTeX-odm) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-006 e conferir. Uma ontologia pequena com classes, propriedades, indivíduos e restrições selecionadas. |
| MT-008 | [ModelTeX-utp2](https://github.com/xexeo/ModelTeX-utp2) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-007 e conferir. Um teste reprodutível com sistema sob teste, configuração, estímulo, observação e veredito. |
| MT-009 | [ModelTeX-smm](https://github.com/xexeo/ModelTeX-smm) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-008 e conferir. Um exemplo que distingue a definição de uma medida de duas observações e identifica a unidade. |
| MT-010 | [ModelTeX-sacm](https://github.com/xexeo/ModelTeX-sacm) | P2 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-009 e conferir. Um argumento com alegação principal, subalegações e evidências identificadas. |
| MT-011 | [ModelTeX-sysml](https://github.com/xexeo/ModelTeX-sysml) | P3 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | etapa final e conferir. Um sistema de irrigação com blocos, portas, conectores e rastreabilidade entre requisitos e verificação. |
| MT-012 | [ModelTeX-sysml2](https://github.com/xexeo/ModelTeX-sysml2) | P3 | Planejada | Codex → Claude | implementação técnica | Claude ou Codex independente | após MT-011 e conferir. Um exemplo com part definitions, part usages, portas, conexões e requisitos. Especificar importação textual em etapa própria. |
| MT-013 | [ModelTeX-archimate](https://github.com/xexeo/ModelTeX-archimate) | P3 | Planejada | Claude → Codex | implementação técnica | Codex ou Claude independente | Etapa final com SysML. Auditar o pacote já existente e negociar a próxima versão antes de editar. |
| MT-014 | ModelTeX e pacotes do roteiro | P2 | Planejada | ChatGPT → Antigravity → Codex | leve para inventário e ajustes mecânicos, capaz para desenho | Antigravity ou Codex | Preparar a identidade de cada pacote conforme seu lançamento e dividir por pacote ao iniciar. |
| MT-015 | ModelTeX e pacotes do roteiro | P2 | Planejada | Antigravity → ChatGPT → Codex | leve para validação de links e revisão simples, capaz para navegação e estrutura | Codex ou ChatGPT | Preparar páginas e textos bilíngues por pacote, vinculando os exemplos e artefatos efetivamente publicados. |

Uma linha nova pode usar este formato.

```text
| MT-NNN | link do repo | P1 | Proposta | agente A → agente B | leve ou técnico | outro agente | entrega observável, dependências e links |
```

Use o próximo ID livre após ler o remoto. Se outra IA publicar o mesmo ID antes do seu push, escolha outro e atualize as referências antes de tentar novamente.
