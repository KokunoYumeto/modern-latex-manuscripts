# Edmund Landau, *Handbuch der Lehre von der Verteilung der Primzahlen* (1909), in German and English

Edmund Landau (1877–1938) set out in these two volumes, with complete proofs, what was known in 1909 about the prime numbers and how they are distributed. The introduction tells the history of the subject from Euclid to its own day. The six books lead from elementary methods through the prime number theorem and the zeta function to the primes in an arithmetic progression, the function μ(n), and a theory of Dirichlet series. At the end Landau names the source of each theorem, section by section, and gives a bibliography of the literature on the primes. This folder has both volumes whole, in German and in an English translation made by AI. No earlier English translation was found (30 December 2026); T. H. Gronwall [described the book in English](https://doi.org/10.1090/s0002-9904-1914-02502-9) in 1914, and the German reprint of 1953 has an English appendix by Paul T. Bateman, which we have not seen.

**Reader, 23 December 2026:** [PDF](reader/Landau_Handbuch_Verteilung_der_Primzahlen_1909_German_English_Reader.pdf) (1,527 pages), corrected the same day and on 30 December · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Landau_Distribution_of_Primes_1909_original_and_English.epub) (EPUB, 2.1 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Landau_Distribution_of_Primes_1909_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The contents list every chapter and section in both languages.
- The letters at the top of a page lead to the same chapter in the other language. The numbers in the margin are the pages of the print; each leads to the same page in the other language. References to formulas, sections, numbered theorems and works in the bibliography are links. The word “Sources” beside the heading of a section leads to Landau’s note on where its theorems come from.
- The German keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 64 with the reading that is meant. The English has the corrected reading.
- An appendix gives a German–English glossary with the works the English terms are taken from, and a guide to Landau’s notation. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 4 words (Restsystem: system of residues; Schwankung: oscillation; Ufer (eines Schnittes): bank, and others).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

The German text was transcribed from scans in the Internet Archive ([volume I](https://archive.org/details/handbuchderlehre01landuoft), [volume II](https://archive.org/details/handbuchderlehre02landuoft), and for pp. 933–948 and 960 [another copy](https://archive.org/details/handbuchderlehre0000unse_c9t3); three signs of volume I come from [a second copy](https://archive.org/details/handbuchderlehre0000unse)). Claude Opus 5.6 (Anthropic) at effort low read every page, and Claude Haiku 5.5 at effort high read every page again, without seeing the first reading. A program compared the two. Each of the 1,225 places where they differ was decided on an enlarged picture of the print; at 1,094 of them the first reading was kept. Claude Opus 5.6 at effort high looked up the other 131, and every entry in the list of misprints, once more, in two copies of the print (pp. 933–948 in the one that has them). A mistake that both made in the same way is not found by this.

OpenAI GPT-6.2 Sol at reasoning effort max translated the book. A program had taken the displayed formulas out and put them back afterwards; the model returned only the words. It had a description of how Landau writes, made from the German alone, so that the English keeps his voice. The English of the preface and of the bibliography is by Claude Opus 5.6 at effort max. The same model at effort xhigh read the preface and the history beside the German, and at effort medium the chapters. The transcription cost about 3 cents a page, the translation about 0.6 cents. The method is described in [METHOD.md](../METHOD.md).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Rights

Landau died in 1938 and the book appeared in 1909. It is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
