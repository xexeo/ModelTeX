# ModelTeX-ifml Examples

Six standalone `.tex` examples illustrating OMG IFML 1.0 and WebML diagrams:

| File | Description | Preview |
|---|---|---|
| `ex-search-detail.tex` | Search Form, Product List, Product Details, boundary Events, NavigationFlows with ParameterBindings, and DataFlow (acceptance example) | [`docs/ex-search-detail.png`](../docs/ex-search-detail.png) |
| `ex-action-checkout.tex` | Checkout Form, hexagonal Action (`Process Payment`), ActionEvents (`ok`/`error`), System Timer Event, and Modal Error Alert | [`docs/ex-action-checkout.png`](../docs/ex-action-checkout.png) |
| `ex-xor-mobile.tex` | Nested `[XOR]` / `[L]` / `[D]` ViewContainers, Billing Module with Ports, and DataFlow synchronization | [`docs/ex-xor-mobile.png`](../docs/ex-xor-mobile.png) |
| `ex-webml-catalog.tex` | WebML Site View / Area / Pages with Entry, Index, Scroller, and Data Units and Normal, Automatic (`[A]`), and Transport links | [`docs/ex-webml-catalog.png`](../docs/ex-webml-catalog.png) |
| `ex-webml-operations.tex` | WebML Operation Units (`Modify`, `Delete`) outside Pages with `OK` and `KO` links | [`docs/ex-webml-operations.png`](../docs/ex-webml-operations.png) |
| `ex-monochrome.tex` | Pure black-and-white print edition (`[monochrome]`) | [`docs/ex-monochrome.png`](../docs/ex-monochrome.png) |

## Compiling

```bash
pdflatex ex-search-detail.tex
```
