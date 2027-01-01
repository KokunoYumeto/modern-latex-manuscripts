# James Joseph Sylvester, *Collected Mathematical Papers*, Volumes I to IV (1837–1897)

Sylvester's collected papers (Cambridge University Press, 1904 to 1912, edited by H. F. Baker), set anew in LaTeX: all four volumes, 342 papers. He published 105 of them in French. These stand in English at their place, and the French originals follow after the last paper of each volume.

**For the phone:** [*Collected Mathematical Papers, Volume I*](https://kokunoyumeto.github.io/mathematical-classics-epub/#sylvester-1) · [*Collected Mathematical Papers, Volume II*](https://kokunoyumeto.github.io/mathematical-classics-epub/#sylvester-2) · [*Collected Mathematical Papers, Volume III*](https://kokunoyumeto.github.io/mathematical-classics-epub/#sylvester-3) · [*Collected Mathematical Papers, Volume IV*](https://kokunoyumeto.github.io/mathematical-classics-epub/#sylvester-4) (each to read, and to be read aloud) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

| Volume | Papers | Reader, 28 December 2026 | Source |
| --- | --- | --- | --- |
| I, 1837–1853 | 68, three of them in French | [PDF](reader/Sylvester_Collected_Mathematical_Papers_I_Reader.pdf) (484 pages) | [LaTeX](reader/source/) |
| II, 1854–1873 | 110, thirty-one of them in French | [PDF](reader/Sylvester_Collected_Mathematical_Papers_II_Reader.pdf) (611 pages) | [LaTeX](reader/source-II/) |
| III, 1870–1883 | 89, thirty-one of them in French | [PDF](reader/Sylvester_Collected_Mathematical_Papers_III_Reader.pdf) (624 pages) | [LaTeX](reader/source-III/) |
| IV, 1882–1897 | 75, forty of them in French | [PDF](reader/Sylvester_Collected_Mathematical_Papers_IV_Reader.pdf) (714 pages) | [LaTeX](reader/source-IV/) |

[Contents of the four volumes](contents.md), with the page of each paper in the readers.

## What is in them

- **I.** Fresnel's theory of light in crystals; elimination and the dialytic method; combinatorial analysis; conics and surfaces of the second order, with the word *matrix* (1850); canonical forms and the calculus of forms, that is, the theory of invariants; the law of inertia of quadratic forms; Sturm's theorem and the long memoir of 1853 on syzygetic relations, which closes with Sylvester's own glossary of his words.
- **II.** The partition of numbers, with the outlines of the lectures of 1859; Newton's rule for the imaginary roots of an equation and its proof; the numbers of Bernoulli and Euler; six lines in involution; tactic; Poncelet's approximations; the motion of a free rigid body; matrices of plus and minus signs, now called Hadamard matrices (1867); the involutes of the circle; the address at Exeter (1869); an even number as a sum of two primes (1871).
- **III.** Linkages; the address on Commemoration Day at Johns Hopkins (1877); the fundamental theorem on invariants of binary forms and the tables of irreducible forms; chemistry and algebra, with the word *graph* (1878); ternary cubic equations and sums of two cubes; cyclotomic functions; compound determinants; Tchebycheff's limits for the prime numbers; subinvariants; nonions.
- **IV.** The constructive theory of partitions; matrices and quaternions, with the equation *px* = *xq*; the lecture at Oxford (1885) and the thirty-four lectures on reciprocants; Hamilton's numbers, with James Hammond; perfect numbers; Dirichlet's theorem for the differences 8 and 12; the reduction of a bilinear form by two orthogonal substitutions, now the singular value decomposition; Buffon's needle; arithmetical series and the prime numbers (1892); Goldbach's theorem (1896).

**The words, side by side.** The glossary of this book is not a list for it alone: [the French words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/french.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note.

## Using the readers

- The numbers in the margin are the pages of the *Collected Mathematical Papers*. In the French papers they lead to the same page in the other language. Baker's references to other pages are links.
- The text keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to the list. In Volumes II to IV a raised S with a number marks a place where the mathematics itself is not right; the English of the French papers has the corrected readings.
- The drawings are redrawn in TikZ, eleven in Volume I and ninety-eight in the others.
- The appendix of each volume explains the notation. Volumes II to IV also have a glossary of the French words, made from Sylvester's own English, and notes on what became of some of his results and questions.

To set a reader, run pdfLaTeX on `main.tex` in its source folder until the references settle. The line `\EdMattertrue` (in `macros.tex` for Volume I, in `sylvester.tex` for the others) prints Baker's additions; with `\EdMatterfalse` they are left out.

## The lists as tables

| | Misprints of the print | Errors in the mathematics |
| --- | --- | --- |
| Volume I | [231](proofreading/misprints_of_the_print.tsv) | no list was made |
| Volume II | [628](proofreading/misprints_II.tsv) | [208](proofreading/errors_in_the_mathematics_II.tsv) |
| Volume III | [650](proofreading/misprints_III.tsv) | [203](proofreading/errors_in_the_mathematics_III.tsv) |
| Volume IV | [502](proofreading/misprints_IV.tsv) | [163](proofreading/errors_in_the_mathematics_IV.tsv) |

A hundred and two entries among the misprints of Volumes II to IV are marked as uncertain. The [glossary](glossary.tsv) has 68 entries, French and English.

## How it was made

**Volume I.** OpenAI GPT-5.6 Sol, working in Codex at reasoning effort ultra, transcribed the volume from a [scan of the Internet Archive](https://archive.org/details/collectedmathem01sylvrich) and translated the three French papers by August 2026. On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort extra high read the whole text against the scan, page by page, and compiled the list of misprints. Claude Opus 5.6 at effort max compared the three translations with the French, redrew the drawings, wrote the guide to the notation and made the reader. On 28 December 2026 the formulas were compared by program with a second machine reading of the scan; the program listed 5,477 differences, about 230 doubtful places were looked up, and no wrong formula was among them. In a last test two runs of Claude Opus 5.6 at effort high read sixteen pages, chosen at random, into which a program had put 32 errors. They found all of them, and apart from them only commas in formulas, which are corrected on these pages. Commas between the entries of determinants, which the print has, are still missing in many other places. The text was corrected in 2,853 places in all.

**Volumes II to IV** were transcribed, translated and edited by AI on 28 December 2026.

- **Text.** Claude Opus 5.6 at effort low read the pages from photographs, and Claude Sonnet 5.6 at effort low read them a second time without seeing the first text. The two readings differed at 1,165 places on 275 of the 2,218 pages. Claude Opus 5.6 at effort max went through all of these and decided the doubtful ones on the photographs. The words were then compared by program with the machine readings of the libraries.
- **Misprints and errors.** Claude Opus 5.6 at effort high went through every formula and calculated what seemed doubtful. A second, separate run checked 644 of these claims, with 33 false ones among them that had been made on purpose; it recognized all 33. The translator noted 349 places as wrong; 182 were not in the lists yet, and 127 of them turned out to be real. Two large tables of Volume IV were calculated number by number. No mathematician has checked the lists so far.
- **English.** OpenAI GPT-6.2 Sol at reasoning effort max (Batch API) translated the 102 French papers, and the letters and quotations in French inside the English ones. A program carried the formulas over from the original. Claude Opus 5.6 at effort medium, in eleven separate runs, read the whole translation paragraph by paragraph beside the original and found all of the 44 changes that had been made on purpose. The letters were read in the same way at effort max.
- **Drawings.** Claude Opus 5.6 at effort medium redrew them over the photographs; each was compared with the print.
- **Last test.** Four runs of Claude Opus 5.6 at effort high read 48 pages, chosen at random, into which a program had put 96 errors. They found all 96, and one sign that had really been read wrongly.

The scans of Volumes II to IV are also those of the Internet Archive: [II](https://archive.org/details/SylvesterCollected2) (for the second reading the [reprint of 1973](https://archive.org/details/collectedmathema0002sylv)), [III](https://archive.org/details/collectedmathema03sylv_0), [IV](https://archive.org/details/collectedmathem04sylvrich). The method is described in [METHOD.md](../METHOD.md).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other languages

Translations of Volume I into Simplified Chinese, Japanese and Korean are [working texts](../../working-texts/sylvester/). They were made before the corrections of the English and are being compared with it.

## Rights

Sylvester died in 1897; his papers are in the public domain. H. F. Baker died in 1956. His additions of 1904 to 1912 are in the public domain in the United States; in the European Union they are protected until the end of 2026. The project dedicates its rights in the AI-produced transcription, translation, corrections, drawings and typesetting to the public domain under CC0 1.0. The Hebrew letters in Volumes I and II come from the font Libertinus Serif; the file `hebrew.tex` in their source folders, which holds the outlines, stays under the SIL Open Font License, whose text stands at its top, and is not covered by CC0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
