# Kurt Hensel, *Zahlentheorie* (1913), in German and English

Kurt Hensel (1861–1941) introduced the p-adic numbers in 1897. His *Zahlentheorie* (Berlin and Leipzig, G. J. Göschen, 1913) builds the elementary theory of numbers on them: congruences, roots of unity, primitive roots, quadratic congruences, the law of quadratic reciprocity, and quadratic forms with Hilbert’s symbol, up to the genera of binary forms. This folder has the whole book in German and in an English translation made by AI.

**Reader, 24 December 2026:** [PDF](reader/Hensel_Zahlentheorie_1913_German_English_Reader.pdf) (439 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hensel_Number_Theory_1913_original_and_English.epub) (EPUB, 1.3 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hensel_Number_Theory_1913_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The letters at the top of a page lead to the same chapter in the other language. The numbers in the margin are the pages of the print; each leads to the same page in the other language.
- References to pages, the author’s table of contents and the index are links. The English index is arranged by the English words.
- The German keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 116 with the reading that is meant. The English has the corrected reading.
- An appendix gives a German–English glossary with the works the English terms are taken from, and a guide to Hensel’s notation. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 7 words (Differentialquotient: derivative; Indexsystem: system of indices; Nullteiler: zero divisor, and others).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

The German text goes back to the LaTeX transcription that Andrew D. Hwang, R. Stefan, Joshua Hutchinson and the Online Distributed Proofreading Team made for [Project Gutenberg](https://www.gutenberg.org/ebooks/38986) in 2012, from page images of the Cornell University Library. For this edition the whole of it was compared with a [scan of the print](https://archive.org/details/zahlentheorie00hens), page by page: 105 errors were corrected, and 41 changes that the volunteers had made on purpose and marked (multiplication dots, brackets, the form of some numbers and words) were taken back, because the German text follows the print.

OpenAI GPT-6.2 Sol at reasoning effort max translated the book in December 2026. On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort high compared the German with the print, page by page, and the English with the German, sentence by sentence. Claude Opus 5.6 at effort max judged the findings, corrected both texts, translated the index, compiled the glossary, the notation guide and the list of misprints, and set the reader. After that GPT-6.2 Sol translated the book a second time: on 23 December the prose in which the author speaks (the foreword, the openings of the chapters and the remarks between the proofs, 224 paragraphs), with a description of the author’s way of writing, and on 24 December all other paragraphs, 1,004 in number. Claude Opus 5.6 at effort xhigh and medium read all of it beside the German. On 24 December 18 errors had been put into the readers’ copies on purpose; they found all 18. The [record of the proofreading](proofreading/) has the tables.

The list of misprints says why the print is wrong at each place: a calculation, the sentence itself, or the same formula elsewhere in the book. To test the list, 12 invented entries were mixed with the 95 real ones that are more than slips of spelling, and all of them were given to a reader who had only the passages. The invented ones were all thrown out, and 93 of the others were confirmed. The other two, a matter of style and a missing pair of brackets, were taken out of the list.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

An [earlier AI text of the book](../../reader-pdfs/author-cluster/) stays in this repository. The reader above replaces it.

## Rights

Hensel died in 1941 and the book appeared in 1913. It is in the public domain in the European Union and in the United States, and so is the transcription of Project Gutenberg. The project dedicates its rights in the AI-produced translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
