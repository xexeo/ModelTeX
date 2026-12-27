<p align="center"><img src="logo.svg" alt="ModelTeX-odm logo" width="440"></p>

# ModelTeX-odm (`v0.1.0`)

**Estado:** repositório de preparação.
**Norma de referência:** [ODM 1.1](https://www.omg.org/spec/ODM/1.1).

## OMG ODM 1.1 Coverage

- **Ontology Packages & Imports:** `\ODMOntology` (`<<owlOntology>>`, enclosing group frame or standalone package) and `\ODMImports` (`<<owl:imports>>`).
- **Classifiers & Instances:** `\ODMClass` (`<<owlClass>>`), `\ODMDatatype` (`<<rdfsDatatype>>`), `\ODMIndividual` (`<<owlIndividual>>` with underlined UML instance notation and optional slots), `\ODMProperty` (`<<objectProperty>>` / `<<datatypeProperty>>`), and `\ODMEnumeration` (`<<owl:oneOf>>`).
- **OWL Restrictions & Axioms:** `\ODMRestriction` (`<<someValuesFrom>>`, `<<allValuesFrom>>`, `<<hasValue>>`, `<<cardinality>>`, `<<minCardinality>>`, `<<maxCardinality>>`, `<<exactCardinality>>`), `\ODMRestrictionLink`, `\ODMDisjoint` (`<<owl:disjointWith>>`), and `\ODMEquivalent` (`<<owl:equivalentClass>>` / `<<owl:equivalentProperty>>`).
- **Core Connectors:** `\ODMSubClassOf` (hollow generalization triangle), `\ODMTypeOf` (`<<rdf:type>>`), and `\ODMObjectProp` (directed property arrow with multiplicities and characteristics).
- **OMG DD 1.1 & Print-Ready Monochrome:** Phase-1 validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` pure black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Dependencies

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
