# ModelTeX-3ddice — Roadmap de Expansão (`v0.1.1` → `v0.2.0`)

Plano incremental em 4 rodadas aprovado pelo autor (incrementando o *patch* `Z` nas rodadas intermediárias e promovendo para `v0.2.0` na rodada final):

## Rodada 1 — `v0.1.1` *(concluída)*: Sólidos de Catalan e $D_x$ altos usados em jogos reais
- **`d32`**: icosaedro truncado (12 pentágonos + 20 hexágonos — bola de futebol / jogos esportivos).
- **`d36`**: trapezoedro de 36 faces / substituto de pares 2d6 (`1`–`36`).
- **`d48`**: octaedro disdyakis / hexacisoctaedro (sólido de Catalan, maior isoedro de simetria octaédrica; *The Dice Lab*).
- **`d50`**: bipirâmide / trapezoedro de 50 faces (Lou Zocchi / *GameScience*).
- **`d60`**: hexecontaedro deltoidal (sólido de Catalan, isoedro comercialmente produzido; *The Dice Lab*, dado universal).
- **`d120`**: triacontaedro disdyakis (maior sólido de Catalan / maior isoedro possível com simetria icosaédrica; *The Dice Lab*, 2016).
- Regeneração via pipeline Python (`models.py` → `nets.py` → `ink.py` → `texdata.py`), incorporação no `.dtx`/`.ins`, testes `pdfLaTeX` e `LuaLaTeX`, atualização de `manual.pdf`, `quickref.pdf` e páginas web EN/PT-BR.

## Rodada 2 — `v0.1.2` *(concluída)*: Seleção `result=`, conjuntos `\DiceRoll` e variantes de jogo
- Chave **`result=<k>`** em `\DiceThreeD` para orientar qualquer face/vértice/aresta numerada $k$ para o topo (sem calcular ângulos `x/y/z` manualmente).
- Comando **`\DiceRoll[options]{spec}`** para compor lançamentos/conjuntos de dados e GNFA (ex.: 4 dados de Ur, par de percentil `d100p`, 4dF).
- **Novos modelos de mesa reais:**
  - `d100t` (dado de dezenas `00`–`90` para par de percentil com `d10`);
  - `backgammon` (cubo dobrador `2, 4, 8, 16, 32, 64`);
  - `poker` (dado de pôquer `9, 10, J, Q, K, A`);
  - `rapa` (pião tradicional português `R, A, P, A`);
  - `teetotum6` e `teetotum8` (piões ingleses tradicionais).

## Rodada 3 — `v0.1.3` *(concluída)*: GNFA históricos poliédricos/convexos em 3D
- **`ur`** e **`ur1`**: tetraedros de pontas marcadas do Jogo Real de Ur (2 pontas = D2 prático; 1 ponta = 1/4).
- **`pachisi`** (*Pāśā* / Chaupar): dado longo prismático quadrangular com pontas cônicas (`1, 2, 5, 6`).
- **`daldos`**: dado longo escandinavo (`A, II, III, IIII`) com pontas piramidais.
- **`senet`**: meia-vareta semi-cilíndrica de Senet (face plana clara vs dorso convexo escuro).
- **`yut`** e **`yutb`**: bastão de Yutnori coreano (padrão e variante *baek-do*).
- **`hakata1`**–**`hakata4`**: os quatro tabletes entalhados da África Austral (*Chitokwadzima*, *Chirume*, *Kwami*, *Nokwara*).

## Rodada 4 — `v0.2.0` *(concluída)*: Motor multi-peças + GNFA orgânicos e em cadeia
- Generalização de `\mtdBody` para ordenação por profundidade de $k$ sub-peças convexas (`\mtdMultiPart` / z-sort) e suporte a modelos sem planificação obrigatória.
- **`cowrie`**: búzio (*kauri* / *cowrie shell*) em 3D estilizado (boca dentada para cima vs dorso liso).
- **`patolli`**: feijão achatado de Patolli com furo branco em uma face.
- **`peachpit`**: caroço/semente de *Bowl Game* / *Hubbub* (face pintada vs natural).
- **`obi`**: gomo de noz-de-cola (4 gomos no lançamento).
- **`astragalus`**: astrágalo (*tali*) low-poly de 4 faces não-equiprováveis (`1, 3, 4, 6`).
- **`opele` + `\OpeleThreeD[options]{8-bit}`**: corrente de Ifá em arco com 8 meias-cascas abertas (`1`) ou fechadas (`0`) representando os 256 *Odù*.
- Promoção final de versão para **`v0.2.0`** sincronizada em `.dtx`, `.sty`, `manual.pdf`, `quickref.pdf`, `docs/index.html`, `docs/pt/index.html`, `TODOLIST.md` e `ROADMAP.md`.
