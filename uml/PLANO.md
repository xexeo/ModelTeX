# Plano de implementação e validação UML 2.5.1

## Base técnica e referência

- Pacote de referência: [ModelTeX-uml](https://github.com/xexeo/ModelTeX-uml), `main` no SHA `0896077` no início desta rodada. O tag histórico `v1.0.0` aponta para `e118372` e o código dessa base está identificado como v1.0.2.
- Norma: [OMG UML 2.5.1, formal/17-12-05](https://www.omg.org/spec/UML/2.5.1/PDF). Cópia local disponível em `D:/GitHub/ModelTeX-uml/refs/UML-2.5.1-formal-17-12-05.pdf`. SHA-256 da cópia: `416b57e1933780eb48bd60fe513e031da220c28a521bdd334a366bebc78a463e`. Registrar a seção e a página usadas para cada decisão de notação. Referenciar o PDF pelo link oficial.
- A cópia inicial usa `umlmagic` e `base-magic`. Quando a renomeação pendente entrar no remoto, atualizar os exemplos junto com o pacote e checar o nome nos PDFs, README, arquivos gerados e site.

## Validação técnica

Para cada tipo de diagrama, a matriz abaixo identifica a cláusula da norma, os elementos a cobrir, os exemplos previstos e os resultados a conferir. Compile os exemplos em pdfLaTeX e LuaLaTeX e verifique as figuras. Onde houver importação, mantenha uma entrada representativa e confira o resultado.

## UML-01 · Classes

§§ 9, 10 e 11 da norma.

1. **Inventário e API.** Selecionar classificadores, propriedades, operações, associação, generalização, realização, agregação, composição e multiplicidade.
2. **Exemplo e incremento.** Criar um catálogo mínimo com duas classes. Adicionar composição, associação reflexiva e generalização em casos separados.
3. **Aceitação da revisão.** Comparar os extremos da associação, visibilidade e multiplicidade em TikZ e DSL. Reexecutar XMI de classes e conferir âncoras explícitas.

## UML-02 · Casos de uso

§ 18 da norma.

1. **Inventário e API.** Mapear ator, sujeito, associação, inclusão, extensão e pontos de extensão.
2. **Exemplo e incremento.** Começar com um ator e dois casos dentro de uma fronteira e adicionar inclusão e extensão com condição.
3. **Aceitação da revisão.** Conferir direções, estereótipos, fronteira e as duas formas de rótulo do caso. Validar a importação XMI disponível.

## UML-03 · Pacotes

§§ 7.4 e 12 da norma.

1. **Inventário e API.** Mapear namespaces, aninhamento, imports, acesso, merges e dependências.
2. **Exemplo e incremento.** Construir dois pacotes com um subpacote e um elemento importado. Acrescentar aliases e merge em exemplos separados.
3. **Aceitação da revisão.** Verificar ponta, palavras-chave, alias, ordenação e preservação da hierarquia na importação.

## UML-04 · Objetos

§§ 9.8 e 11.4 da norma.

1. **Inventário e API.** Mapear especificações de instância, valores de slot, vínculos e instâncias aninhadas.
2. **Exemplo e incremento.** Representar dois objetos com slots e um vínculo. Acrescentar objeto anônimo e valor de referência.
3. **Aceitação da revisão.** Verificar sublinhado da instância, tipagem, rótulos dos vínculos e vínculo entre slot e objeto.

## UML-05 · Sequência

§ 17 da norma.

1. **Inventário e API.** Mapear linhas de vida, mensagens, execuções, criação, destruição e fragmentos combinados.
2. **Exemplo e incremento.** Criar uma solicitação entre duas linhas de vida. Acrescentar retorno, criação e fragmentos opt/alt/loop em casos separados.
3. **Aceitação da revisão.** Conferir ordem vertical, tipo de ponta, cabeçalhos, barras de execução, rótulos e sobreposição de guardas.

## UML-06 · Máquinas de estados

§ 14 da norma.

1. **Inventário e API.** Mapear estados, pseudestados, eventos, guardas, efeitos, regiões e transições.
2. **Exemplo e incremento.** Começar com inicial, dois estados e final. Adicionar região composta, histórico e transição reflexiva.
3. **Aceitação da revisão.** Conferir seção interna, eventos, guardas e efeitos, entradas e saídas, fronteiras de regiões e diferença de protocolo.

## UML-07 · Atividades

§§ 15 e 16 da norma.

1. **Inventário e API.** Mapear ações, nós de controle e objeto, pinos, fluxos e partições.
2. **Exemplo e incremento.** Criar um fluxo com decisão e guarda. Acrescentar bifurcação, pinos e fluxo de objeto, raias e tratamento de exceções.
3. **Aceitação da revisão.** Verificar fronteiras, sentido, diferenciação de fluxos, conexão dos pinos e semântica visual dos nós finais.

## UML-08 · Componentes

§§ 11.3 e 11.6 da norma.

1. **Inventário e API.** Mapear componentes, portas, interfaces providas e requeridas, realizações e montagem.
2. **Exemplo e incremento.** Ligar dois componentes por uma interface. Acrescentar versões com porta e compartimentos.
3. **Aceitação da revisão.** Conferir semicírculo e círculo, alinhamento da montagem e associação com portas. Verificar importação XMI de componentes.

## UML-09 · Estrutura composta

§§ 11.2, 11.3 e 11.7 da norma.

1. **Inventário e API.** Mapear partes tipadas, multiplicidades, portas, conectores, colaborações e papéis.
2. **Exemplo e incremento.** Criar duas partes internas com portas e um conector. Acrescentar colaboração e ligação de papéis.
3. **Aceitação da revisão.** Conferir composição e referência, contenção, ancoragem de portas e diferenças entre delegação e montagem.

## UML-10 · Implantação

§ 19 da norma.

1. **Inventário e API.** Mapear nós, dispositivos, ambientes, artefatos, caminhos, manifestações e implantação.
2. **Exemplo e incremento.** Mostrar dois nós e um artefato implantado. Acrescentar aninhamento, comunicação e realização.
3. **Aceitação da revisão.** Conferir perspectivas, rótulos, posições e direção das relações. Verificar importação XMI de implantação.

## UML-11 · Comunicação

§ 17.9 da norma.

1. **Inventário e API.** Mapear linhas de vida, conectores, numeração hierárquica e tipos de mensagem.
2. **Exemplo e incremento.** Construir três participantes com mensagens 1, 1.1 e 2. Acrescentar mensagens encontradas e perdidas.
3. **Aceitação da revisão.** Conferir sequência, direção, posição dos rótulos e caminhos compartilhados sem sobreposição.

## UML-12 · Temporização

§ 17.11 da norma.

1. **Inventário e API.** Mapear linhas de vida, estados e valores, eventos, duração, relação de ordem, escala e curvas.
2. **Exemplo e incremento.** Representar duas mudanças de estado com escala estável. Acrescentar restrição de duração e dois sinais com unidades.
3. **Aceitação da revisão.** Conferir instantes coincidentes, alinhamento, marcação de unidades e legibilidade ao alterar a escala.

## UML-13 · Visão geral de interação

§ 17.10 da norma.

1. **Inventário e API.** Mapear uso de interação, interação inline e os nós de controle de atividade aplicáveis.
2. **Exemplo e incremento.** Encadear duas interações em torno de uma decisão. Acrescentar bifurcação e junção.
3. **Aceitação da revisão.** Conferir molduras e `ref`, posicionamento de guardas e reutilização dos símbolos de atividade e interação.

## UML-14 · Perfis

§ 12.3 da norma.

1. **Inventário e API.** Mapear perfil, estereótipos, metaclasses, extensões, aplicação e valores etiquetados.
2. **Exemplo e incremento.** Criar um estereótipo que estende uma metaclasse. Acrescentar aplicação a um pacote e exemplo do estereótipo em uso.
3. **Aceitação da revisão.** Verificar direção da extensão, a marca de obrigatoriedade, referências e valores etiquetados.
