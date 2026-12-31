# Henri Poincaré, *Papers on Fuchsian Functions, Uniformization and the Arithmetic of Curves*, with the last geometric theorem, 1887–1912, in French and English

Seven papers in which Henri Poincaré (1854–1912) opens a subject, thinking aloud. A search on 29 December 2026 found no complete English translation of them; the places searched are named at the end of the book, under “Earlier translations”. Andrew Graven and John Hubbard give [part of the opening paragraph of the last paper in English](https://arxiv.org/pdf/2111.08855#page=2) (p. 62, note 1). [Kiyotaka Tanikawa translated that paper into Japanese](http://th.nao.ac.jp/MEMBER/tanikawa/list01/list011.html).

**Reader, 29 December 2026:** [PDF](reader/Poincare_Papers_on_Fuchsian_Functions_and_the_Arithmetic_of_Curves_1887-1912_Original_and_English.pdf) (499 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Poincare_Seven_Papers_original_and_English.epub) (EPUB, 1.5 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Poincare_Seven_Papers_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- **Fuchsian functions and arithmetic (1887).** The first arithmetic groups that come from quadratic forms, and the reason why their functions satisfy algebraic equations like the modular equation.
- **The equation Δu = eᵘ (1898).** Its solution on a closed surface, and with it the uniformization of algebraic curves.
- **Rational points on curves (1901).** The secants and tangents of a cubic, the rank, and the question which values it can have.
- **Uniformization of analytic functions (1907).** Poincaré maps the simply connected domains he considers onto a disk or a punctured sphere, that is, the plane.
- **Functions of two variables (1907).** When can one surface of three dimensions in the space of two complex variables be mapped onto another?
- **Modular functions (1912).** The coefficients of the series that bear his name, with the sums now named after Kloosterman.
- **The last geometric theorem (1912).** An area-preserving twist of the annulus has two distinct fixed points. G. D. Birkhoff established one in [1913](https://doi.org/10.1090/S0002-9947-1913-1500933-9) and dealt with the possibility of a single point of index zero in [1925](https://doi.org/10.1007/BF02559515).
- The original text has the spelling, the punctuation and the notation of the print. The numbers in the margin are its page numbers. They lead to the same page in the other language, and the words at the head of a page lead to the same paper. Poincaré’s references to numbered formulas, sections and lemmas are links, also when he names them by “the preceding section”. Where more than one formula of a paper has the number, the place was decided by reading. References to pages, to conditions inside a paragraph, such as “1°”, and to other works have no link. A small circle marks a misprint and leads to the list; a raised S with a number marks a place where the mathematics is not right.
- The appendix has a glossary of 125 entries with works in English that use the terms, a guide to the notation, a list of 340 misprints and 13 uncertain places, a table of 106 errors and gaps in the mathematics, and notes on what became of the results.

Volume I of the *Œuvres*, with the papers on differential equations, stands [in this series too](https://github.com/KokunoYumeto/poincare-oeuvres-tome-1).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

The lists are also here as tables: [glossary](glossary.tsv), [misprints](proofreading/misprints.tsv), [errors in the mathematics](proofreading/errors_in_the_mathematics.tsv).

**The words, side by side.** The glossaries of this series agree with each other: [the words of all our books side by side](../../glossaries/side-by-side/) show where a word occurs in several of them and what each has for it.

## The papers

The last two columns give the page of the reader.

| | Paper | First printed in | Original | English |
| --- | --- | --- | ---: | ---: |
| 1 | Fuchsian Functions and Arithmetic (*Les fonctions fuchsiennes et l'Arithmétique*) | J. Math. Pures Appl. (4) 3 (1887), pp. 405–464 | 3 | 235 |
| 2 | Fuchsian Functions and the Equation $\Delta u=e^u$ (*Les fonctions fuchsiennes et l'équation $\Delta u=e^u$*) | J. Math. Pures Appl. (5) 4 (1898), pp. 137–230 | 34 | 266 |
| 3 | On the Arithmetic Properties of Algebraic Curves (*Sur les propriétés arithmétiques des courbes algébriques*) | J. Math. Pures Appl. (5) 7 (1901), pp. 161–233 | 89 | 319 |
| 4 | On the Uniformization of Analytic Functions (*Sur l'uniformisation des fonctions analytiques*) | Acta Math. 31 (1907), pp. 1–63 | 126 | 356 |
| 5 | Analytic Functions of Two Variables and Conformal Representation (*Les fonctions analytiques de deux variables et la représentation conforme*) | Rend. Circ. Mat. Palermo 23 (1907), pp. 185–220 | 166 | 394 |
| 6 | Modular Functions and Fuchsian Functions (*Fonctions modulaires et fonctions fuchsiennes*) | Ann. Fac. Sci. Toulouse (3) 3 (1911), pp. 125–149 | 194 | 422 |
| 7 | On a Theorem of Geometry (*Sur un théorème de Géométrie*) | Rend. Circ. Mat. Palermo 33 (1912), pp. 375–407 | 211 | 438 |

## How it was made

AI-transcribed, AI-translated and AI-edited on 29 and 31 December 2026.

- **Original text.** Claude Opus 5.6 (Anthropic) at effort low read the 391 pages from photographs, and Claude Sonnet 5.6 at effort low read them a second time without seeing the first text. The two readings were the same on 335 pages, apart from different ways of writing the same print. The 108 differences on the other 56 were decided on the photographs by Claude Opus 5.6 at effort medium, in four runs.
- **Last test.** Four runs of Claude Opus 5.6 at effort high read 48 pages of this volume and of five others against the photographs (13 from this one). The pages were drawn at random, and a program had put 96 errors into them. All 96 were found, and besides one difference from the print, in the spacing of a word. One of the four saw in a program, while working, that every page had two planted errors.
- **Misprints.** The two readers and the translator noted what looked wrong to them. Claude Opus 5.6 at effort high worked out every note at the page and in the calculation, in 15 runs. Among the notes stood 45 that a program had invented; it rejected all of them.
- **Errors in the mathematics.** Each place in the table was worked out twice, by two runs of Claude Opus 5.6 at effort high. Whether others had seen a mistake before was not searched for each place, and nobody went through all proofs. No mathematician has checked the table so far.
- **Figures.** Claude Sonnet 5.6 at effort medium drew the 24 figures of the last paper anew in TikZ. The first of them is wrong in the print; the table of errors says how. In the English part they stand in color; OpenAI GPT-6.3 Astra in Codex gave them their colors at reasoning effort ultra, and it corrected lines in 23 of the drawings.
- **English.** OpenAI GPT-6.2 Sol at reasoning effort max (Batch API) translated the text. A program carried the formulas over from the original, so that they are the same in both languages except where a misprint is corrected. Claude Opus 5.6 at effort medium, in eleven runs, then read the whole translation paragraph by paragraph beside the original. It found all of the 44 words that had been changed on purpose, and 34 of its 35 other suggestions were taken in.

The programs, the glossary, the notation and the notes are by Claude Opus 5.6 at effort max. The method is described in [METHOD.md](../METHOD.md).

Photographs: [Numdam](http://www.numdam.org), [Internet Archive](https://archive.org/) and [Bibliothèque nationale de France](https://gallica.bnf.fr). The text was newly transcribed and typeset from them and the figures were drawn anew; no photographs are reproduced.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other editions

- *Œuvres de Henri Poincaré*, eleven volumes (Paris: Gauthier-Villars, 1916–1956). The text of the last paper follows volume VI.
- John Stillwell’s [*Papers on Fuchsian Functions*](https://doi.org/10.1007/978-1-4612-5148-4) (Springer, 1985) includes earlier memoirs on Fuchsian groups, Fuchsian functions, Kleinian groups and the groups of linear equations.
- [Edward Kasner](https://archive.org/details/jstor-1988996) restated the local question of paper 5 in English (1915, pp. 334–335).
- The Russian *Izbrannye trudy* (Moscow, Nauka) lists paper 7 in II (1972), p. 775 (A. N. Bogolyubov), paper 3 in II, p. 901 (Yu. N. Sudarev), and paper 2 in III (1974), p. 235 (Yu. A. Danilov).
- The notes draw on N. E. Nörlund (*Œuvres* II), Georges Valiron (IV), Albert Châtelet, François Châtelet and André Néron (V).

## Rights

Henri Poincaré died on 17 July 1912. The writings are in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
