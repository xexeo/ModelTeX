<p align="center"><img src="logo.svg" alt="ModelTeX-eventtree logo" width="440"></p>

# ModelTeX-eventtree

**Versão:** 0.1.0

`modeltex-eventtree` draws **event trees** (IEC 62502:2010) in LaTeX/TikZ over `modeltex-base`. You give the initiating event, the barriers and the sequences; the package checks that the tree is complete, computes the frequencies and draws it.

<p align="center"><img src="docs/ex-minimal.png" alt="Minimal event tree" width="760"></p>

```latex
\begin{eventtree}
  \ETInitiating[freq=1e-2,unit=/yr]{ie}{Loss of offsite power}
  \ETBarrier[p=0.01]{dg}{Diesel generator starts}
  \ETBarrier[p=0.05]{bat}{Batteries hold the load}
  \ETSequence[class=safe]{s,s}{Safe shutdown}
  \ETSequence[class=degraded]{s,f}{Shutdown on generator}
  \ETSequence[class=severe]{f,-}{Station blackout}
\end{eventtree}
```

Binary and multi-state barriers, pass-throughs, conditional probabilities, consequence classes, summary per class, strict black and white, English and Portuguese. Not in 0.1.0: transfers between trees, link to fault trees, uncertainty propagation.

```sh
latex modeltex-eventtree.ins     # package and tests
sh scripts/build.sh              # tests, examples, manual (both engines)
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-eventtree/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-eventtree/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
