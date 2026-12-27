# `examples/` — Standalone Examples for ModelTeX-bayes

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-lda-plates.tex` — Hierarchical Bayesian Network for Latent Dirichlet Allocation (LDA) featuring `\BayesConstant` hyperparameters ($\alpha, \beta$), `\BayesLatent` circles ($\theta_d, z_{d,n}, \phi_k$), an `\BayesObserved` circle ($w_{d,n}$), and nested/separate `\BayesPlate` containers ($N_d$ inside $M$, plus $K$).
- `ex-factor-mrf.tex` — Bipartite Factor Graph with solid and `open` square `\BayesFactor` nodes ($f_1, f_2, f_3$) connected to variable circles ($x_1\dots x_4$) alongside an undirected Markov Random Field with `\BayesUndirected` potential edges.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready Bayesian Network with plate notation, contrasting solid black `\BayesObserved` nodes (white text) against unshaded white `\BayesLatent` circles and double-bordered `\BayesDeterministic` nodes.
