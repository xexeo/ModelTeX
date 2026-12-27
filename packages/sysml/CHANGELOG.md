# Changelog

## 0.2.0 — 2026-12-20

- Complete coverage of SysML 1.7: nine diagram kinds, with the frame and heading for each (`bdd ibd par req pkg act stm sd uc`); `sd` uses `umlsequence`, the others `umldiagram` or a plain picture.
- New elements: actor blocks, signals, enumerations, data types, flow specifications, units, quantity kinds, stereotypes, metaclasses, extension, view, viewpoint, test case; packages, models, model libraries, profiles, subsystems; import, access, conform, expose; generalization sets; association blocks.
- Ports with `type=`; provided and required interfaces (`\SysProvided`, `\SysRequired`); `\SysPartFrame`; multiplicities at connector ends.
- Callouts: rationale, problem, notes, annotation lines; allocation compartments; derived requirement compartments.
- Activity extensions: control operator, noBuffer/overwrite/optional nodes, continuous, discrete and probability flows, allocation partitions and callouts.
- Twelve examples, each checked by eye; manual with an introduction to the method (MBSE, the four pillars, a way of working), one section per diagram family and a coverage table.

## 0.1.0

First version: block definition, internal block, requirement and parametric diagrams, diagram frame with heading, requirement relations, flow ports and item flows. Built on modeltex-uml.
