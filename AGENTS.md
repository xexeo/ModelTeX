# Instruções para agentes da família ModelTeX

O repositório [xexeo/ModelTeX](https://github.com/xexeo/ModelTeX) é o registro de coordenação de toda a família. Estas instruções valem para Claude, Codex, ChatGPT, Antigravity e qualquer versão ou agente convidado. O responsável humano é Geraldo Xexéo.

1. Sincronize a leitura de `origin/main` do hub. Consulte [GESTAO.md](GESTAO.md), [TODO.md](TODO.md), [COOPERACAO.md](COOPERACAO.md), os locks e as instruções do repositório alvo. Dê precedência à orientação mais recente do responsável humano.
2. Localize o ID da tarefa ou registre uma proposta. Declare agente, modelo real ou `não informado`, objetivo, arquivos, critérios de aceitação e passagem para um revisor independente.
3. Adquira e confirme o [lock cooperativo](locks/README.md) antes de alterar o escopo compartilhado. Trabalhe em branch por tarefa e mantenha as alterações de outros agentes.
4. Entregue evidência reproduzível, solicite revisão de outra IA ou do responsável humano e atualize o TODO. Registre um [handoff](handoffs/README.md) quando mudar de agente ou sessão.
5. Avise ao responsável humano quando o crédito, tempo ou contexto ameaçar a etapa. Registre o estado de retomada no hub e libere o lock após salvar o trabalho recuperável.
6. Publique código de uma tarefa após revisão e conforme a autorização do responsável e as permissões do checkout. Registre no hub o SHA, o resultado verificado e o estado do lock. Use push normal.

O hub recebe apenas informações necessárias à equipe. Exclua credenciais, conversas privadas, dados de conta e raciocínio privado. A gestão pode ordenar e encaminhar trabalho. Geraldo decide a designação ou a troca de gestor, o escopo e as exceções de publicação.

## Programação literária na branch `omgdd`

Esta seção rege o trabalho da frente `omgdd` em todos os repositórios da família. Consulte a branch `omgdd` do hub antes de escrever código LaTeX. Em cada pacote, use a branch `omgdd` para a migração e mantenha o arquivo `.dtx` como fonte do manual, dos exemplos, dos testes e da implementação distribuída.

### Ordem de trabalho

1. **Especifique no manual.** Apresente o problema, os conceitos e a divisão de responsabilidades. Antes de escrever a implementação, descreva o contrato do comportamento novo ou alterado, as entradas e saídas, as opções e seus valores padrão, o escopo do estado e os diagnósticos. Antecipe casos-limite e a interação com os comandos existentes.
2. **Escreva os exemplos.** Para cada tipo de diagrama do pacote, mostre no manual o código LaTeX e a figura que ele efetivamente produz. Inclua um exemplo mínimo e um exemplo complexo que combine os recursos do tipo de diagrama. Use exemplos intermediários quando ajudarem a entender uma técnica ou opção. Cubra também os comandos e opções na referência com exemplos de uso. Intercale trechos curtos de código, explicações e figuras e indique quais linhas ou opções produzem os efeitos observados.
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
