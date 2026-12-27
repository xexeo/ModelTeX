# modeltex-neural — análise e especificação

Versão 0.1 da especificação, 2026-12-21. **A versão 0.3.0 do pacote implementa parte deste documento**; a fonte única do que existe é o `modeltex-neural.dtx` (manual em `docs/manual.pdf`, limites na seção "Limits of version 0.3.0"). O restante continua sendo proposta. Diferenças de interface na 0.1.0: as células são desenhadas com `\NNCell` e `\NNUnrolled` (no lugar de `\NNExpand`, `\NNZoom` e `\NNUnroll`), há `view=layer|neuron|volume|graph` (a vista desenrolada é o comando `\NNUnrolled`) e não há a opção `order`.

## 1. Problema

Figuras de redes neurais costumam ser desenhadas à mão, neurônio a neurônio ou bloco a bloco. As dimensões dos tensores são digitadas na legenda e ficam erradas quando a arquitetura muda. Não há uma notação normalizada: cada área (convolucionais, recorrentes, transformers) tem suas convenções. O pacote deve:

1. descrever a **arquitetura** uma vez e desenhá-la em várias **vistas**;
2. **calcular** formas de tensores e número de parâmetros, em vez de só rotulá-los;
3. **validar** a estrutura (ciclos, formas incompatíveis, referências inexistentes);
4. funcionar em pdfLaTeX e LuaLaTeX, sobre o `modeltex-base`, com modo monocromático.

Fora de escopo: treinar ou executar redes, importar modelos (ONNX, PyTorch) na 0.x, desenhar curvas de perda e matrizes de atenção numéricas (são gráficos, não diagramas), fluxos de agentes e LLM como aplicação (`modeltex-agents`) e redes bayesianas (`modeltex-bayes`).

## 2. Análise: o que as famílias de redes exigem do desenho

| Família | Estrutura própria | Exigência para o pacote |
|---|---|---|
| Perceptron e MLP | Camadas densas em sequência | Vista por neurônios com truncamento (reticências) |
| Profundas (dezenas ou centenas de camadas) | Repetição de blocos | Bloco nomeado com multiplicador `× N`; recolher e expandir |
| Convolucionais (CNN) | Tensores C×H×W, filtros, *pooling* | Cálculo de formas; vista volumétrica; destaque de campo receptivo |
| Residuais e densas | Atalhos que somam ou concatenam | Arestas de salto com operador de fusão e conferência de formas |
| U-Net, codificador–decodificador | Contração, expansão, saltos entre níveis | Layout em U; convolução transposta |
| Recorrentes (Elman, Jordan) | Realimentação com atraso | Aresta recorrente; vista compacta e desenrolada |
| LSTM e GRU | Célula com portas e estado | Vista interna da célula, gerada a partir do tipo |
| Desenroladas | Cópias no tempo com pesos compartilhados | Geração automática dos passos, `t-1, t, t+1, …` |
| Bidirecionais e empilhadas | Duas direções; várias camadas no tempo | Grade tempo × profundidade |
| Temporais convolucionais (TCN, WaveNet) | Convoluções causais dilatadas | Vista em árvore de dilatações; campo receptivo |
| Autoencoder e VAE | Gargalo; amostragem | Nó estocástico distinto; ramos μ e σ |
| Antagonistas (GAN) | Duas redes e dois objetivos | Grupos gerador e discriminador; fluxo de gradiente; congelamento |
| Condicionais e cíclicas (cGAN, CycleGAN) | Entrada de condição; ciclos entre domínios | Várias instâncias da mesma definição; arestas de perda |
| Siamesas | Ramos com os mesmos pesos | Compartilhamento explícito de parâmetros |
| Atenção e transformers | Q, K, V; cabeças; máscaras; blocos `× N` | Bloco de atenção com três portas; multiplicidade de cabeças |
| Redes em grafo (GNN) | Passagem de mensagens | Vista de uma camada sobre um grafo de exemplo (fase posterior) |
| Grafos computacionais | Operações e tensores; retropropagação | Nós de operação; passagem direta e gradiente |

### 2.1 Três sentidos de "reentrância"

A especificação separa três coisas que no desenho podem parecer iguais:

1. **Recorrência:** a saída volta à entrada **em um passo de tempo posterior**. É um ciclo legítimo, e a aresta tem atraso `k ≥ 1`.
2. **Compartilhamento:** o **mesmo conjunto de pesos** aparece em mais de um lugar (siamesas, passos desenrolados, *weight tying*). Não há ciclo.
3. **Iteração sem tempo:** ciclo resolvido por iteração (redes de Hopfield, equilíbrio profundo). Exige declaração explícita `iterative`.

**Invariante:** retiradas as arestas com atraso e as iterativas, o grafo direto é acíclico. Um ciclo sem atraso é erro (`NN-CYCLE`), e o diagnóstico lista os nós do ciclo.

## 3. Arquitetura (OMG DD 1.1)

| Camada | Responsabilidade do `modeltex-neural` |
|---|---|
| Domínio | Módulos, instâncias, portas, conexões, grupos, formas, parâmetros |
| DI + DC | Qual vista, quais elementos aparecem, recolhimento, posições |
| DG | Estilos, marcadores e glifos sobre os registros do `modeltex-base` |

O fluxo tem cinco etapas: **coleta** → **validação** → **inferência** (formas e parâmetros) → **vista** (expansão, desenrolamento, recolhimento) → **emissão** TikZ. Nenhum comando desenha na hora; isso permite referências adiante e várias vistas do mesmo modelo.

### 3.1 Modelo de domínio

- **Definição** (`\NNDefine`): um molde com portas e parâmetros.
- **Instância:** um uso do molde, com identificador único na figura.
- **Grupo:** conjunto nomeado de instâncias (bloco, codificador, gerador); pode ter multiplicidade e ser recolhido.
- **Conexão:** origem `id.porta`, destino `id.porta`, tipo e atraso.

| Tipo de conexão | Significado | Traço padrão | Traço monocromático |
|---|---|---|---|
| `data` | Passagem direta | Cheio | Cheio |
| `skip` | Atalho | Cheio, curvo | Cheio, curvo |
| `recurrent` | Atraso `k` | Curvo, rótulo do atraso | Igual |
| `gradient` | Retropropagação | Tracejado colorido, sentido inverso | Tracejado |
| `condition` | Condição ou controle | Pontilhado | Pontilhado |
| `share` | Mesmos pesos (sem fluxo) | Linha dupla sem ponta | Igual |
| `stop` | Gradiente bloqueado | Cheio com barra transversal | Igual |

## 4. Linguagem

### 4.1 Ambiente e opções

```latex
\begin{neuraldiagram}[view=layer, direction=right, shapes=edge, params=none]
  ...
\end{neuraldiagram}
```

| Opção | Valores | Padrão |
|---|---|---|
| `view` | `layer`, `neuron`, `volume`, `graph`, `unrolled`, `cell` | `layer` |
| `direction` | `right`, `down`, `up` | `right` |
| `shapes` | `none`, `node`, `edge` | `none` |
| `params` | `none`, `node`, `total` | `none` |
| `chain` | `true`, `false` (liga cada camada à anterior) | `true` |
| `order` | `channels-first`, `channels-last` (só muda o rótulo) | `channels-first` |
| `collapse` | lista de grupos `{a,b}` | vazio |
| `node sep`, `level sep` | comprimento | `8mm`, `14mm` |
| `monochrome` | booleano | `false` |

**Precedência:** opção do comando > opção do grupo > opção do ambiente > `\ModelTeXSetStyle` > padrão. Todo o estado é local ao ambiente.

### 4.2 Camadas e operadores

Forma geral: `\NN<Tipo>[opções]{id}{rótulo}`. O identificador não aceita vírgula, ponto nem espaço.

| Comando | Opções principais | Portas |
|---|---|---|
| `\NNInput` | `shape=3x224x224` | `out` |
| `\NNOutput` | `shape=` (conferida) | `in` |
| `\NNDense` | `units`, `bias=true` | `in`, `out` |
| `\NNConv` | `out`, `kernel`, `stride=1`, `pad=0`, `dilation=1`, `groups=1`, `bias=true`, `causal`, `dim=2` | `in`, `out` |
| `\NNDeconv` | como `\NNConv`, mais `outpad=0` | `in`, `out` |
| `\NNPool` | `type=max\|avg\|global`, `kernel`, `stride`, `pad` | `in`, `out` |
| `\NNFlatten`, `\NNReshape` | `shape=` | `in`, `out` |
| `\NNAct` | `type=relu\|gelu\|sigmoid\|tanh\|softmax` | `in`, `out` |
| `\NNNorm` | `type=batch\|layer\|group\|instance` | `in`, `out` |
| `\NNDropout` | `p` | `in`, `out` |
| `\NNEmbed` | `vocab`, `dim` | `in`, `out` |
| `\NNMerge` | `op=add\|concat\|mul`, `axis` | `in1`…`inN`, `out` |
| `\NNSample` | `dist=gaussian` | `mu`, `sigma`, `out` |
| `\NNAttention` | `heads=1`, `dmodel`, `mask=none\|causal` | `q`, `k`, `v`, `out` |
| `\NNRecurrent` | `type=rnn\|lstm\|gru`, `hidden`, `layers=1`, `bidirectional`, `return=last\|sequence` | `in`, `out`, `h`, `c` |
| `\NNLoss` | `type=` | `pred`, `target`, `out` |
| `\NNBlackbox` | `out shape=`, `params=` | declaradas em `ports=` |

Camadas compostas usuais, como `conv`+`norm`+`act`, são escritas com `\NNConv[norm=batch,act=relu]{c1}{}`: um nó no desenho, três operações no cálculo.

### 4.3 Conexões

```latex
\NNConnect[type=data]{a.out}{b.in}
\NNSkip[merge=add]{a}{b}            % cria o nó de fusão antes da entrada de b
\NNRecur[delay=1]{h.out}{h.in}
\NNShare{ramoA}{ramoB}
```

Sem porta, vale `out` na origem e `in` no destino. Com `chain=true`, `\NNConnect` acrescenta arestas, e `\NNBreak` interrompe a cadeia.

### 4.4 Grupos, blocos e definições

```latex
\NNDefine{resblock}{channels}{%
  \NNConv[out=#1,kernel=3,pad=1,norm=batch,act=relu]{c1}{}
  \NNConv[out=#1,kernel=3,pad=1,norm=batch]{c2}{}
  \NNSkip[merge=add]{input}{output}
  \NNAct[type=relu]{r}{}
}
\NNUse[repeat=3]{resblock}{stage1}{64}
```

- Dentro de uma definição, os identificadores são prefixados pela instância (`stage1/c1`). `input` e `output` designam as fronteiras do bloco.
- `repeat=N` desenha um bloco com `× N`; `expand` desenha as `N` cópias. Os parâmetros contam `N` vezes nos dois casos.
- `\begin{NNGroup}{id}{rótulo}` … `\end{NNGroup}` agrupa sem definir molde. Grupos podem ser aninhados.

### 4.5 Recorrentes, células e desenrolamento

```latex
\begin{neuraldiagram}[view=unrolled]
  \NNInput{x}[shape=Tx128]{$x_t$}
  \NNRecurrent[type=lstm,hidden=256]{h}{LSTM}
  \NNDense[units=10]{y}{$y_t$}
  \NNUnroll[steps={t-1,t,t+1}, ellipsis=both]{h}
\end{neuraldiagram}
```

- `\NNUnroll` replica o alvo e suas entradas e saídas por passo, liga `h` (e `c`, na LSTM) entre passos vizinhos e marca os pesos como compartilhados.
- `steps` aceita números (`1,2,3`) ou símbolos (`t-1,t,T`). `ellipsis=left|right|both|none`.
- `topology=one-to-many|many-to-one|many-to-many|seq2seq` escolhe quais passos têm entrada e saída.
- Os identificadores dos passos são `h@t-1`, `h@t`, referenciáveis depois.
- `bidirectional` gera duas cadeias em sentidos opostos com fusão por passo; `layers=L` gera a grade `L` × passos.
- `view=cell` abre **uma** célula: portas de esquecimento, entrada e saída, estado candidato, somas e produtos (LSTM); portas de atualização e reinício (GRU). A fórmula exibida é opcional (`equations=true`).

### 4.6 Redes antagonistas e treinamento

```latex
\begin{neuraldiagram}
  \NNInput{z}[shape=100]{$z$}
  \begin{NNGroup}{G}{Gerador} \NNBlackbox[out shape=1x28x28]{g}{G} \end{NNGroup}
  \NNBreak
  \NNInput{real}[shape=1x28x28]{dados reais}
  \begin{NNGroup}{D}{Discriminador} \NNBlackbox[out shape=1]{d}{D} \end{NNGroup}
  \NNChoice{sel}{real,g}{d.in}
  \NNLoss[type=adversarial]{L}{}
  \NNConnect{d}{L.pred}
  \NNGradient[from=L,to=G,freeze=D]
\end{neuraldiagram}
```

- `\NNChoice` mostra que a entrada vem **de um ou de outro** (não é soma nem concatenação).
- `\NNGradient` desenha o caminho inverso calculado do grafo. `freeze=` marca grupos que recebem a passagem do gradiente, mas não se atualizam.
- `phase=discriminator|generator` produz as duas figuras usuais a partir da mesma descrição.

### 4.7 Atenção e transformers

`\NNAttention` é um nó com três portas; a atenção própria é escrita ligando a mesma origem a `q`, `k` e `v`, e o desenho funde os três traços. A vista `cell` de um nó de atenção mostra produto escalar, escala, máscara, *softmax* e combinação. `\NNTransformerBlock[type=encoder|decoder,norm=pre|post]` é uma definição pronta, feita com os comandos públicos.

### 4.8 Grafos computacionais

Com `view=graph`, operações são círculos e tensores são rótulos ou caixas (`\NNVar`, `\NNOp`). `\NNGradient` anota as derivadas locais informadas pelo autor; o pacote **não** deriva expressões.

### 4.9 Por dentro de um nó: LSTM, GRU e células semelhantes

Um nó da rede pode ser **aberto** para mostrar o seu funcionamento, de três maneiras:

| Modo | Comando | Resultado |
|---|---|---|
| Figura própria | `view=cell, target=h` | Só a célula, em tamanho grande |
| Ampliação (*inset*) | `\NNZoom[at={(4,-3)}]{h}` | O nó permanece na rede e duas linhas de chamada levam ao seu interior |
| No lugar | `\NNRecurrent[expanded]{h}{}` | O nó é desenhado já aberto; com `view=unrolled`, a célula do passo `t` pode ficar aberta e as vizinhas fechadas |

```latex
\begin{neuraldiagram}[view=unrolled]
  \NNInput{x}{$x_t$}
  \NNRecurrent[type=lstm,hidden=256]{h}{LSTM}
  \NNUnroll[steps={t-1,t,t+1}]{h}
  \NNExpand[equations=below, highlight=forget]{h@t}
\end{neuraldiagram}
```

**Convenções do desenho interno:** o estado da célula percorre o topo, da esquerda para a direita; as entradas vêm de baixo e da esquerda; caixas são camadas com pesos (σ, tanh); círculos são operações ponto a ponto (`×`, `+`); uma linha que se divide copia o sinal; linhas que se juntam concatenam. Em monocromático, as portas se distinguem pelo rótulo, nunca só pela cor.

`highlight=forget|input|candidate|output|state` engrossa um caminho, para explicar a célula passo a passo em aulas. `steps=explain` gera a sequência de figuras, uma por caminho.

| Célula | Equações (forma adotada) |
|---|---|
| RNN simples | `h_t = tanh(W x_t + U h_{t−1} + b)` |
| LSTM | `f_t = σ(W_f x_t + U_f h_{t−1} + b_f)`; `i_t`, `o_t` análogas; `c̃_t = tanh(W_c x_t + U_c h_{t−1} + b_c)`; `c_t = f_t ⊙ c_{t−1} + i_t ⊙ c̃_t`; `h_t = o_t ⊙ tanh(c_t)` |
| LSTM com *peephole* | As portas leem também o estado da célula (`peephole=true`) |
| LSTM original | Sem porta de esquecimento (`forget=false`) |
| GRU | `z_t`, `r_t` sigmoides; `h̃_t = tanh(W x_t + U (r_t ⊙ h_{t−1}) + b)`; `h_t = z_t ⊙ h_{t−1} + (1 − z_t) ⊙ h̃_t` |

Na GRU, muitas fontes trocam os papéis de `z_t` e `1 − z_t`; a opção `gru convention=cho|alternate` escolhe, e a figura mostra a fórmula usada. As peças (porta, operador, barramento de estado) são comandos públicos (`\NNCellGate`, `\NNCellOp`, `\NNCellBus`) para que o autor monte variantes. A mesma abertura vale para o bloco residual, a atenção e o bloco de transformer.

### 4.10 O neurônio, descrito tecnicamente

`\NNNeuron` desenha um neurônio artificial por dentro: entradas, pesos, viés, soma ponderada, função de ativação e saída.

```latex
\begin{neuraldiagram}[view=cell]
  \NNNeuron[inputs=3, activation=sigmoid, equations=true,
            x={1,0.5,-1}, w={0.4,-0.2,0.1}, b=0.2, values=true]{n}{}
\end{neuraldiagram}
```

| Opção | Valores | Padrão |
|---|---|---|
| `inputs` | inteiro, ou lista de rótulos | `3` |
| `activation` | `step`, `sign`, `identity`, `sigmoid`, `tanh`, `relu`, `leaky relu` | `sigmoid` |
| `bias` | `term` (parcela própria), `input` (entrada fixa 1), `none` | `term` |
| `plot` | desenha o gráfico da ativação dentro do nó | `true` |
| `x`, `w`, `b`, `values` | exemplo numérico | ausentes |

Modelo: `z = Σ wᵢ xᵢ + b`, `y = φ(z)`. No exemplo acima, `z = 0,4 − 0,1 − 0,1 + 0,2 = 0,4` e `y = σ(0,4) ≈ 0,599`. Os valores são calculados com `l3fp` e conferidos; o número de casas é configurável.

Exemplos obrigatórios do manual:

1. neurônio genérico, só com símbolos;
2. o exemplo numérico acima;
3. a mesma entrada com `step`, `relu` e `sigmoid`, lado a lado;
4. perceptron que calcula o E lógico (`w = (1, 1)`, `b = −1,5`), com a tabela das quatro entradas;
5. XOR, que um neurônio não resolve, com uma camada escondida;
6. um neurônio de uma MLP ampliado com `\NNZoom`, ligando as duas escalas.

`\NNNeuron` também aceita `kind=mcculloch-pitts`, com entradas binárias e limiar, para a apresentação histórica.

## 5. Inferência de formas e parâmetros

Formas são listas separadas por `x` (`3x224x224`, `Tx512`), sem o lote; `batch=N` só acrescenta o rótulo.

| Operação | Saída, por dimensão espacial | Parâmetros |
|---|---|---|
| Convolução | `⌊(n + 2p − d(k−1) − 1)/s⌋ + 1` | `(k_h k_w C_in/g + b) C_out` |
| Transposta | `(n−1)s − 2p + d(k−1) + op + 1` | `(k_h k_w C_out/g) C_in + b C_out` |
| Densa (última dimensão) | `units` | `(n_in + b) units` |
| RNN simples | `hidden` | `(n_in + h) h + h` |
| LSTM | `hidden` | `4((n_in + h) h + h)` |
| GRU | `hidden` | `3((n_in + h) h + h)` |
| *Embedding* | `T x dim` | `vocab · dim` |

As contagens seguem a forma dos livros-texto. Bibliotecas diferem (algumas usam dois vieses por porta), e o manual deve dizer isso. Normalizações contam `2C` (escala e deslocamento). A `\NNAttention` conta `4 dmodel² + 4 dmodel` (projeções Q, K, V e de saída com viés).

**Dimensões simbólicas:** uma letra (`T`, `N`) é propagada por operações que preservam a dimensão. Se a operação precisar do valor, o pacote pede `out shape=` (`NN-SYM`). Nunca se inventa um valor.

**Aritmética:** divisões com `\int_div_truncate` (os operandos são não negativos); totais de parâmetros com `l3fp`, porque modelos grandes ultrapassam o limite dos inteiros do TeX.

`params=override` e `out shape=` manuais são aceitos; quando divergem do cálculo, há aviso (`NN-SHAPE`), e o valor manual é desenhado com uma marca.

## 6. Layout

- Posicionamento próprio em TikZ, **sem** a biblioteca `graphdrawing` (que exige LuaTeX).
- Ordem: camadas do grafo direto por caminho mais longo; ramos paralelos em trilhas na ordem de declaração.
- Saltos por cima; recorrências por baixo; gradientes paralelos à aresta direta.
- Predefinições `layout=chain|u|two-tower|grid`.
- `at=`, `below=` e `waypoints=` sempre prevalecem sobre o automático.
- Vista `neuron`: no máximo `max neurons=6` por camada, com reticências e o total escrito. Acima de 8 camadas, o pacote sugere `view=layer`.
- Vista `volume`: prismas em projeção oblíqua, com altura e profundidade em escala logarítmica limitada; os números reais ficam nos rótulos. `scale=linear|log|fixed`.
- Vista de dilatações (TCN): grade tempo × nível, com o caminho até uma saída destacado; `receptive field=true` escreve `1 + (k−1) Σ dᵢ` (uma convolução por nível).

## 7. Diagnósticos

| Código | Gravidade | Condição |
|---|---|---|
| `NN-DUP` | erro | Identificador repetido |
| `NN-REF` | erro | Conexão a identificador ou porta inexistente |
| `NN-CYCLE` | erro | Ciclo sem atraso nem `iterative` |
| `NN-DELAY` | erro | Atraso menor que 1 em aresta recorrente |
| `NN-SHAPE` | erro ou aviso | Formas incompatíveis em fusão (erro); divergência de valor manual (aviso) |
| `NN-SYM` | erro | Cálculo exige dimensão simbólica |
| `NN-CONV` | erro | Saída não positiva; canais não divisíveis por `groups`; `dmodel` não divisível por `heads` |
| `NN-SHARE` | erro | Compartilhamento entre módulos de parâmetros incompatíveis |
| `NN-PORT` | aviso | Entrada obrigatória sem ligação |
| `NN-VIEW` | erro | Vista incompatível (por exemplo, `cell` sem alvo) |

Toda mensagem cita o identificador, a condição e os valores encontrados. A validação ocorre antes de desenhar.

## 8. Casos-limite

- Rótulos com vírgulas, grupos e matemática: preservados como tokens; só as chaves de forma são analisadas.
- Duas figuras seguidas com os mesmos identificadores: nenhum estado vaza.
- Figura TikZ comum no mesmo documento: nenhum estilo global novo.
- Bloco repetido que muda a forma (`repeat>1` com entrada diferente da saída): erro, salvo `first=`/`last=` explícitos.
- Desenrolar um nó sem recorrência: aviso, e as cópias saem sem ligação entre si.
- Grupo recolhido: as arestas que cruzam a fronteira ligam-se ao bloco; as internas somem.

## 9. Testes (guarda `tests`, escritos antes da implementação)

| # | Preparação | Resultado esperado |
|---|---|---|
| T1 | LeNet-5 com entrada `1x32x32` | Formas por camada; total de 61 706 parâmetros |
| T2 | Convolução `k=7,s=2,p=3` sobre `3x224x224`, 64 filtros | `64x112x112` |
| T3 | Transposta `k=4,s=2,p=1` sobre 7 | 14 |
| T4 | LSTM com entrada 10 e estado 20 | 2 480 parâmetros |
| T5 | VGG-16 | 138 357 544 parâmetros, sem estouro aritmético |
| T6 | Ciclo sem atraso | `NN-CYCLE`, com os nós |
| T7 | O mesmo ciclo com `\NNRecur` | Compila |
| T8 | Soma de formas diferentes | `NN-SHAPE` |
| T9 | Desenrolar 3 passos | 3 instâncias, 2 ligações de estado, pesos contados uma vez |
| T10 | Siamesa com `\NNShare` | Pesos contados uma vez |
| T11 | Bloco `repeat=3` | Parâmetros três vezes o do bloco |
| T12 | TCN `k=3`, dilatações 1, 2, 4, 8 | Campo receptivo 31 |
| T13 | Duas figuras e um `tikzpicture` | Sem vazamento de estado |
| T14 | `monochrome` | Só preto e branco |
| T15 | Neurônio `x=(1; 0,5; −1)`, `w=(0,4; −0,2; 0,1)`, `b=0,2`, sigmoide | `z = 0,4`; `y ≈ 0,599` |
| T16 | Perceptron do E lógico nas quatro entradas | Saídas 0, 0, 0, 1 |
| T17 | `\NNExpand` de uma LSTM na rede desenrolada | Célula aberta; ligações externas preservadas; parâmetros inalterados |

## 10. Exemplos do manual

Para cada vista, um mínimo e um complexo: MLP; LeNet (camadas e volume); bloco residual repetido; U-Net; LSTM desenrolada; célula LSTM e GRU; bidirecional empilhada; TCN; VAE; GAN nas duas fases; transformer codificador–decodificador; grafo computacional com retropropagação. Ao menos um estritamente preto e branco em cada manual e página.

### 10.1 Padrões

Na busca feita em 2026-12-21, **não se encontrou norma para o desenho de redes neurais**. O que existe serve de vocabulário ou de intercâmbio:

| Documento | Uso no pacote |
|---|---|
| [ISO/IEC 22989:2022](https://www.iso.org/standard/74296.html) | Vocabulário de IA (redes diretas, recorrentes, convolucionais) no manual em português e inglês |
| [ISO/IEC 23053:2022](https://www.iso.org/standard/74438.html) | Quadro conceitual de sistemas de aprendizado de máquina |
| [ONNX](https://onnx.ai/) | Referência de nomes de operadores e semântica de formas; possível importação futura (a conferir) |
| [OMG DD 1.1](https://www.omg.org/spec/DD/1.1/) | Arquitetura do diagrama |

O manual não deve declarar conformidade gráfica com nenhuma delas.

### 10.2 Galeria de figuras canônicas

Cada item é um **redesenho próprio**, com citação da fonte, sem copiar arte, texto ou legenda do original. Os números das figuras originais serão conferidos na própria fonte antes de entrarem no manual.

| # | Figura | Fonte | Recurso exercitado | Fase |
|---|---|---|---|---|
| G1 | Neurônio lógico | McCulloch e Pitts (1943) | `kind=mcculloch-pitts` | 0.1 |
| G2 | Perceptron | Rosenblatt (1958) | `\NNNeuron` | 0.1 |
| G3 | Rede de múltiplas camadas e retropropagação | Rumelhart, Hinton e Williams (1986) | Passagem direta e gradiente | 0.3 |
| G4 | Rede recorrente com unidades de contexto | Elman (1990) | Recorrência | 0.2 |
| G5 | Grafo recorrente desenrolado | Goodfellow, Bengio e Courville, cap. 10 | `\NNUnroll` | 0.2 |
| G6 | Célula LSTM | Hochreiter e Schmidhuber (1997); Gers et al. (2000) | Célula aberta | 0.2 |
| G7 | Célula GRU | Cho et al. (2014) | Célula aberta | 0.2 |
| G8 | Rede bidirecional | Schuster e Paliwal (1997) | Duas cadeias | 0.2 |
| G9 | LeNet-5 | LeCun et al. (1998) | Camadas e volume | 0.1 e 0.4 |
| G10 | AlexNet | Krizhevsky et al. | Ramos paralelos, volume | 0.4 |
| G11 | VGG-16 | Simonyan e Zisserman (2014) | Repetição e contagem | 0.2 |
| G12 | Módulo *Inception* | Szegedy et al. (2014) | Ramos com concatenação | 0.1 |
| G13 | Bloco residual | He et al. (2016) | Salto com soma | 0.1 |
| G14 | Bloco denso | Huang et al. (2016) | Muitos saltos com concatenação | 0.2 |
| G15 | U-Net | Ronneberger et al. (2015) | Layout em U | 0.3 |
| G16 | Codificador–decodificador | Sutskever et al. (2014) | `seq2seq` | 0.2 |
| G17 | Atenção aditiva | Bahdanau et al. (2014) | Alinhamento | 0.3 |
| G18 | Transformer | Vaswani et al. (2017) | Blocos `× N`, atenção | 0.3 |
| G19 | BERT, pré-treinamento | Devlin et al. (2018) | Entradas somadas e pilha | 0.3 |
| G20 | VAE | Kingma e Welling (2013) | Amostragem | 0.3 |
| G21 | GAN | Goodfellow et al. (2014) | Duas redes, fases | 0.3 |
| G22 | Convoluções causais dilatadas | van den Oord et al. (2016) | Vista temporal | 0.4 |
| G23 | Camada convolucional em grafo | Kipf e Welling (2016) | GNN | Depois |

Livros de referência para conferir convenções: Goodfellow, Bengio e Courville, *Deep Learning* (https://www.deeplearningbook.org/); Bishop, *Pattern Recognition and Machine Learning*; Russell e Norvig, *Artificial Intelligence: A Modern Approach*; Haykin, *Neural Networks and Learning Machines*.

## 11. Fases de entrega

| Versão | Conteúdo |
|---|---|
| 0.1 | Modelo, `view=layer`, neurônio, densas, convoluções, *pooling*, fusões, grupos, formas e parâmetros, T1–T3, T6, T8, T15, T16 |
| 0.2 | Definições e repetição, recorrências, desenrolamento, células LSTM e GRU abertas e ampliadas, T17 |
| 0.3 | Atenção e transformer, GAN e VAE, gradientes, compartilhamento |
| 0.4 | Vistas `neuron`, `volume`, `graph` e TCN |
| Depois | GNN, difusão, mistura de especialistas, importação de modelos |

## 12. Relação com o que já existe

`PlotNeuralNet` e `NN-SVG` desenham arquiteturas, sobretudo volumétricas, e o CTAN tem pacotes para redes pequenas. Antes da 0.1, comparar recursos e licença; não copiar código. A diferença pretendida é o **modelo semântico**: cálculo, validação e várias vistas. Essa comparação ainda não foi feita.

Com `modeltex-bayes` (variáveis e dependências), `modeltex-block` (sinais e controle) e `modeltex-agents` (orquestração), a fronteira é: o `neural` descreve **tensores e parâmetros aprendidos**.

## 13. Questões em aberto para o autor

1. A vista por camadas como padrão atende as suas aulas, ou a vista por neurônios deve vir antes da 0.4?
2. Os rótulos gerados pelo pacote saem em português ou em inglês por padrão?
3. A contagem de parâmetros deve seguir os livros-texto ou uma biblioteca específica?
4. Há figuras dos seus livros ou aulas que devam servir de teste de aceitação?

## Referências

Identificadores conferidos em arXiv ou Crossref em 2026-12-21.

- McCulloch, W. S.; Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. https://doi.org/10.1007/BF02478259
- Rosenblatt, F. (1958). The perceptron. https://doi.org/10.1037/h0042519
- Rumelhart, D. E.; Hinton, G. E.; Williams, R. J. (1986). Learning representations by back-propagating errors. https://doi.org/10.1038/323533a0
- Simonyan, K.; Zisserman, A. (2014). Very deep convolutional networks. https://arxiv.org/abs/1409.1556
- Szegedy, C. et al. (2014). Going deeper with convolutions. https://arxiv.org/abs/1409.4842
- Devlin, J. et al. (2018). BERT. https://arxiv.org/abs/1810.04805
- Elman, J. L. (1990). Finding structure in time. https://doi.org/10.1207/s15516709cog1402_1
- Werbos, P. J. (1990). Backpropagation through time. https://doi.org/10.1109/5.58337
- Hochreiter, S.; Schmidhuber, J. (1997). Long short-term memory. https://doi.org/10.1162/neco.1997.9.8.1735
- Gers, F. A. et al. (2000). Learning to forget: continual prediction with LSTM. https://doi.org/10.1162/089976600300015015
- Schuster, M.; Paliwal, K. K. (1997). Bidirectional recurrent neural networks. https://doi.org/10.1109/78.650093
- Cho, K. et al. (2014). RNN encoder–decoder (GRU). https://arxiv.org/abs/1406.1078
- LeCun, Y. et al. (1998). Gradient-based learning applied to document recognition. https://doi.org/10.1109/5.726791
- Krizhevsky, A. et al. ImageNet classification with deep convolutional neural networks. https://doi.org/10.1145/3065386
- Dumoulin, V.; Visin, F. (2016). A guide to convolution arithmetic. https://arxiv.org/abs/1603.07285
- He, K. et al. (2015). Deep residual learning. https://arxiv.org/abs/1512.03385
- Huang, G. et al. (2016). Densely connected convolutional networks. https://arxiv.org/abs/1608.06993
- Ronneberger, O. et al. (2015). U-Net. https://arxiv.org/abs/1505.04597
- van den Oord, A. et al. (2016). WaveNet. https://arxiv.org/abs/1609.03499
- Bai, S. et al. (2018). Convolutional and recurrent networks for sequence modeling. https://arxiv.org/abs/1803.01271
- Kingma, D. P.; Welling, M. (2013). Auto-encoding variational Bayes. https://arxiv.org/abs/1312.6114
- Goodfellow, I. et al. (2014). Generative adversarial networks. https://arxiv.org/abs/1406.2661
- Sutskever, I. et al. (2014). Sequence to sequence learning. https://arxiv.org/abs/1409.3215
- Bahdanau, D. et al. (2014). Jointly learning to align and translate. https://arxiv.org/abs/1409.0473
- Vaswani, A. et al. (2017). Attention is all you need. https://arxiv.org/abs/1706.03762
- Kipf, T. N.; Welling, M. (2016). Graph convolutional networks. https://arxiv.org/abs/1609.02907
- OMG Diagram Definition 1.1. https://www.omg.org/spec/DD/1.1/
