# Especificação Padrão de Logos — Família ModelTeX

Todos os logos da família **ModelTeX** seguem uma linguagem visual única e horizontal (**ícone à esquerda + texto à direita**). Nunca use layout empilhado (texto embaixo do ícone) nem invertido (texto à esquerda do ícone).

## 1. Estrutura e Geometria (SVG horizontal)
- **Altura do `viewBox`:** `176` unidades (`height="176"`).
- **Largura do `viewBox`:** ajustada ao comprimento do nome sem sobras excessivas nem corte à direita (ex.: `665` para `ModelTeX`, `695`–`735` para sufixos curtos como `-er`/`-uml`/`-dfd`/`-bpmn`, até `825`–`885` para sufixos longos como `-pertcpm`/`-archimate`/`-organogram`).
- **Ordem obrigatória:** quadradinho à esquerda (`transform="translate(12 16) scale(2.25)"`, ocupando `144×144 px`) e bloco de texto à direita iniciando em `x="184"`.

## 2. Ícone ("Quadradinho" 64×64)
- **Moldura:** quadrado branco arredondado `x="2" y="2" width="60" height="60" rx="12"`, preenchimento `#FFFFFF`, borda azul-marinho `#1B2540`, `stroke-width="2.5"` (no `favicon.svg`, `2.6`).
- **Estilo gráfico:** cores chapadas (*flat*), **sem gradientes**, sem sombras, `stroke-linecap="round"`, `stroke-linejoin="round"`. Deve permanecer legível em `32×32 px` (no máximo 3–4 formas geométricas simples representando o tipo de diagrama, sem símbolos registrados/trademarks).
- **Brilho dourado obrigatório (canto superior direito):** todos os quadradinhos trazem a estrela/faísca de 4 pontas em dourado `#E08A2E`:
  ```xml
  <path fill="#E08A2E" d="M53.5 5.5q1.1 4.2 5.3 5.3-4.2 1.1-5.3 5.3-1.1-4.2-5.3-5.3 4.2-1.1 5.3-5.3Z"/>
  ```
  O desenho interno do motivo deve deixar o canto superior direito livre para não colidir com o brilho.

## 3. Tipografia (Fontes Padronizadas)
Todos os logos usam **exatamente as mesmas famílias de fonte**:

- **Wordmark principal (`ModelTeX-<tipo>`):**
  - `font-family="Bahnschrift, 'Segoe UI', system-ui, sans-serif"`
  - `font-weight="700"`
  - `font-size`: `72` para pacotes de nome curto/médio (`64`–`68` apenas para sufixos muito longos como `-organogram`, `-archimate`, `-pertcpm`); `86` no logo principal `ModelTeX`.
  - `letter-spacing="-1.2"` (`-1.5` no `ModelTeX`).
  - **Cor do wordmark:**
    - O prefixo `ModelTeX` inteiro (incluindo o **`M` maiúsculo**) é sempre azul-marinho **`#1B2540`**.
    - O sufixo **`-<tipo>`** usa a cor de destaque do pacote.
    - Exceção exclusiva do portal guarda-chuva **ModelTeX**: `Model` em `#1B2540` e `TeX` em `#5B3FC4` com o `E` levemente rebaixado (`dy="12"` no `E` e `dy="-12"` no `X`).
- **Barra de acento:** retângulo fino dourado `#E08A2E` sob o início do nome (`x="188" y="128" width="44" height="4" rx="2"`).
- **Subtítulo:**
  - `font-family="'Segoe UI', system-ui, sans-serif"`
  - `font-size="19"`, `font-weight="600"`, `letter-spacing="2.0"`, `fill="#4F5D75"`
  - Posição: `x="246" y="137"` (alinhado à barra dourada), formato `<TIPO EM MAIÚSCULAS> · LaTeX / TikZ`.

## 4. Paleta de Cores por Pacote
- **Base neutra da família:** Navy `#1B2540`, subtítulo `#4F5D75`, dourado `#E08A2E`, fundo do quadradinho `#FFFFFF`.
- **Cores de destaque (sufixo + traço/preenchimento suave do motivo):**
  - `ModelTeX` (hub): `#5B3FC4`
  - `ModelTeX-base`: `#4F5D75`
  - `ModelTeX-bpmn`: `#16474D`
  - `ModelTeX-uml`: `#5B3FC4`
  - `ModelTeX-er`: `#2E7D6B`
  - `ModelTeX-dfd`: `#C0392B`
  - `ModelTeX-idef`: `#7A4EC4`
  - `ModelTeX-pertcpm`: `#D35400`
  - `ModelTeX-aris`: `#1F6FB2`
  - `ModelTeX-organogram`: `#6C7A89`
  - `ModelTeX-archimate`: `#B7950B`
  - `ModelTeX-dmn`: `#25658F`
  - `ModelTeX-bmm`: `#A45C25`
  - `ModelTeX-essence`: `#7852A9`
  - `ModelTeX-tables`: `#277583`
  - `ModelTeX-quadrants`: `#425BA0`

## 5. Arquivos Derivados a Entregar
Em cada repositório (raiz e `docs/`):
1. `logo.svg` e `docs/logo.svg` — banner vetorial horizontal.
2. `logo.png` e `docs/logo.png` — PNG com **fundo transparente**, recortado de forma justa com margem uniforme de `16 px` em todos os lados e altura padronizada (~`208 px`, largura proporcional ~`790–1000 px`), sem margens mortas assimétricas.
3. `favicon.svg` e `docs/favicon.svg` — apenas o quadradinho `64×64` (com o brilho dourado no canto superior direito).
