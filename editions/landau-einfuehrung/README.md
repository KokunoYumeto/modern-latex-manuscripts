# Edmund Landau, *Einführung in die elementare und analytische Theorie der algebraischen Zahlen und der Ideale* (1918), in German and English

Edmund Landau (1877–1938) goes in 143 pages from the definition of a polynomial to the distribution of the prime ideals. Part One builds up the theory of ideals of an algebraic number field, its classes and its units. Part Two is the analytic theory: Hecke’s continuation of the Dedekind zeta function and its functional equation, a few months old when the foreword was written, the zeros in the critical strip, the prime ideal theorem, the formula for prime ideals that corresponds to the one of Riemann and von Mangoldt for primes, and the number of ideals whose norm does not exceed a bound. At the end Landau tells the history of the subject and names the source of each theorem, section by section.

The edition contains the whole book. Its fourteen figures are drawn again after the print. We know of no earlier English translation of the book.

**Reader, 23 December 2026:** [PDF](reader/Landau_Einfuehrung_Algebraische_Zahlen_und_Ideale_1918_German_English_Reader.pdf) (252 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Landau_Algebraic_Numbers_1918_original_and_English.epub) (EPUB, 0.7 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Landau_Algebraic_Numbers_1918_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The contents list every chapter and section in both languages.
- The letters at the top of a page lead to the same section in the other language. The numbers in the margin are the pages of the print; each leads to the same page in the other language. References to formulas, sections, definitions, theorems and figures are links.
- The German keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 5 with the reading that is meant. The English has the corrected reading. For readers who cannot see the figures, the source and the PDF hold a description of each of them in both languages.
- The appendix gives a German–English glossary with the works the English terms are taken from, and a guide to Landau’s notation. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 2 words (ganze rationale Function: polynomial; teilerfremd: coprime).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

The German text was transcribed from [a black-and-white scan made by Google](https://archive.org/details/einfhrungindiee00landgoog); doubtful places and the figures were looked at in [the copy of the TIB in Hannover](https://goobi.tib.eu/viewer/image/101268069X/1/), which is scanned in colour. Claude Opus 5.6 (Anthropic) at effort low read every page, and Claude Haiku 5.5 at effort high read every page again, without seeing the first reading. A program compared the two, and the kinds of difference were looked at again on enlarged pictures of the print. A mistake that both made in the same way is not found by this.

OpenAI GPT-6.2 Sol at reasoning effort max translated the book. A program had taken the displayed formulas out and put them back afterwards; the model returned only the words. It had a description of how Landau writes, made from the German alone, so that the English keeps the author’s voice. Claude Opus 5.6 at effort high read all of the English beside the German. The transcription cost about 3.6 cents a page, the translation $0.79 for the whole book. The method is described in [METHOD.md](../METHOD.md).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Rights

Landau died in 1938 and the book appeared in 1918. It is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
