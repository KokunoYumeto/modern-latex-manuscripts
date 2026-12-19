# Adopt or Mirror a Work

This is the operational layer of the project: a board for adopting, mirroring,
checking, or extending a bounded author/work corpus. The existing archive maps,
source shelves, reader shelves, manifests, and receipts remain the authoritative
record of what bytes and claims already exist. This page does not replace them.

Use the [machine-readable board](../manifests/adopt.json) for automation or a
Mathematics Commons mirror. Use the
[complete author/work/series/language/corpus index](adopt-index.md) for a
single human-readable view of all 67 rows, including priority, readiness,
controlled coverage class, detailed coverage state, and next cursor. Use the
[adoption issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=adopt.yml)
to announce a scope or mirror. Use the dedicated
[handback issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=handback.yml)
to return a result, partial checkpoint, paused scope, or withdrawal.

## Three Different States

| State | Meaning |
|---|---|
| **Current work** | A project lane is actively advancing the scope. Independent checking and declared parallel mirrors are welcome, but the row is not an unclaimed assignment. |
| **Ready for adoption** | Existing readers, sources, maps, or an exact continuation cursor make a bounded contribution possible now, but current project compute is not allocated to it. No exclusive owner is asserted. |
| **Future** | The author or corpus is worth exposing, but exact source or cursor evidence is not yet bound for a responsible production start. Source discovery or intake binding comes first. |

`ready_for_adoption` means the current project has not allocated compute to
advance that bounded row; substantial existing work may already be present, and
a claim remains nonexclusive. `future` means the exact source basis or
continuation cursor needed for a responsible production start is not yet bound.
Neither state—and especially absence—may be inferred from one reader, source,
directory, package, or other storage surface. Reconcile `archive_path`,
`related_paths`, `source_basis`, `coverage_state`, and `next_cursor` across all
preserved generations first.

`Priority` measures likely mathematical/public value, not quality or prestige.
`Readiness` measures how directly a contributor can begin from current GitHub
evidence. Neither field certifies a translation or source edition.

## Seven Coverage Classes

`coverage_class` is a controlled, deliberately coarse summary of the exact row
scope. It does not replace `coverage_state`, the map, or source evidence:

| Class | Rows | Meaning |
|---|---:|---|
| **complete** | 25 | The declared bounded target scope is stored terminally; pending review or an UNCHECKED label does not change storage coverage. |
| **active** | 1 | Substantive current bytes form a maintained moving generation or frontier, without a stable terminal claim. |
| **partial** | 12 | One coherent bounded subset exists and an identifiable layer or continuation remains. |
| **scattered** | 3 | Substantive bytes exist across uneven, heterogeneous, or conflicting surfaces without one honest common frontier. |
| **weak** | 14 | A nominal target surface exists, but its source, custody, control, assembly, or provenance binding has a material defect or absence. |
| **source-only** | 11 | Source-intake or editable target-source bytes exist without a matching promoted direct reader for the row. |
| **unworked** | 1 | No exact work bytes are yet bound for the row; architecture or a named gap alone is not production. |

These classes describe the exact board row, not an author's entire corpus and
not mathematical quality. `unworked` must never be inferred from one empty
storage surface when `source_basis` or `next_cursor` identifies work elsewhere;
that external generation must first be bound and reconciled.

The machine board makes this non-certification rule explicit with
`item_certification_default: no_certification_asserted`. All 67 rows inherit
that value, regardless of words such as `complete`, `current`, `public`,
`source_checked`, or `source_witnessed` in coverage prose. Version 2 permits no
row-level certification override: the exact 23-field item contract rejects an
extra certification field until a later evidence-backed schema version defines
one.

## Independently Governed Stacks Layer

Board ID `stacks-commons-layer` implements the Commons architectural decision,
not an upstream fork claim. The [human specification](stacks.md) separates one
exact read-only upstream pin, a namespaced Commons overlay, deterministic
composition, an optional distinctly titled GFDL-compliant modified edition,
and periodic upstream synchronization. Upstream remains respected and useful,
but its acceptance is not a Commons approval gate. The official upstream
reference is now pinned at commit
`a04446e57ec1fbc252a871afcec7752fb2807b14`, tree
`3feeb703b931a6e7259782c10e7d1575adc83e5e`; the exact license and raw-readback
evidence are in [`manifests/stacks-pin.json`](../manifests/stacks-pin.json).
The repository-owned [`manifests/stacks-overlay.json`](../manifests/stacks-overlay.json)
registry has zero entries. It now binds a strict
[`stacks-overlay-entry/v1` candidate schema](../manifests/stacks-entry.schema.json),
the offline [`candidate validator`](../scripts/check-stacks-entry.py), and
[synthetic valid/invalid regressions](../scripts/test-stacks-entry.py).
A successful candidate replay is reported only as
`VALID_CANDIDATE_UNREGISTERED`: it is not registration, proof of the declared
Git commit/tree, mathematical certification, or build readiness.
[`manifests/stacks-compose.json`](../manifests/stacks-compose.json) also binds the exact validator-only
[`scripts/stacks-preflight.py`](../scripts/stacks-preflight.py) and its
[`BLOCKED_EMPTY_OVERLAY_REGISTRY` result](../manifests/stacks-preflight.json).
Replay it with `python scripts/stacks-preflight.py --root . --expect BLOCKED_EMPTY_OVERLAY_REGISTRY`.
Exit 0 in expected-outcome mode proves only
that exact block; a normal valid blocked run exits 20. Contract v1 rejects a
nonempty registry, and the separate composition executor remains unbound.
These are control-plane bytes: no upstream tree has been copied into Commons,
and there are zero accepted candidates, overlay entries, or content bytes, zero composition runs or
outputs, and no composed build or modified edition.

## Current Work

| Board ID | Scope | Maintained as | Existing surface | Parallel contribution |
|---|---|---|---|---|
| `noether-de-auth` | Emmy Noether, German (source text) | Kokuno Yumeto project authority lane | [Noether map](noether-map.md) | Compare a reading with the original print and distinguish the base text from the emended text. [Edition](https://github.com/KokunoYumeto/emmy-noether#german-source-text). |
| `fga-foundements` | FGA separate French and English editions | Kokuno Yumeto project coordination | [FGA map](fga-map.md) | Check one Exposé, Commentaires range, erratum, or graph residual without creating a bilingual front reader. |
| `verdier-thesis` | Jean-Louis Verdier, Des catégories dérivées des catégories abéliennes | Kokuno Yumeto project coordination | [Verdier map](verdier-map.md) | Compare the 1996 volume with the four readers. Preserve the author’s unfinished ending. [Edition](https://github.com/KokunoYumeto/verdier-categories-derivees). |
| `tohoku-paper` | Alexander Grothendieck, Sur quelques points d’algèbre homologique | Kokuno Yumeto project coordination | [Tôhoku map](tohoku-map.md) | Review the two French texts and English translation on printed pp. 119–221. [Edition](https://github.com/KokunoYumeto/grothendieck-tohoku). |
| `weber-algebra` | Heinrich Weber, Algebra, Volumes I–III | Kokuno Yumeto project lanes | [Weber map](weber-map.md) | Review the published German and English readers against the print, specifying volume and page. For the archived extracts, choose the volume and language explicitly. The German Volume I review reaches printed p.125. Compare the English Volume I files separately. The Volume II records refer to Section 143 and Section 176, and to source p.643. [Edition](https://github.com/KokunoYumeto/weber-lehrbuch-der-algebra). |
| `stacks-commons-layer` | Independently governed Stacks-derived Commons reference layer | Mathematics Commons | [Commons Stacks architecture and intake](stacks.md) | Coordinate one Commons namespace writer; validate one exact unregistered candidate; independently verify its Git identity and review scope; then separately approve registration before binding any composition executor or output. |

The maintainer label describes current coordination, not ownership of the
underlying mathematics and not an exclusive reservation. Declared overlap is
useful when it creates an independent comparison rather than an untraceable
replacement.

“Noether” and “Grothendieck school” remain useful human grouping labels, but
the retired `noether-multilingual` and `grothendieck-school` umbrella IDs are
not claimable scopes. Claims use the concrete rows above or the unclaimed
language/work rows below. SGA, FAC, and GAGA are intentionally absent from
this operational split because their external publication surfaces are
independently maintained and are not claimable from this GitHub board.

## Ready for Adoption

Every row in this section is deliberately unclaimed. In the machine board,
`owner: null` means **unclaimed**, not “owner unknown”; `owner_scope` states
the bounded kind of work being offered. Claims declare visible, nonexclusive
overlap and do not convert the archive bytes into a claimant's property.

| Board ID | Priority | Author/work | Readiness | Bounded start |
|---|---|---|---|---|
| `noether-en` | High | Emmy Noether, English | Review-ready | Compare the notes in Papers 2, 4, 5, 13 and 40. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-es` | High | Emmy Noether, Spanish | Review-ready | Compare Paper 31 §§4–6 and the notes in Papers 2 and 30. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-fr` | High | Emmy Noether, French | Review-ready | Compare the formulas in Papers 24, 30 and 31. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-ru` | High | Emmy Noether, Russian | Review-ready | Compare Papers 41–43 and the different readings of formulas and notes. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-uk` | High | Emmy Noether, Ukrainian | Review-ready | Compare Papers 41–43 and the notes in Papers 2, 4–6, 9, 13, 30 and 31. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-isv` | High | Emmy Noether, Interslavic, both scripts | Review-ready | Compare the Cyrillic formulas against the Latin script and the German, including Papers 41–43. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-ko-corpus-v1-assembly` | High | Emmy Noether, Korean · collection | Review-ready | Compare the 19 papers of the earlier selection with the Korean collection and its notes. [Edition](https://github.com/KokunoYumeto/emmy-noether#read-or-download-an-edition). |
| `noether-ko-review` | High | Emmy Noether, Korean · Paper 2 | Review-ready | Check the displays in the note to Paper 2 against the German. [Edition](https://github.com/KokunoYumeto/emmy-noether#read-or-download-an-edition). |
| `noether-ko-p09` | High | Emmy Noether, Korean · Paper 9 | Review-ready | Review Paper 9 in the Korean collection, including the boundary of the earlier extract. [Edition](https://github.com/KokunoYumeto/emmy-noether#read-or-download-an-edition). |
| `noether-zh-r4-current` | High | Emmy Noether, Chinese, Simplified · Paper 31 | Review-ready | Compare Paper 31 §§4–6 in both scripts. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-zh-r5` | High | Emmy Noether, Chinese, Simplified · Papers 24–45 | Review-ready | Check Paper 45 and the readings in Papers 24, 32, 34, 35, 38 and 40 against the German. [Edition](https://github.com/KokunoYumeto/emmy-noether#read-or-download-an-edition). |
| `noether-zh-hant` | High | Emmy Noether, Chinese, Traditional characters | Review-ready | Compare Paper 31 §§4–6 against the Simplified Chinese and German texts. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-ja` | High | Emmy Noether, Japanese | Review-ready | Compare Papers 40 and 41 and the readings in 13, 30, 32, 35 and 42. Keep the base and emended versions separate. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-ar-p06` | High | Emmy Noether, Arabic | Continuation-ready | Preserve 50 of 197 segments in Paper 9. Check the separate readings in Papers 19, 30 and 40 and the bibliography. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-fa-p06` | High | Emmy Noether, Persian | Continuation-ready | Preserve 50 of 197 segments in Paper 9. Check the separate readings in Papers 19, 21, 30 and 40. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-id-p36` | High | Emmy Noether, Indonesian | Review-ready | Compare Papers 1–18 and the seven opening units of Paper 19. Retain the separate text of Paper 36. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/noether/). |
| `noether-vi-p01` | High | Emmy Noether, Vietnamese | Review-ready | Review Paper 1 in the two Vietnamese readers and compare the mathematics with the German. [Edition](https://github.com/KokunoYumeto/emmy-noether#read-or-download-an-edition). |
| `sylvester-v1` | High | James Joseph Sylvester, Collected Mathematical Papers, Volume I | Review-ready | Compare the three Korean drafts of Paper 41 at pp. 270–271 and 276–277. Check Japanese pp. 266, 267, 275, 277 and 283 against the assembled volume. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/working-texts/sylvester/). |
| `gordan-invariantentheorie-v1` | High | Paul Gordan, Invariant theory, Volume I | Review-ready | Check the 38 uncertain readings against a clearer copy of Volume I. Both languages extend beyond p. 28. [Edition](https://github.com/KokunoYumeto/paul-gordan). |
| `maxwell-treatise-v1` | High | James Clerk Maxwell, A Treatise on Electricity and Magnetism, Volume I | Exact-cursor | Supply printed pp. 80–110 between the two existing portions, then continue at p. 268. [Edition](https://github.com/KokunoYumeto/maxwell-treatise-electricity-magnetism). |
| `gibbs-papers-v1-p3` | High | J. Willard Gibbs, The Scientific Papers, Volume I, Paper III | Exact-cursor | Continue Paper III at printed p. 135. Check its overlap with p. 134. [Edition](https://github.com/KokunoYumeto/gibbs-scientific-papers). |
| `dedekind-gmw-i` | High | Richard Dedekind, Gesammelte Mathematische Werke, Band I | Exact-cursor | Check the end of item X at p. 100. Continue at p. 101 with the German and English texts. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/dedekind.zip). |
| `lie-foundations` | High | Sophus Lie, Theorie der Transformationsgruppen I–III | Review-ready | Compare the German texts of Volume II by printed page. The separate English fragments cover the opening and the passage around pp. 404–406. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/lie-engel/volume-II.zip). |
| `eisenstein-abhandlungen` | Medium | Gotthold Eisenstein, Mathematische Abhandlungen | Review-ready | Check printed p. 56 of the 1847 volume and continue with scan page 69. The 54 entries for papers and letters are separate texts. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/eisenstein/abhandlungen.zip). |
| `dedekind-stetigkeit` | High | Richard Dedekind, Stetigkeit und irrationale Zahlen | Review-ready | Compare §§5–7 in the German and English texts through p. 334, especially the proper names. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/dedekind.zip). |
| `dedekind-gmw-broad-readers` | Medium | Richard Dedekind, Gesammelte Mathematische Werke, Bands I-III broad working readers | Review-ready | Compare the earlier readers against I, pp. 1–100 and III, pp. 315–504. Establish exact limits for the remaining items. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/dedekind.zip). |
| `dedekind-dirichlet-remark` | Medium | Richard Dedekind, remark on Dirichlet's Works | Review-ready | Verify the existing two-page German/English remark and keep its one identity discoverable from both author maps. |
| `dirichlet-werke-ii-r23` | High | P. G. Lejeune Dirichlet, Werke Band II, items I-XLI plus Band I errata, R23 cumulative | Review-ready | Review Volume II, Papers I–XLI. Volume I includes the preliminaries and Papers I–XXXVI, with English drafts for I–IV. Check the original-language text against the printing before quoting it. [Volume I](../working-texts/dirichlet.zip) · [Volume II](../working-texts/dirichlet-II.zip). |
| `dirichlet-band-ii-paper-i` | High | P. G. Lejeune Dirichlet, Werke II Paper I | Review-ready | Review the separate source-checked German and English pair; do not use the unsafe selected-works scaffold. |
| `dirichlet-werke-ii-xxv` | High | P. G. Lejeune Dirichlet, Werke II item XXV | Repair-ready | Repair the formula and line-level defects over printed pp. 263–301 using the retained source witness and explicit repair queue. Start at the [Dirichlet map](dirichlet-map.md). |
| `dirichlet-werke-ii-xxvii` | High | P. G. Lejeune Dirichlet, Werke II item XXVII | Repair-ready | Check the provisional German text on pp. 309–344 against the scan, then check the English clause by clause. Start at the [Dirichlet map](dirichlet-map.md). |
| `dirichlet-selected-works-repair` | Medium | P. G. Lejeune Dirichlet, selected-works scaffold | Repair-ready | Establish the exact represented-work register, reproduce the documented defects, and repair only one source-bound range at a time. |
| `riemann-werke-sync` | High | Bernhard Riemann, broader *Gesammelte mathematische Werke* draft | Repair-ready | Recover or produce an exact post-trim source/control package for the current 511-page reader without conflating it with stale 512-page controls. Start at the [Riemann map](riemann-map.md). |
| `cayley-repair` | High | Arthur Cayley, collected papers | Repair-ready | Choose a small range, recover its source witness, and perform a page-level glyph/source audit before re-promotion. Start at the [Cayley map](cayley-map.md). |
| `hecke-zahlentheorie` | High | Erich Hecke, *Vorlesungen über die Theorie der algebraischen Zahlen* | Review-ready | Audit completeness, chapter/page resets, and publisher matter in the 184-page assembly. Start at the [additional-author map](cluster-map.md). |
| `killing-transformationsgruppen` | High | Wilhelm Killing, transformation groups | Expansion-ready | The current reader is only the twelve-page second part; bind the missing parts before building an author-level reader. Start at the [additional-author map](cluster-map.md). |
| `einstein-annalen` | High | Albert Einstein, *Annalen der Physik* contributions | Intake-ready | Bind the observed source-intake files to a work register, then choose one bounded paper. See the [source-intake note](../manifests/source-intake/20260623_math_annalen_90_96_and_os_sources.json). |
| `minkowski-werke-ii` | Medium | Hermann Minkowski, collected works II | Review-ready | Check whether the selected-paper assembly represents the intended volume, then recover source/package closure. Start at the [additional-author map](cluster-map.md). |
| `klein-collected` | Medium | Felix Klein, collected works | Intake-ready | Turn the observed collected-works source intake into an exact volume/work register before transcription. See the [source-intake note](../manifests/source-intake/20260623_math_annalen_90_96_and_os_sources.json). |
| `hurwitz-works` | Medium | Adolf Hurwitz, mathematical works | Intake-ready | Bind the observed source material to an exact work register and select a bounded first paper. See the [source-intake note](../manifests/source-intake/20260623_math_annalen_90_96_and_os_sources.json). |
| `riemann-selected-repair` | Medium | Bernhard Riemann, selected papers | Repair-ready | Repair the selected-papers TeX ending, recover the missing source witnesses, and prove which exact reader it builds. Start at the [Riemann map](riemann-map.md). |
| `steinitz-1906-euler` | Medium | Ernst Steinitz, 1906 Euler-polyhedron note | Review-ready | Compare the [three readers](../editions/steinitz/08_1906_euler_polyeder/) with the print, pp. 86–88. |
| `steinitz-1908-analysis-situs` | Medium | Ernst Steinitz, 1908 *Beiträge zur Analysis Situs* | Review-ready | Compare the [three readers](../editions/steinitz/09_1908_analysis_situs/) with pp. 29–49, especially p. 40. |
| `steinitz-witness-recovery` | Medium | Ernst Steinitz, Eighteen papers and the German and English sources of the field theory | Review-ready | Compare the German draft of §§13–14 and 17–19 with the print, then locate the matching English text. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/steinitz/fields.zip). |
| `non-european-review` | Medium | Non-European mathematical texts | Review-ready | Check or assemble an existing direct/source-only language layer before starting any new translation. Start at the [exact map](non-european-map.md). |
| `ukrainian-modules` | Medium | Ukrainian applied mathematics modules | Continuation-ready | Select one exact tracked module and use only a module-local cursor proved by its own retained status; the umbrella map establishes no shared ESKF, micro-Lie, or Kalman cursor. |

### Existing work that must not be retranslated

These tracked editable layers do not yet have matching direct readers. Their
missing PDF is an assembly or checking gap, not evidence that the translation
does not exist.

| Board ID | Priority | Existing author/work layer | Exact start | Next result |
|---|---|---|---|---|
| `nine-chapters-arabic-assembly` | High | *Nine Chapters*, Arabic volumes 1–3 | [Arabic TeX](../sources/non-european/sources/translations/arabic/chinese/jiuzhang-suanshu-vols1-3_arabic.tex) | Do not assemble: these volumes translate a partly hallucinated draft. An Arabic translation should start from the received-text edition 45-01. |
| `sunzi-arabic-assembly` | High | *Sunzi Suanjing*, Arabic | [Arabic TeX](../sources/non-european/sources/translations/arabic/chinese/sunzi-suanjing_arabic.tex) | Check and assemble the existing source-facing layer. |
| `liye-fenlei-english-v1-3` | High | Li Ye / Gu Yingxiang, *Fenlei Shishu*, English volumes 1–3 | [English-bilingual TeX](../sources/non-european/sources/translations/english_bilingual/chinese/li-ye-ceyuan-haijing-fenlei-shishu-vols1-3_bilingual.tex) | Assemble volumes 1–3, then declare any continuation from volume 4. |
| `liye-english-v10-12` | High | Li Ye, *Ceyuan Haijing*, independent English volumes 10–12 | [Independent-English TeX](../sources/non-european/sources/translations/english_bilingual/chinese/li-ye-ceyuan-haijing-vols10-12_english.tex) | Do not assemble: volumes 9–12 of the draft are mostly summaries. The received-text edition 45-02 has the complete English translation. |
| `qin-modern-zh-f2-4` | High | Qin Jiushao, *Shuxue Jiuzhang*, modern-Chinese fascicles 2–4 | [fascicle 2](../sources/non-european/sources/translations/classical_modern_chinese/chinese/qin-jiushao-shuxue-jiuzhang-fascicle2_classical-modern_bilingual.tex), [3](../sources/non-european/sources/translations/classical_modern_chinese/chinese/qin-jiushao-shuxue-jiuzhang-fascicle3_classical-modern_bilingual.tex), and [4](../sources/non-european/sources/translations/classical_modern_chinese/chinese/qin-jiushao-shuxue-jiuzhang-fascicle4_classical-modern_bilingual.tex) | Do not restore: the draft is a paraphrase with invented details. A modern-Chinese rendering should start from the received-text edition 45-03. |
| `ibn-al-qifti-english-assembly` | Medium | Ibn al-Qifti, *Tarikh al-Hukama*, English | [English-bilingual TeX](../sources/non-european/sources/translations/english_bilingual/references/ibn-al-qifti-tarikh-al-hukama_bilingual.tex) | Assemble and check it against the mapped reference selection. |
| `al-battani-collation` | High | al-Battani, *Opus Astronomicum* and related tables | [Exact current surface](non-european-map.md#al-battani-current-github-surface) | Continue the named Arabic-description, table-cell, region, and chronology collation residuals. |

### Current readers needing source or provenance closure

| Board ID | Priority | Author/work | Current GitHub surface | Bounded start |
|---|---|---|---|---|
| `landau-elementary-review` | Medium | Edmund Landau, *Elementary Number Theory* | [243-page English body](<../reader-pdfs/author-cluster/02 Reader PDF - Landau - Elementary Number Theory.pdf>) | Recover title/translator/publisher and exact source closure without recreating the reader. |
| `hensel-zahlentheorie-review` | Medium | Kurt Hensel, *Zahlentheorie* | [251-page German reader](<../reader-pdfs/author-cluster/04 Reader PDF - Hensel - Zahlentheorie.pdf>) | Recover exact source/editable closure and compare one bounded range. |
| `hausdorff-set-theory-review` | Medium | Felix Hausdorff, *Set Theory* | [413-page English edition](<../reader-pdfs/author-cluster/06 Reader PDF - Hausdorff - Set Theory.pdf>) | Recover the source/translation closure while keeping it distinct from the German composite. |
| `bianchi-vol1-a2` | Medium | Luigi Bianchi, Lezioni di geometria differenziale, Volume I | Review-ready | Compare Volume I in Italian, English and Chinese with the print, beginning with notation and index entries. [Edition](https://github.com/KokunoYumeto/bianchi-lezioni). |
| `frobenius-ra05-audit` | Medium | Ferdinand Georg Frobenius, RA05 baseline | [Exact work-queue description](work-queue.md#highest-value-typesetting-and-source-check-work) | Declare one work/range and perform a targeted source/formula/table/notation comparison. |

## Future / Source Discovery First

| Board ID | Priority | Author/work | Why it is not yet adoption-ready | First useful result |
|---|---|---|---|---|
| `galois-oeuvres` | Medium | Evariste Galois, Œuvres (1897) and the separate manuscript edition | Source-discovery-first | Establish the relation between the two portrait images on PDF pages 19 and 21. Treat Tannery’s 1908 volume separately. [Edition](https://github.com/KokunoYumeto/evariste-galois-fr). |
| `steiner-werke` | Medium | Jakob Steiner, *Gesammelte Werke* | Volume-source intake exists without a promoted transcription or translation. | Bind Volume I/II witnesses and select one bounded paper or range. |
| `takagi-source-intake` | Medium | Teiji Takagi, Journal of the College of Science volumes 19, 41, and 44 | A source-hunt ledger exists, but current routes are low-resolution aids or explicitly provisional. | Locate and bind exact BHL/Internet Archive JP2 source identities before choosing a bounded work. |

Future rows are invitations to prepare evidence, not claims that the corpus is
absent everywhere or that production should begin from an arbitrary web PDF.
They are also deliberately unclaimed, but are not production-ready: their
first admissible handback is source discovery or intake evidence.

## Mirror Workflow

1. Open the row's coverage map and source/reader roots. Do not infer absence
   from an unchecked label or missing cumulative PDF.
2. Choose a bounded author/work/range/language scope and record its exact
   starting cursor, input paths, hashes, and source authority.
3. Open one [adoption issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=adopt.yml)
   with the Board ID, exactly one registered `Workflow token` allowed by that
   row, and, if applicable, a mirror repository URL. This declares
   overlap; it does not reserve the work exclusively.
4. Preserve the source and predecessor generation. Add a new generation rather
   than overwriting contradictory or superseded evidence.
5. Produce a readable target plus editable source and a short manifest of
   paths, bytes, hashes, scope, status, and continuation cursor.
6. Run the checks appropriate to the claim: compile, source comparison,
   formula/diagram/table/reference checks, language review, and bounded visual
   inspection. Record failures and reversals as well as passes.
7. Compare with an independent mirror when one exists. Return exact corrections
   and reusable workflow findings; do not reduce disagreement to a winner label.
8. Submit a focused pull request or
   [handback issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=handback.yml)
   with the achieved scope, exact result/manifest identities, checks and
   failures, continuation cursor, and reusable workflow findings. The archive
   map and this board are updated only when the corresponding bytes or exact
   external identity are inspectable.

## Machine Interface

The stable interface is
[`manifests/adopt.json`](../manifests/adopt.json), governed by the formal
[`adopt.schema.json`](../manifests/adopt.schema.json) contract and bounded
[`adopt.check.json`](../manifests/adopt.check.json) validation result. Its
`items` array defines:

- `id`, `author`, `work`, `series`, and `corpus`;
- `lane_state`, `coverage_state`, `coverage_class`, `adoption_status`, `priority`, and `readiness`;
- `owner`, `owner_scope`, and `languages`;
- `archive_path`, `related_paths`, and `source_basis`;
- `next_cursor`, `prerequisites`, `workflow`, and `claim_url`;
- `updated` and `notes`.

The top-level `human_index` points to the exact human projection of
author, work, series, language, corpus, lane, priority, readiness, controlled
coverage class, detailed coverage state, next cursor, ownership, allowed
workflow tokens, and Board ID. The validator compares every projected
field and row order against `items`.
Like the workflow guide, it is presentation guidance rather than a fifth
machine-ingestion identity.

The top-level `stacks_reference_layer` makes the five-layer architecture part
of that same four-file machine contract. It records independent Commons
governance, the exact upstream reference pin, fixed layer order, overlay contents,
modified-edition notices, export targets, the bounded unverified predecessor
assertion, the no-motive-inference rule, and the Commons-only write boundary. It also binds
the zero-entry registry, strict unregistered-candidate schema/validator/regression,
validator-only executable preflight, and exact blocked result while keeping the separate composition executor unbound and every
composition/output/build count at zero.

The top-level `ownership_policy` makes `owner` machine-unambiguous. Current
work requires a named coordinator and maintained status. Ready and future rows
require a null owner, an `owner_scope` beginning with `unclaimed`, and the
lane-appropriate open or evidence-needed status. Null therefore never means
“unknown” in this contract. A claim remains nonexclusive and is recorded in
the separate `mirrors` array rather than replacing the board owner.
The same policy records the exact ready-state reason
`current_project_compute_not_allocated`, the future-state reason
`source_or_cursor_evidence_not_yet_bound`, and
`absence_inference_forbidden: true`.

The top-level `mirrors` array records declared parallel work without forcing a
single exclusive owner. Each mirror row has `id`, `item_id`, `owner`, `scope`,
`url`, `status`, and `updated`. An empty array means no inspectable mirror has
yet been integrated into the board; it does not mean no one is working
elsewhere.

The top-level `claim_interface` and `handback_interface` bind the two GitHub
forms for the mirror lifecycle. Claims declare overlap, a starting generation,
and exactly one registered workflow. Existing Board IDs accept only a token in
that row's `workflow` array; a valid `new:<short-id>` proposal still must choose
a registered token. A returned handback must give an exact result URI plus an
immutable Git commit, Zenodo record, or SHA-256 identity; manifest rows as
`path | bytes | SHA-256`; actual check rows; and a `Next cursor:` or `Terminal:`
cursor. Paused handbacks use the exact paused sentinels plus a real check row
and `Next cursor:`. Withdrawn handbacks use the exact withdrawn sentinels and
`Terminal: withdrawn without result`. Reusable method findings may honestly be
`none`.
The Stacks row alone uses its dedicated intake form. Its intent selects one
exact compatible workflow, and each Commons overlay namespace plus its
ancestor/descendant chain permits one writer identity at a time. Parallel
claims remain welcome only in disjoint namespaces: neither equal nor
ancestor/descendant. Before a first overlay handback, replay `python scripts/stacks-preflight.py --root . --expect BLOCKED_EMPTY_OVERLAY_REGISTRY`;
its exit 0 confirms only the expected blocked
state. Then materialize the candidate package and run
`python scripts/check-stacks-entry.py --entry CANDIDATE.json --package MATERIALIZED_ROOT --schema manifests/stacks-entry.schema.json --pin manifests/stacks-pin.json --registry manifests/stacks-overlay.json`.
The current contract can validate but cannot register that candidate. A
separate review must verify its declared Git commit/tree and approve its
namespace before the registry changes; a separately identified composition
executor remains a later contract generation.
The form keeps source-only and independent-review routes honest with exact
intent-specific sentinels rather than fabricated candidate or composition
identities; the full field rules are in the [Stacks guide](stacks.md#first-implementation-cursor).

The top-level `claim_regression` and `continuous_validation` fields bind a
sparse [GitHub Actions gate](../.github/workflows/adopt.yml). On relevant pull
requests and `main` pushes it regenerates the board/schema/map check in a
temporary path, replays the exact local four-file consumer, proves that a
missing consumer-contract blob cannot trigger a lazy fetch, and separately
proves that the claim audit fails closed when either same-commit executable
blob is absent. It tests valid existing, proposed, and Stacks claims plus
invalid Board ID, missing, unknown, and row-incompatible workflow cases. The
gate also replays one valid and fifty-two invalid candidate-entry fixtures plus a
platform-conditional symlink rejection, without registering a fixture or
adding mathematical bytes. The
workflow uses SHA-pinned
actions, read-only repository permissions, a blobless sparse metadata
checkout, and no corpus builds. Referenced corpus paths are checked against
the sparse checkout's tracked-path index without materializing their blobs. CI does not
choose or approve a consumer snapshot: `main` remains a locator, and a human
must still approve one exact commit before ingestion.

The top-level `workflows` registry defines every token used by an item's
`workflow` array. Each definition has the exact ordered fields `id`, `purpose`,
`start_when`, `inputs`, `steps`, `evidence`, `stop_conditions`, and `handback`.
Validation rejects unknown row tokens, duplicate or unused definitions,
out-of-order definitions, empty protocol fields, issue-form option drift, and disagreement with the
[human workflow guide](adopt-flows.md). This turns a token into a mirrorable
protocol rather than an unexplained label.

Both lifecycle forms carry the `adoption` label, so the
[live adoption queue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues?q=is%3Aissue+label%3Aadoption)
can be queried without scraping titles. The exact four-label workflow
vocabulary and its six template bindings are tracked in
[`.github/labels.json`](../.github/labels.json). A tracked declaration is not
proof of live GitHub state; maintainers must apply changed labels and read them
back through the repository API.

The top-level `map_manifest` points to the authoritative 19-map custody
manifest, and `required_maps` repeats its exact ordered path set. Validation
fails unless every required map is represented by at least one item's
`archive_path` or `related_paths`. This keeps the operational board additive to,
and synchronized with, the archival catalog instead of letting it become a
second incomplete inventory.

The top-level `queue_sources` similarly binds `docs/known-gaps.md` and
`docs/work-queue.md`. `queue_snapshot` binds their exact paths, byte lengths,
and SHA-256 values; validation fails if either operational source advances
without a corresponding board review. These are synchronization evidence,
not extra machine-ingestion files. Binding the longer work queue does not
import its historical external-publication or excluded-lane instructions into
the board; only board rows define current GitHub adoption scope. The top-level
`snapshot_policy` defines the immutable
consumption boundary: a human-approved exact commit, four files fetched from
that same commit, declared byte/SHA-256 replay, empty validation errors, and
formal schema validation. Mixed revisions are forbidden.

Those four files remain the complete machine-ingestion contract: the board,
schema, validation result, and referenced map manifest. The workflow registry
is embedded in the board and governed by the schema and validation result.
This page and `docs/adopt-flows.md` are human guidance at the same approved
commit, not fifth or sixth machine-contract identities. Consumers may pin them
for presentation or review, but must not substitute either document for any of
the four contract files. The containing approved commit is always the immutable
snapshot identity. The validation report's `worktree_base_commit` only records
the validator's checkout base; `input_mode` and `worktree_dirty` state whether
its named input bytes came from a modified worktree. It is deliberately not an
`observed_commit` snapshot claim and must never override the containing commit.

The top-level `claim_execution` contract is separate from those four ingestion
files. A claim audit additionally materializes exactly two executable blobs—
`scripts/get-adopt.py` and `scripts/check-claims.py`—from that same human-approved
commit. The helper is executed from a private temporary path. Comparing the
local scripts with those blobs is drift detection, not a provenance trust root:
the checker itself is trusted only because a human independently approved its
exact commit identity. For no-network Git-object operation, the four ingestion
blobs and both executable blobs must already be materialized, with lazy fetching
disabled or network isolation enforced.

The top-level `consumer_helper` points to
[`scripts/get-adopt.py`](../scripts/get-adopt.py). Run the helper from the same
human-approved snapshot whose board is being considered. `consumer_modes`
declares two fail-closed transports: `raw_github` and
`local_git_object_database`. Both require the exact 40-hex commit twice, read
only the same four contract files at that commit, replay their declared
identities, validate the board with Draft 2020-12, and emit the original
validated board bytes to standard output. Neither resolves or accepts `main`
as input. Online use is:

```console
git switch --detach <COMMIT>
python scripts/get-adopt.py --commit <COMMIT> --approve <COMMIT> > board.json
```

An offline Commons adapter can point the same helper at a local checkout or
bare mirror whose object database already contains the approved commit:

```console
python scripts/get-adopt.py --commit <COMMIT> --approve <COMMIT> --git <LOCAL-REPOSITORY-ROOT> > board.json
```

Offline mode reads `commit:path` Git blobs directly. It ignores dirty or
untracked working-tree bytes and sets `GIT_NO_LAZY_FETCH=1` for every Git
subprocess. A partial/promisor repository with a missing contract blob therefore
fails closed instead of contacting its promisor remote; all four blobs must be
materialized locally. Pass the checkout or bare-repository root, not a linked
worktree's `.git` indirection file. The tracked
[`test-adopt-offline.py`](../scripts/test-adopt-offline.py) regression constructs
an unreachable promisor repository, proves the missing-blob case makes no remote
attempt, then proves the same repository passes after all four contract blobs
are materialized. The extra transport and its regression do not add a fifth
machine-contract identity.

The helper requires the Python `jsonschema` package. A nonzero exit means the
output must not be ingested.

The top-level `claim_auditor` points to
[`scripts/check-claims.py`](../scripts/check-claims.py). It first runs the same
exact-commit consumer, then reads only public `adoption`-labelled issues. It
checks that its local bytes and the consumer helper have not drifted from the
same approved commit, executes the privately materialized approved helper,
checks required form sections, whole-field exact or proposed Board IDs,
registered and row-compatible workflow tokens, exact checked traceability and
preservation statements, anchored handback-to-claim links, and handback state.
It allows declared parallel claims generally while enforcing one writer per
canonical Commons Stacks overlay namespace and every ancestor/descendant
namespace. Form titles, the `adoption` label, field labels, and checkbox text are
part of the exact auditor contract; suffixing a required statement does not
count as agreement, and duplicate YAML mapping keys fail closed before a form
can hide a conflicting title, label, field, or validation.
`claim_auditor_modes` declares the board transports (`raw_github` and
`local_git_object_database`) separately from the issue transports
(`public_github_api` and `json_fixture`). The report records the actual mode in
each dimension and rejects a mode the approved board does not declare.
Run it from the same approved checkout after independently approving the exact
commit; execution fails if either local script differs from that commit. This
self-comparison detects drift but cannot certify a modified checker that has
already been trusted. The raw `main` script is a locator, not an immutable
executable identity:

```console
python scripts/check-claims.py --commit <COMMIT> --approve <COMMIT> > claims.check.json
```

The auditor is read-only. `GITHUB_TOKEN` is optional and used only to raise the
public API rate limit; its value is never emitted. For a fully offline audit,
read the board from exact local Git objects and supply a GitHub-API-style issue
fixture:

```console
python scripts/check-claims.py --commit <COMMIT> --approve <COMMIT> --git <LOCAL-REPOSITORY-ROOT> --issues-file issues.json > claims.check.json
```

`--issues-file -` reads that fixture from standard input. `--git` alone still
uses the public issue API, while `--issues-file` alone still reads the board
through raw GitHub; both options are required for a no-network run. Local-Git
mode reads exact `commit:path` blobs and ignores dirty working-tree bytes. A
partial/promisor repository must already contain the four contract blobs and
both executable blobs; otherwise the audit fails closed with lazy fetching
disabled. A nonzero exit means the issue set must not be ingested as
synchronized board state.

Maintainers and independent auditors can replay the local board contract
without replacing the tracked validation file. `ValidationPath` remains the
canonical same-commit contract identity; `OutputPath` is only where this audit
run writes its report:

```powershell
./scripts/check-adopt.ps1 -OutputPath "$env:TEMP/adopt-check.json"
```

The temporary report must still return `status == "PASS"` and `errors == []`.
Changing `ValidationPath` changes the asserted contract and therefore fails
unless the board and snapshot policy declare that exact path.

Every human-facing work row starts with its exact `Board ID`. Validation fails
if a JSON item is missing from this page, appears more than once, or if the page
introduces an unknown ID. The issue template accepts that ID verbatim, so a
contributor never has to infer it from an author name or scrape the JSON.

The stable raw `main` endpoint is a discovery locator only. It is not an
immutable snapshot:

<https://raw.githubusercontent.com/KokunoYumeto/modern-latex-manuscripts/main/manifests/adopt.json>

Schema and current validation locators:

- <https://raw.githubusercontent.com/KokunoYumeto/modern-latex-manuscripts/main/manifests/adopt.schema.json>
- <https://raw.githubusercontent.com/KokunoYumeto/modern-latex-manuscripts/main/manifests/adopt.check.json>

Do not ingest directly from those three floating URLs. A safe consumer must:

1. Resolve `main` to one exact 40-character commit and require a human to
   approve that commit for ingestion.
2. Read `manifests/adopt.json`, `manifests/adopt.schema.json`,
   `manifests/adopt.check.json`, and the board's referenced `map_manifest` from
   that same exact commit, using either commit-pinned raw URLs or exact Git
   blobs from a local object database that already contains the commit.
3. Require validation `status == "PASS"`, `errors == []`, and
   `checks.map_manifest_member_replay == true`. Then replay the declared byte
   lengths and SHA-256 identities for the board, schema, and map manifest
   against the same-commit responses. The validation file itself is bound by
   the human-approved commit; higher-assurance map consumers can also replay
   every `files_exact` map identity from that commit.
4. Validate the board against the fetched schema before exposing any row.
5. Reject mixed-revision inputs even when every individual URL returns 200 or
   one floating validation file says `PASS`.

`adopt.check.json.status == "PASS"` alone is never sufficient authorization
for automated ingestion. The commit is the snapshot boundary; `main` merely
helps a person discover a candidate commit.

Consumers should treat `lane_state` as the top-level partition and use
`priority` only within a partition. Preserve unknown fields, accept additional
enum values, key rows by `id`, and never reinterpret the board as the archive
inventory. Follow `archive_path` for the authoritative coverage claim. A mirror
can ingest the raw JSON, validate it against the stable schema, reject a feed
whose `adopt.check.json` status is not `PASS`, and materialize views by
`lane_state`, `priority`, `readiness`, `owner`, `author`, `work`, `series`,
`language`, or `corpus` without scraping this Markdown page.
