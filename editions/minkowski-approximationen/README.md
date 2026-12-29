# Hermann Minkowski, *Diophantische Approximationen* (1907), in German and English

Hermann Minkowski (1864–1909) wanted to win people over to number theory, and he does it here with pictures. The book grew out of a short lecture course that he gave in Göttingen in the winter of 1903/04. Chapter One starts from the principle that of n+1 things in n compartments two must lie together, and goes as far as a theorem on three linear forms. Chapters Two and Three treat lattices in the plane and in space, with the densest packing of circles, spheres and other bodies. Chapters Four and Five give the theory of algebraic numbers and of ideals, worked out for cubic fields. Chapter Six approximates complex quantities by numbers of the fields of the third and fourth roots of unity.

Alexander Axer, one of the listeners, wrote the lectures up and added the last chapter from notes in a manuscript of Minkowski’s. The edition contains the whole book with its 82 drawings, the dedication, the foreword and the corrections on the last page. We know of no earlier English translation of the book.

**Reader, 23 December 2026:** [PDF](reader/Minkowski_Diophantische_Approximationen_1907_German_English_Reader.pdf) (358 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Minkowski_Diophantine_Approximation_1907_original_and_English.epub) (EPUB, 2.1 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Minkowski_Diophantine_Approximation_1907_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The contents list every chapter and section in both languages.
- The letters at the top of a page lead to the same section in the other language. The numbers in the margin are the pages of the print; each leads to the same page in the other language. References to formulas, sections, numbered theorems and figures are links.
- The German keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 28 with the reading that is meant. The English has the corrected reading. The drawings are cut from the scan and cleaned of spots. For readers who cannot see them, the source and the PDF hold a description of each drawing in both languages.
- The appendix gives a German–English glossary with the works the English terms are taken from, and a guide to Minkowski’s notation. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note.

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

The German text was transcribed from [the copy of the University of Toronto](https://archive.org/details/diophantischeapp00minkuoft); doubtful places were also looked at in [the copy of the University of Illinois](https://archive.org/details/diophantischeapp00mink). Claude Opus 5.6 (Anthropic) at effort low read every page, and Claude Haiku 5.5 at effort high read every page again, without seeing the first reading. A program compared the two, and the kinds of difference were looked at again on enlarged pictures of the print. A mistake that both made in the same way is not found by this.

OpenAI GPT-6.2 Sol at reasoning effort max translated the book. A program had taken the displayed formulas out and put them back afterwards; the model returned only the words. It had a description of how Minkowski writes, made from the German alone, so that the English keeps the author’s voice. Claude Opus 5.6 at effort high read all of the English beside the German. The transcription cost about 3.6 cents a page, the translation $1.80 for the whole book. The method is described in [METHOD.md](../METHOD.md).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Rights

Minkowski died in 1909 and Alexander Axer in 1948. The book appeared in 1907. It is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
