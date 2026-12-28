<p align="center"><img src="logo.svg" alt="ModelTeX-playingcards logo" width="440"></p>

# ModelTeX-playingcards (v0.3.0)

`modeltex-playingcards` is a literate LaTeX/TikZ package for typesetting playing cards, hands, tableaus, draw piles, and card-play flows across traditional and tabletop card families on top of `modeltex-base` (OMG Diagram Definition 1.1).

## Supported Card Families

- **French Deck:** Standard 2-color and tournament 4-color suits ($\spadesuit$, $\heartsuit$, $\diamondsuit$, $\clubsuit$) with exact mirrored corner indices.
- **Spanish Deck (*Baraja Española*):** *Oros*, *Copas*, *Espadas*, and *Bastos* with traditional *pintas* inner border breaks and mirrored corner numerals.
- **Full Tarot:** Bespoke clean-room vector emblems for all **22 Major Arcana (`0`–`XXI` / `0`–`21`)**, all **56 Minor Arcana** (Wands, Cups, Swords, Pentacles), and **French Tarot trumps**.
- **Hanafuda:** Representative floral months across *Bright*, *Animal*, *Ribbon*, and *Chaff* tiers.
- **TCG, Super Trunfo, Monopoly & Symbol Cards (`v0.3.0`):** Structured sub-area frames (`deck=tcg|trunfo|monopoly|symbol|custom`) accepting arbitrary TikZ/LaTeX `art=`, `type=`, striped `rows=`, `stats=`, `theme=`, `DG::Image` artwork (`image=`), and strict `[monochrome]` print output.

## Documentation & Files

- [Manual (PDF)](docs/manual.pdf)
- [Quick Reference (PDF)](docs/quickref.pdf)
- [Web Documentation (EN)](docs/index.html)
- [Web Documentation (PT-BR)](docs/pt/index.html)
- [Standalone Examples](examples/README.md)

## Build Commands

```powershell
latex modeltex-playingcards.ins
pdflatex modeltex-playingcards-tests.tex
lualatex modeltex-playingcards-tests.tex
pdflatex modeltex-playingcards.dtx
pdflatex modeltex-playingcards.dtx
pdflatex modeltex-playingcards-quickref.tex
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
