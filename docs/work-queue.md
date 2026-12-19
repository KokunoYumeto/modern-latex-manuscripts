# Work Queue

The [working texts](../working-texts/) give the extent of the surviving sources, including the German and English Dedekind items, Korean Sylvester through Paper 41, the Japanese alternative for that paper, German Lie–Engel drafts, Eisenstein’s articles and the [Noether translations](../working-texts/noether/). For a continuation, compare the last printed passage with these texts first. Coverage in the older descriptions below refers to the linked folders.

The [adoption board](adopt.md) is the current operational queue. Its
[complete index](adopt-index.md) lists every Board ID, author, work, language,
coverage class, readiness state, owner, allowed workflow, and continuation
cursor. This page is a short human entry point, not a second source of truth.

At the current board generation there are 67 bounded rows: 6 current, 58 ready
for adoption, and 3 future/source-discovery scopes. An unclaimed row is open for
independent adoption. A current row may still welcome declared parallel review.
Neither state implies scholarly certification.

Before beginning work:

1. Open the row's coverage map and inspect the represented bytes.
2. Use the exact Board ID in an [adoption issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=adopt.yml).
3. Preserve the supplied source identities and declare any overlap.
4. Return an inspectable result with exact files, checks, failures, reversals,
   and a continuation cursor through the
   [handback form](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=handback.yml).

## Current Work

| Board ID | Author / work | Current public starting point | Useful parallel contribution |
|---|---|---|---|
| `noether-de-auth` | Emmy Noether — canonical German authority | [Noether map](noether-map.md) | Compare a reading with the original print and distinguish the base text from the emended text. [Edition](https://github.com/KokunoYumeto/emmy-noether#german-source-text). |
| `fga-foundements` | Grothendieck and collaborators — FGA | [FGA map](fga-map.md) | Review one Exposé, *Commentaires* range, erratum, or graph residual. |
| `verdier-thesis` | Jean-Louis Verdier — thesis | [Verdier map](verdier-map.md) | Compare the 1996 volume with the four readers. Preserve the author’s unfinished ending. [Edition](https://github.com/KokunoYumeto/verdier-categories-derivees). |
| `tohoku-paper` | Alexander Grothendieck — Tôhoku paper | [Tôhoku map](tohoku-map.md) | Review the two French texts and English translation on printed pp. 119–221. [Edition](https://github.com/KokunoYumeto/grothendieck-tohoku). |
| `weber-algebra` | Heinrich Weber — *Lehrbuch der Algebra* | [Weber map](weber-map.md) | Review the published German and English readers against the print, specifying volume and page. For the archived extracts, choose the volume and language explicitly. The German Volume I review reaches printed p.125. Compare the English Volume I files separately. The Volume II records refer to Section 143 and Section 176, and to source p.643. [Edition](https://github.com/KokunoYumeto/weber-lehrbuch-der-algebra). |
| `stacks-commons-layer` | Stacks Project / Mathematics Commons overlay | [Stacks architecture](stacks.md) | Propose the first provenance-complete Commons overlay entry in a declared namespace. |

## High-Value Ready Work

The complete list is in the [adoption index](adopt-index.md). Especially useful
bounded starts include:

- Review the [Noether collections](noether-map.md), including the two 436-page Vietnamese readers. Check Korean Paper 9 in the collection.
- Arabic and Persian each cover Works 1–8 and 50 of 197 segments of Work 9. Use the individual text in each language to locate the first untranslated segment.

- Review or repair exact Dedekind, Dirichlet, Riemann, Cayley, Hecke, Killing,
  Maxwell, Gibbs, Sylvester, Gordan, and non-European work rows from their
  linked maps.

## Highest-Value Typesetting And Source-Check Work

| Board ID | Work | Exact next step | Map |
|---|---|---|---|
| `maxwell-treatise-v1` | Maxwell, *A Treatise on Electricity and Magnetism*, Vol. I | Supply printed pp. 80–110 between the two existing portions, then continue at p. 268. [Edition](https://github.com/KokunoYumeto/maxwell-treatise-electricity-magnetism). | [Adoption index](adopt-index.md) |
| `gibbs-papers-v1-p3` | Gibbs, *Scientific Papers*, Vol. I, Paper 3 | Continue Paper III at printed p. 135. Check its overlap with p. 134. [Edition](https://github.com/KokunoYumeto/gibbs-scientific-papers). | [Adoption index](adopt-index.md) |
| `dedekind-gmw-i` | Dedekind, *Gesammelte mathematische Werke*, Band I | Check the end of item X at p. 100. Continue at p. 101 with the German and English texts. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/dedekind.zip). | [Dedekind map](dedekind-map.md) |
| `dedekind-stetigkeit` | Dedekind, *Stetigkeit und irrationale Zahlen* | Compare §§5–7 in the German and English texts through p. 334, especially the proper names. [Sources](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/working-texts/dedekind.zip). | [Dedekind map](dedekind-map.md) |
| `dirichlet-werke-ii-xxv` | Dirichlet, *Werke* II, item XXV | Repair printed pp. 263–301 at full formula and line level. | [Dirichlet map](dirichlet-map.md) |
| `dirichlet-werke-ii-xxvii` | Dirichlet, *Werke* II, item XXVII | Check Kummer’s German text and its English translation on pp. 309–344. | [Dirichlet map](dirichlet-map.md) |
| `riemann-werke-sync` | Riemann, broader *Werke* draft | Recover or produce an exact post-trim source/control package for the 511-page reader. | [Riemann map](riemann-map.md) |
| `cayley-repair` | Cayley, *Collected Mathematical Papers* | Declare and repair one bounded page range. | [Cayley map](cayley-map.md) |

## Source-Only And Assembly Work

Several tracked languages already have editable text without a matching direct
reader. These are assembly or review tasks, not new-translation invitations.
Examples include the Arabic layers for *Nine Chapters* and *Sunzi Suanjing*, Li
Ye English layers, and Qin Jiushao modern-Chinese layers. Use the
[non-European map](non-european-map.md) and the exact Board ID before assigning
work.

## Historical Notes

Earlier staging and package notes remain preserved in Git history and in their
linked manifests. They are provenance, not the current queue. Use the adoption
board and coverage maps for present work so obsolete filenames, upload plans,
or superseded branches do not trigger duplicate effort.
