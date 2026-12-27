# Changelog

## 0.6.0 - 2026-12-19

- Objective diagrams (`node=aris sub goal`), product/service trees (`node=aris sub product`), `\ArisProduct`, `\ArisPAD` (product allocation diagram) and `\ArisExchange` (exchange of products between units).
- Examples `ex-goals` and `ex-product`; manual section.

## 0.5.0 - 2026-12-19

- ARIS organizational chart: `\ArisSubFunctions` gains `dir=row` (bus) and `dir=col` (spine) layouts and `node=aris sub org`.
- ARIS House: views joined by double arrows; the view labels (`\ArisHouseOrg`, ...) can list the model types.
- Examples `ex-orgchart` and `ex-house`; the book's organizational chart is drawn with the package.

## 0.4.0 - 2026-12-19

- Notation themes: `aris theme=original|express|architect` (per picture or with `\tikzset`), with vector icons, gradients and shadows reproducing the ARIS Express and ARIS Business Architect symbols.
- Example `ex-themes`; the book's 20 EPC/eEPC figures are now drawn with the package.

## 0.3.0 - 2026-12-19

- Value-added chain diagrams: `\ArisChainRow` (row of chevrons) and `\ArisSupport` (support bar).
- Function trees and decomposition of chevrons: `\ArisSubFunctions` (`dir=right` or `dir=down`).
- Function allocation diagrams: `\ArisFAD` (organization units, goals, systems, data and documents around a function).
- Examples `ex-chain`, `ex-fad`, `ex-ftree`; manual section; site cards (EN and PT).

