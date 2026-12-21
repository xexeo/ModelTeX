<p align="center"><img src="logo.svg" alt="ModelTeX-neural logo" width="440"></p>

Pacote da família [ModelTeX](https://github.com/xexeo/ModelTeX) para diagramas de redes neurais em LaTeX/TikZ.

**Versão 0.1.0.** Calcula formas de tensores e parâmetros, valida o grafo e desenha o interior de neurônios e de células RNN, LSTM e GRU.

<p align="center"><img src="docs/ex-unrolled.png" alt="LSTM desenrolada com um passo aberto" width="520"></p>

```latex
\usepackage{modeltex-neural}
...
\begin{neuraldiagram}[shapes=node,params=total]
  \NNInput[shape=784]{x}{}
  \NNDense[units=128,act=relu]{h}{}
  \NNDense[units=10,act=softmax]{y}{}
\end{neuraldiagram}
```

Requer [modeltex-base](https://github.com/xexeo/ModelTeX-base). Para gerar e conferir: `sh scripts/build.sh`.

- [Manual](docs/manual.pdf)
- [Análise e especificação](ESPECIFICACAO.md) (inclui o que ainda não foi implementado)
- Página: https://xexeo.github.io/ModelTeX-neural/

Licença: LPPL 1.3c. Autor: Geraldo Xexéo.
