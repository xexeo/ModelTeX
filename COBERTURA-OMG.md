# Cobertura de SPEM, PPMN e SDMN no ModelTeX

Este quadro registra a cobertura técnica dos três pacotes. Use a edição formal da OMG como referência para decidir se um elemento foi implementado. Uma figura do manual deve indicar quando usa uma convenção adicional do pacote ou uma fonte de trabalho anterior à edição formal.

## Critério de conclusão

1. Relacionar cada elemento, atributo, relação, regra e vista aplicável à cláusula normativa e ao comando que o representa. Registrar a evidência também para os requisitos sem símbolo próprio, como restrições e intercâmbio.
2. Conferir símbolos, indicadores, pontas de conectores, direção, composição e cardinalidade em exemplos individuais e em modelos completos. Manter os exemplos editáveis ao lado do código.
3. Documentar a finalidade do método, seu vocabulário e um percurso de uso. Incluir referência rápida dos comandos, exemplos desenhados, referências normativas e instruções de compilação.
4. Regenerar a implementação com DocStrip. Compilar os exemplos com pdfLaTeX e LuaLaTeX e revisar os PDFs e as imagens quanto a cortes, sobreposições, glifos ausentes e linhas fora da margem. Verificar o site publicado.

## ModelTeX-SPEM

A versão 0.4.0 usa o ModelTeX-basic para desenhar as cinco vistas do capítulo 15. O pacote inclui exemplos editáveis, notação de perfil UML e um registro de 66 tipos de elemento e 26 tipos de relação. O guia e o manual introduzem o método, explicam os comandos e citam a norma. [SPEM 2.0](https://www.omg.org/spec/SPEM/2.0/PDF) · [Matriz detalhada](https://github.com/xexeo/ModelTeX-spem/blob/main/COBERTURA.md) · [Manual](https://xexeo.github.io/ModelTeX-spem/manual.pdf)

O ponto formal de conformidade *SPEM Complete* inclui validação de modelos e requisitos de intercâmbio. O pacote fornece a representação gráfica das vistas documentadas na matriz.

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
| Conectores e artefatos gráficos | A versão 0.3.0 usa vistas do ModelTeX-basic e inclui composição, contenção com círculo e cruz, referência e associação de dados. Faltam anotações, grupos e a conferência das associações com a edição formal. |
| Mapeamento BPM+ | Mapas de itens, tipos e multiplicidades para BPMN, CMMN e DMN, com exemplos que distingam os três. |
| Intercâmbio e extensões | XML, diagramas intercambiáveis, identificadores e extensões segundo os arquivos normativos. |

O PDF beta 2 permite conferir a geometria de parte da notação. A página da edição 1.0 identifica os arquivos normativos. A comparação com o PDF final deve preceder qualquer declaração de conformidade gráfica completa.
