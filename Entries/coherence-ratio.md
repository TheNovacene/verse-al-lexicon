---
title: 'coherence ratio'
aliases:
- 'coherence-ratio'
- 'coherence ratio'
glyph-prefix: 🧬
glyph-family: measurement
dimensions:
- mechanic
- speculative
domains:
- ai-design
- governance
version: v10-candidate
status: new-editorial-draft
word-class: noun
phonetic: null
epistemic-status: 'Candidate metric'
source: '16 December · CH01 measurement discussion'
date: '2026-12-16'
family-assignment: provisional
tags:
- glyph/measurement
- dimension/mechanic
- dimension/speculative
- domain/ai-design
- domain/governance
- status/v10-candidate
- status/new-editorial-draft
verse-s: null
verse-c: null
verse-i: null
verse-size: null
verse-E: null
verse-mi: null
verse-md: null
verse-mi-size: null
---

# 🧬 coherence ratio ⚙ + ✶

**Noun**

## 🧬 Etymology

English compound: coherence ratio. Used here in the specific Verse-al sense defined below.

## ⚙ Definition

C_r = V_c / V_e, where V_e is the arrival rate of relevant external demands and V_c is effective coherent capacity in the same units. Below 1 suggests sustained overload; at 1 there is no nominal reserve; above 1 suggests nominal headroom.

## 🌀 Expanded Usage and Contextual Notes

Undefined when demand is zero. Under constant rates with a non-empty or growing queue, backlog grows approximately max(0,V_e−V_c) per period from an empty queue; for an existing backlog use B_next = max(0,B+arrivals−completions). Report variability, deadlines, risk and actual completion.

## 📖 Practical Expressions

Forty-five qualifying decisions per day against sixty new demands gives 0.75 and a potential fifteen-unit daily backlog.

## ⟡ Related Terms

- [[coherence-capacity]]
- [[coherence-horizon]]
- [[preservation-index]]
- [[speed-of-coherence]]

## Editorial Note

v10 candidate from *The Architecture of Coherence* (17 December 2026), for editorial review; not a release. Provenance: 16 December · CH01 measurement discussion. Evidence status: Candidate metric. Domains as proposed in the pack: AI, operations, governance. Family assignment is provisional; graph metrics are null until recalculated over the merged vault; no order-of-arrival number is assigned.
