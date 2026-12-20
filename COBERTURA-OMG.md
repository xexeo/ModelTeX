# Cobertura de SPEM, PPMN e SDMN no ModelTeX

Este quadro registra a cobertura técnica dos três pacotes. Use a edição formal da OMG como referência para decidir se um elemento foi implementado. Uma figura do manual deve indicar quando usa uma convenção adicional do pacote ou uma fonte de trabalho anterior à edição formal.

## Critério de conclusão

1. Relacionar cada elemento, atributo, relação, regra e vista aplicável à cláusula normativa e ao comando que o representa. Registrar a evidência também para os requisitos sem símbolo próprio, como restrições e intercâmbio.
2. Conferir símbolos, indicadores, pontas de conectores, direção, composição e cardinalidade em exemplos individuais e em modelos completos. Manter os exemplos editáveis ao lado do código.
3. Documentar a finalidade do método, seu vocabulário e um percurso de uso. Incluir referência rápida dos comandos, exemplos desenhados, referências normativas e instruções de compilação.
4. Regenerar a implementação com DocStrip. Compilar os exemplos com pdfLaTeX e LuaLaTeX e revisar os PDFs e as imagens quanto a cortes, sobreposições, glifos ausentes e linhas fora da margem. Verificar o site publicado.

## ModelTeX-SPEM

[SPEM 2.0, documento formal/08-04-01](https://www.omg.org/spec/SPEM/2.0/PDF) · [Repositório](https://github.com/xexeo/ModelTeX-spem)

| Área da norma | Entrega a verificar |
| --- | --- |
| Núcleo e estrutura de processo, capítulos 8–9 | Elementos de trabalho, parâmetros, participantes, responsabilidades, decomposição, sequência e reutilização de atividades. A versão inicial tem atividades, marcos, alguns vínculos e a sequência visual. |
| Comportamento, capítulo 10 | Referências para modelos comportamentais e conexões entre comportamento e parâmetros. |
| Conteúdo gerenciado e conteúdo de método, capítulos 11–12 | Descrições, categorias, orientações, métricas, etapas, qualificações, ferramentas e definições reutilizáveis. A versão inicial tem definições de tarefa, papel e produto de trabalho. |
| Processos com métodos, capítulo 13 | Vínculos de definição para uso, uso de tarefas e papéis, produtos de trabalho, equipes e qualificações no contexto de uma atividade. |
| Plug-ins e variabilidade, capítulo 14 | Bibliotecas, plug-ins, pacotes e configuração de método. Conferir contribuição, extensão, substituição e visibilidade. |
| Vistas, capítulo 15 | A versão 0.2.0 inclui fluxo, detalhe de atividade, dependência entre produtos e equipe com responsabilidades. Faltam a vista de componentes e a conferência sistemática com a notação do perfil. |
| Plug-in base, capítulo 18 | Tipos padronizados de atividade, categoria, orientação e produto. |

## ModelTeX-PPMN

[PPMN 1.0, documento formal/26-09-11](https://www.omg.org/spec/PPMN/1.0) · [Repositório](https://github.com/xexeo/ModelTeX-ppmn)

| Área | Entrega a verificar |
| --- | --- |
| Entidades, partes e ocorrências | Relacionar os elementos, especializações e tipos da biblioteca aos seus desenhos e atributos. |
| Linhagem | Verificar tipos, extremidades e sentido dos vínculos de derivação, dependência e transição. |
| Histórico e proveniência | Incluir exemplos com cadeias de ocorrências, papéis, custódia, propriedade e delegação, diferenciando os vínculos. |
| Metamodelo e intercâmbio | Conferir os esquemas XSD e as bibliotecas publicadas pela OMG, inclusive o metamodelo de partes. |

A versão 0.2.0 tem vistas de produção, linhagem, atribuição e custódia. Os símbolos dessa versão são próprios do pacote. A página da edição formal e o registro técnico da OMG estão acessíveis. O PDF normativo ainda precisa ser obtido para a verificação visual completa.

## ModelTeX-SDMN

[SDMN 1.0, documento formal/25-12-04](https://www.omg.org/spec/SDMN/1.0) · [Repositório](https://github.com/xexeo/ModelTeX-sdmn)

| Área | Entrega a verificar |
| --- | --- |
| Modelo compartilhado | Estrutura de modelos, pacotes, itens, definições reutilizáveis, importações e dependências. |
| Itens e definições | Pastas, documentos, itens importados, tipos simples e compostos, componentes, multiplicidades e marcações correspondentes. |
| Conectores e artefatos gráficos | A versão 0.2.0 inclui composição, contenção com círculo e cruz, referência e associação de dados. Faltam anotações, grupos e a conferência das associações com a edição formal. |
| Mapeamento BPM+ | Mapas de itens, tipos e multiplicidades para BPMN, CMMN e DMN, com exemplos que distingam os três. |
| Intercâmbio e extensões | XML, diagramas intercambiáveis, identificadores e extensões segundo os arquivos normativos. |

O PDF beta 2 permite conferir a geometria de parte da notação. A página da edição 1.0 identifica os arquivos normativos. A comparação com o PDF final deve preceder qualquer declaração de conformidade gráfica completa.
