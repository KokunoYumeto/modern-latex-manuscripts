# Charles Hermite, *Sur quelques applications des fonctions elliptiques* (1885), in French and English

In this book Charles Hermite (1822–1901) solves Lamé’s differential equation for every value of its constant, with theta functions and exponentials. He applies the solutions to the rotation of a rigid body about a fixed point, to the equilibrium shape of an elastic rod and to the spherical pendulum. This folder has the whole book in French and in an English translation made by AI.

**Reader, 24 December 2026:** [PDF](reader/Hermite_Fonctions_elliptiques_1885_French_English_Reader.pdf) (223 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hermite_Applications_of_Elliptic_Functions_original_and_English.epub) (EPUB, 0.7 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hermite_Applications_of_Elliptic_Functions_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The contents list the 52 sections in both languages. The print gives them a number only; the descriptions in square brackets are ours.
- The letters at the top of a page lead to the same section in the other language. The numbers in the margin are the pages of the print; each leads to the same page in the other language.
- The French keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 150 with the reading that is meant. The English has the corrected reading.
- An appendix gives a French–English glossary with the works the English terms are taken from, and a guide to Hermite’s notation. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the French words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/french.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 2 words (affixe: affix; géomètre: mathematician).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

The French text goes back to the LaTeX transcription that K. F. Greiner, Joshua Hutchinson and the Online Distributed Proofreading Team made for [Project Gutenberg](https://www.gutenberg.org/ebooks/25227) in 2008, from page images of the Cornell University Library. For this edition the whole of it was compared with a [scan of the print](https://archive.org/details/surquelquesappl00hermgoog), page by page, and 44 errors were corrected.

OpenAI GPT-6.2 Sol at reasoning effort max translated the book in December 2026. On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort high compared the French with the print, page by page, judged the findings on the scan, recalculated the supposed misprints, and compared the English with the French, sentence by sentence. Claude Opus 5.6 at effort max looked at the doubtful places and corrected both texts. The printed glossary, the notation guide and the reader were made by Claude Opus 5.6 at effort high. On 23 December 2026 GPT-6.2 Sol translated the prose in which the author speaks anew (the opening, the history and the remarks between the calculations, 44 paragraphs), with a description of the author’s way of writing; Claude Opus 5.6 at effort xhigh read it beside the French. On 24 December 2026 it translated all other paragraphs anew too, 258 in number, with later instructions, and three readers, Claude Opus 5.6 at effort medium, read them beside the French. So every paragraph of the English is the second translation. The [record of the proofreading](proofreading/) has the tables.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Rights

Hermite died in 1901 and the book appeared in 1885. It is in the public domain in the European Union and in the United States, and so is the transcription of Project Gutenberg. The project dedicates its rights in the AI-produced translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
