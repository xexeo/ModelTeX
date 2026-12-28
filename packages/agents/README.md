<p align="center"><img src="logo.svg" alt="ModelTeX-agents logo" width="440"></p>

# ModelTeX-agents (v0.1.0)

`modeltex-agents` provides declarative LaTeX/TikZ diagrams for LLM workflows, Agentic AI patterns (Anthropic taxonomy), LangGraph cyclic state graphs, Retrieval-Augmented Generation (RAG), Model Context Protocol (MCP) integrations, Guardrails, Human-in-the-Loop (HITL) interrupts, and strict `[monochrome]` print output on top of `modeltex-base` (OMG DD 1.1).

## Documentation & Files

- [Manual (PDF)](docs/manual.pdf)
- [Quick Reference (PDF)](docs/quickref.pdf)
- [Web Documentation (EN)](docs/index.html)
- [Web Documentation (PT-BR)](docs/pt/index.html)
- [Standalone Examples](examples/README.md)

## Build Commands

```powershell
latex modeltex-agents.ins
pdflatex modeltex-agents-tests.tex
lualatex modeltex-agents-tests.tex
pdflatex modeltex-agents.dtx
pdflatex modeltex-agents.dtx
pdflatex modeltex-agents-quickref.tex
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
