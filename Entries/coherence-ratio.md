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
version: v10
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
- status/v10
- status/new-editorial-draft
verse-s: 2
verse-c: 4
verse-i: 32
verse-size: 43
verse-E: 0
verse-mi: 0
verse-md: 0
verse-mi-size: 0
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

Entered in v10, *The Architecture of Coherence* (December 2026), from the v10 candidate register. Provenance: 16 December · CH01 measurement discussion. Evidence status: Candidate metric. Domains as proposed in the pack: AI, operations, governance. Family assignment is provisional; no order-of-arrival number is assigned.
