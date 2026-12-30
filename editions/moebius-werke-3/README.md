# August Ferdinand Möbius, *Gesammelte Werke* III, The Textbook of Statics and Papers (1886), in German and English

The *Textbook of Statics* (1837) in its two parts, and six papers on statics. Möbius treats the equilibrium of forces in space as geometry: couples and moments, the stability of equilibrium, connected bodies and their infinitesimal mobility, chains and elastic strings. We found no English translation of this volume; the places searched are named at the end of the book, under “Earlier translations”. **All four volumes stand in one book: [*Gesammelte Werke* I to IV](../moebius-werke/).**

**Reader, 30 December 2026:** [PDF](reader/Moebius_Collected_Works_III_1886_Original_and_English.pdf) (717 pages) · [LaTeX source](reader/source/)

- **One rigid body.** Couples, moments, the null system, centers of forces, axes of equilibrium, stability, and the principles of virtual velocities and of least squares.
- **Connected bodies.** When figures of bars and joints can’t move, and when they can move by an infinitesimal amount.
- **Strings.** The catenary, the likeness between a string in equilibrium and the path of a point, and elastic strings that stretch, bend and twist.
- **Six papers (1829 to 1850)**, among them one on the equilibrium of figures that may change by similarity, affinity or collineation.
- The original text has the spelling, the punctuation and the notation of the print. The numbers in the margin are its page numbers. They lead to the same page in the other language, and the words at the head of a page lead to the same piece. Where Möbius refers to a formula or a section of the same piece, the reference is a link. A small circle marks a misprint and leads to the list; a raised S with a number marks a place where the mathematics is not right.
- The appendix has a glossary of 74 entries with works in English that use the terms, a guide to the notation, a list of 136 misprints and three uncertain places, a table of 13 errors and gaps in the mathematics, and notes on what became of the results.

The other volumes: [I, *The Barycentric Calculus and Papers on Geometry*](../moebius-werke-1/), [II, *Papers on Geometry and Topology*](../moebius-werke-2/), [IV, *Celestial Mechanics, Optics and Analysis*](../moebius-werke-4/).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

The lists are also here as tables: [glossary](glossary.tsv), [misprints](proofreading/misprints.tsv), [errors in the mathematics](proofreading/errors_in_the_mathematics.tsv).

**The words, side by side.** The glossaries of this series agree with each other: [the words of all our books side by side](../../glossaries/side-by-side/) show where a word occurs in several of them and what each has for it.

## The books and papers

The last two columns give the page of the reader.

| | Piece | First printed in | Original | English |
| --- | --- | --- | ---: | ---: |
|  | Title page, preface and contents (*Titelblatt, Vorwort und Inhalt*) | Gesammelte Werke III (1886), pp. V–IX | 3 | 365 |
| 1.1 | Textbook of Statics. Part One (*Lehrbuch der Statik. Erster Theil*) | Leipzig: Göschen, 1837. Gesammelte Werke III (1886), pp. 1–270 | 5 | 367 |
| 1.2 | Textbook of Statics. Part Two (*Lehrbuch der Statik. Zweiter Theil*) | Leipzig: Göschen, 1837. Gesammelte Werke III (1886), pp. 271–497 | 178 | 526 |
| 2 | Proof of a New Theorem in Statics Discovered by Mr. Chasles, with Some Additions (*Beweis eines neuen, von Herrn Chasles in der Statik entdeckten Satzes, nebst einigen Zusätzen*) | Crelle’s Journal 4 (1829). Gesammelte Werke III (1886), pp. 499–506 | 323 | 656 |
| 3 | Derivation of the Conditions of Equilibrium among Forces Acting on a Free Rigid Body (*Entwickelung der Bedingungen des Gleichgewichtes zwischen Kräften, die auf einen freien, festen Körper wirken*) | Crelle’s Journal 7 (1831). Gesammelte Werke III (1886), pp. 507–522 | 327 | 660 |
| 4 | On the Center of Nonparallel Forces (*Ueber den Mittelpunct nicht paralleler Kräfte*) | Crelle’s Journal 16 (1837). Gesammelte Werke III (1886), pp. 523–534 | 336 | 668 |
| 5 | Applications of Statics to the Theory of Geometrical Relationships (*Anwendungen der Statik auf die Lehre von den geometrischen Verwandtschaften*) | Crelle’s Journal 21 (1840). Gesammelte Werke III (1886), pp. 535–566 | 341 | 672 |
| 6 | Simple Proof of the Theorem in Statics Communicated by Mr. Schweins, Privy Court Councilor, in Vol. 32, No. 25 of This Journal (*Einfacher Beweis des vom Herrn Geh. Hofrath Schweins im 32. Bande dieses Journals Nr. 25 mitgetheilten statischen Satzes*) | Crelle’s Journal 36 (1848). Gesammelte Werke III (1886), pp. 567–570 | 359 | 689 |
| 7 | On a Proof of the Theorem of the Parallelogram of Forces (*Ueber einen Beweis des Satzes vom Parallelogramme der Kräfte*) | Leipziger Sitzungsberichte math.-phys. Classe 2 (1850). Gesammelte Werke III (1886), pp. 571–580 | 360 | 690 |

## How it was made

AI-transcribed, AI-translated and AI-edited on 29 and 30 December 2026.

- **Original text.** Claude Opus 5.6 (Anthropic) at effort low read the 573 pages from photographs, and Claude Sonnet 5.6 at effort low read them a second time without seeing the first text. The two readings were the same on 516 pages, apart from different ways of writing the same print. The 129 differences on the other 57 were decided on the photographs by Claude Opus 5.6 at effort medium, in three runs.
- **Last test.** Five runs of Claude Opus 5.6 at effort high read 60 pages of this volume and of six others against the photographs (nine from this one). The pages were drawn at random, and a program had put 120 errors into them. All 120 were found, and no other wrong word or sign.
- **Misprints.** The two readers and the translator noted what looked wrong to them. Claude Opus 5.6 at effort high worked out every note at the page and in the calculation, in seven runs. Among the notes stood 21 that a program had invented; it rejected all of them.
- **Errors in the mathematics.** Each place in the table was worked out twice, by two runs of Claude Opus 5.6 at effort high. Whether others had seen a mistake before was not searched for each place, and nobody went through all proofs. No mathematician has checked the table so far.
- **Figures.** OpenAI GPT-6.3 Astra in Codex at reasoning efforts ultra and max drew the 106 figures in TikZ, in black for the original and in color for the English part. A program laid each drawing over its page and compared the lines; the few that it could not fit were compared by eye. Claude Opus 5.6 at effort low compared every letter with the print.
- **English.** OpenAI GPT-6.2 Sol at reasoning effort max in Codex translated the volume in 23 parts. A program carried the formulas over from the original, so that they are the same in both languages except where a misprint is corrected. Claude Opus 5.6 at effort medium, in eleven runs, then read the whole translation paragraph by paragraph beside the original. It found all of the 92 words that had been changed on purpose, and 85 of its 93 other suggestions were taken in.

OpenAI GPT-6.3 Astra in Codex at reasoning effort max assembled and checked the English, and it searched for earlier translations. Claude Opus 5.6 at effort high looked up the sources for the notes and drafted the notes and the guide to the notation. Another run of Claude Opus 5.6 at effort high compared every statement in the notes and the guide with the pages and with the sources they cite. Claude Opus 5.6 at effort max wrote the programs, compiled the glossary, edited the notes and set the reader. The method is described in [METHOD.md](../METHOD.md).

Photographs: the copy of the University of Toronto in the Internet Archive, [gesammeltewerkeh03mbuoft](https://archive.org/details/gesammeltewerkeh03mbuoft). The text was newly transcribed and typeset from them and the figures were drawn anew; no photographs are reproduced.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other editions

- The text follows volume III of the *Gesammelte Werke* (Leipzig: Hirzel, 1886), edited by Felix Klein. The *Lehrbuch der Statik* first appeared in 1837 (Leipzig: Göschen).
- Works that build on the *Statics* have been translated by D. H. Delphenich, among them Luigi Cremona’s [*Reciprocal Figures in Graphical Statics*](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/cremona_-_reciprocal_figures.pdf) and Felix Klein [on line geometry and the mechanics of rigid bodies](https://www.neo-classical-physics.info/uploads/3/0/6/5/3065888/klein_-_line_geom_rigid_bodies.pdf).

## Rights

August Ferdinand Möbius died on 26 September 1868, Felix Klein on 22 June 1925. The writings are in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
