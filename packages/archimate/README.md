# modeltex-archimate

**Complete Open Group ArchiMate 3.2 Enterprise Architecture diagrams in LaTeX and TikZ**, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base).

- **Version:** `1.0.0` (Complete ArchiMate 3.2 Specification)
- **Author:** Geraldo Xexéo (Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro)
- **Website & Live Gallery:** [xexeo.github.io/ModelTeX-archimate](https://xexeo.github.io/ModelTeX/archimate/) ([Português](https://xexeo.github.io/ModelTeX/archimate/pt/))
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **License:** LPPL 1.3c

## Highlights (v1.0.0)

- **All 60 ArchiMate 3.2 elements** across all 7 layers:
  - **Motivation (10):** `\Stakeholder`, `\Driver`, `\Assessment`, `\Goal`, `\Outcome`, `\Principle`, `\Requirement`, `\Constraint`, `\Meaning` (cloud), `\ArchiValue` (ellipse)
  - **Strategy (4):** `\Resource`, `\Capability`, `\ValueStream`, `\CourseOfAction`
  - **Business (13):** `\BusinessActor`, `\BusinessRole`, `\BusinessCollaboration`, `\BusinessInterface`, `\BusinessProcess`, `\BusinessFunction`, `\BusinessInteraction`, `\BusinessEvent`, `\BusinessService`, `\BusinessObject`, `\Contract`, `\Representation`, `\Product`
  - **Application (9):** `\ApplicationComponent`, `\ApplicationCollaboration`, `\ApplicationInterface`, `\ApplicationFunction`, `\ApplicationInteraction`, `\ApplicationProcess`, `\ApplicationEvent`, `\ApplicationService`, `\DataObject`
  - **Technology (13):** `\TechnologyNode` (`\ArchiNode`), `\Device`, `\SystemSoftware`, `\TechnologyCollaboration`, `\TechnologyInterface`, `\Path`, `\CommunicationNetwork`, `\TechnologyFunction`, `\TechnologyProcess`, `\TechnologyInteraction`, `\TechnologyEvent`, `\TechnologyService`, `\Artifact`
  - **Physical (4):** `\Equipment`, `\Facility`, `\DistributionNetwork`, `\Material`
  - **Implementation & Migration (5):** `\WorkPackage`, `\Deliverable`, `\ImplementationEvent`, `\Plateau`, `\Gap`
  - **Composite, Containers & Junctions:** `\Location`, `\ArchiLayer`, `\ArchiGroup` (`\Grouping`), `\ArchiAnd`, `\ArchiOr`
- **All 11 normative relationships** (plus directional Access variants and Directed Association): `\ArchiCompose`, `\ArchiAggregate`, `\ArchiAssign`, `\ArchiRealize`, `\ArchiServing`, `\ArchiAccess`, `\ArchiAccessRead`, `\ArchiAccessReadWrite`, `\ArchiAccessNone`, `\ArchiInfluence`, `\ArchiTrigger`, `\ArchiFlow`, `\ArchiSpecialize`, `\ArchiAssoc`, `\ArchiAssocDirected`.
- **Single literate source:** `modeltex-archimate.dtx` generates both `modeltex-archimate.sty` and the full manual with rendered visual catalogs and viewpoints.
- **Verified on both pdfLaTeX and LuaLaTeX** across all 10 standalone examples in `examples/`.

## Build from Source

```bash
latex modeltex-archimate.ins
lualatex modeltex-archimate.dtx
lualatex modeltex-archimate.dtx
```
