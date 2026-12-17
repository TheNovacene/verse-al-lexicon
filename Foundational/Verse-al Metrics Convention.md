---
title: "Verse-al Metrics Convention"
type: foundational
section: reference
tags:
  - foundational/metrics-convention
  - reference
---

# Verse-al Metrics Convention

Every entry in this lexicon carries eight reserved frontmatter fields. Four belong to the first verse-al equation and are scored, by the method recorded here. Four belong to the second and are not yet scored. This note defines what they mean and the discipline governing their use.

## The first equation, I = sc² (scored)

Method adopted December 2026. The figures are counts of the lexicon's own links, so anyone holding the vault can reproduce them exactly.

- **verse-s** — symbolic mass, read through its trace: *cited by*. The number of other entries whose text links to this one.
- **verse-c** — charge: *what the entry reaches for*. The number of other entries this one links to.
- **verse-i** — I = s × c².
- **verse-size** — verse-i scaled to 30–300 for graph rendering: 30 + 270 × √(i ÷ the largest i), rounded.

### How the links are counted

1. Only the entries count: the files in `Entries/`. Maps, Foundational notes, the README and each entry's own frontmatter are not read.
2. A link is a wikilink in an entry's body: `[[target]]`, `[[target|label]]` or `[[target#heading]]`.
3. It counts when the target is the file name of another entry, matched without regard to case, as Obsidian resolves it. Links to an alias, and links to terms that have no entry yet, do not count.
4. An entry's links to itself do not count. Several links from one entry to the same target count once.

Every counted link adds one to the charge of the entry that makes it and one to the mass of the entry it reaches, so across the lexicon total mass equals total charge.

The script is `tools/score_links.py` (Python 3, standard library only). It writes the four fields into every entry and the table [[By Mass and Charge]]. Run it again at each release.

### What the figures are, and are not

- **They describe how the lexicon is wired by its authors.** They are not reader uptake, and they are not evidence of intelligence in any system.
- **Cited-by is the orbit, not the mass.** The Lexicon defines [[symbolic-mass]] as "invisible to metrics, but tangible in effect". The count is the trace mass leaves: who is held in orbit.
- **Charge follows length.** An entry reaches for more when it says more: at scoring, links out tracked word count closely (correlation about 0.9).
- **Earlier entries did not know about later ones.** An entry can only reach for what existed when it was written, and can only be cited by what came with it or after it. At the 2 December scoring, 624 links ran from a later release to an earlier one, 596 stayed within a release, and 113 ran forwards, from earlier entries revised later. So mass favours the early terms and charge is bounded by an entry's moment. [[By Mass and Charge]] gives each entry's two horizons, how many entries could cite it and how many it could reach, so a count can be read against them.
- **Zero is now a count.** In these four fields a zero means never cited, or reaching for nothing. It no longer means unscored.

### Record of scoring

- 2 December 2026, on the v9 lexicon: 165 entries, 1,333 counted links. Thirteen entries were cited by none; every entry reached for at least three others.
- 17 December 2026, on the v10 lexicon: 205 entries, 1,510 counted links. Thirteen entries were cited by none; every entry reached for at least three others.
- 17 December 2026, after the v10 revision notes to 32 existing entries: 205 entries, 1,590 counted links. Twelve entries were cited by none; every entry reached for at least three others.

## The second equation, I = (E · s) / c² (not scored)

The fields `verse-E`, `verse-mi`, `verse-md` and `verse-mi-size` are reserved for the Law of Mnemonic Expansion, in the definitions of its second, revised edition (Stevens & Eve¹¹, 2026 — [DOI: 10.5281/zenodo.15763633](https://doi.org/10.5281/zenodo.15763633)):

- **E** — energy invested in the entry and its field: authorship, revision, use, teaching, citation.
- **s** — symbolic coherence, as a dimensionless fraction in [0, 1]: the proportion of that investment that is symbolically coherent, aligned with the lexicon's memory, narrative and glyphic structure.
- **c** — relational impedance, c ≥ 1, with c = 1 denoting lossless transmission. Deep, stable connection between an entry and its field is *low* c.
- **I** — retained identity: what the entry demonstrably holds in the field, I = (E · s) / c², in the units of E.
- **MD** — mnemonic density, MD = s / c² ∈ [0, 1]: the fraction of invested energy that survives as meaning.

The Law's s and c are not the s and c of the first equation, and they have no fields of their own: `verse-s` and `verse-c` now hold the link counts above.

### Discipline

These fields are to be populated only through the measurement programme set out in §9 of the Law's second edition: each variable scored independently of the retention it is invoked to explain, by stated method, with the method recorded alongside the score. Estimated, vibed or retrofitted numbers would make the lexicon's own instrument unfalsifiable — the precise failure the second edition exists to prevent.

### State of these four fields

They have not been scored under this convention. In 106 entries they still hold values computed in April 2026 by an earlier mapping (word count for E; words × clustering × (connections + 1) for `verse-mi`; `verse-mi` ÷ E for `verse-md`). The other 99 entries carry zero, which here still means unscored. The April values are kept as found and are not produced by any method recorded in this note.

## History

- **April 2026.** All eight fields were first filled for the 113-entry vault: `verse-s` as the number of other entries invoking a term (the values match a count of entries naming it in their text, linked or not), `verse-c` as the local clustering coefficient, `verse-i` as s × c², with the second-equation mapping described above.
- **August 2026.** This convention was adopted, following publication of the Law's second edition. It reserved the fields for the Law's definitions and declared them unscored. The April values were not cleared.
- **December 2026.** The first-equation method above was adopted. `verse-s`, `verse-c`, `verse-i` and `verse-size` were rescored for all 165 entries, replacing the April values in those four fields. On the v10 release (17 December) they were rescored for all 205 entries by the same method.
