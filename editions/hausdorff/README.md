# Felix Hausdorff, *Grundzüge der Mengenlehre* (1914)

Felix Hausdorff’s 1914 book in German and English, including the index. [Chlee’s English translation](https://www.scribd.com/document/962776950/Hausdorff) of the same book runs from the preface through the final note to Chapter X. Its title page is dated 25 September 2024.

**Reader, 29 December 2026:** [PDF](reader/Hausdorff_Grundzuege_der_Mengenlehre_1914_German_English_Reader.pdf) (667 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hausdorff_Set_Theory_1914_original_and_English.epub) (EPUB, 1.8 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Hausdorff_Set_Theory_1914_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- The book is a textbook for "anyone who has some power of abstract thought". It begins with sets, functions and cardinal numbers and goes through ordered sets and ordinal numbers. From Chapter VII on it is about space: the neighborhood axioms, connectedness, metric spaces, Jordan's theorem, continuous mappings, content, measure and the integral. In the appendix Hausdorff shows that half of a sphere and a third of it can be congruent.
- The German has the spelling, the punctuation and the notation of the print. The numbers in the margin are its page numbers. A small circle marks a misprint and leads to the list; a raised S with a number marks an error in the mathematics.
- The English is a new translation, made from this German text. Its title is *Principles of Set Theory*.
- The letters at the head of a page lead to the same section in the other language. The page numbers in the margin lead to the same page.
- All 53 figures are new drawings in TikZ. Wilhelm Blaschke, who drew most of those in the print, died only in 1962.
- The appendix has a glossary of 101 terms with works in English that use them, a guide to the notation, a list of 47 misprints, a table of 15 places where the mathematics itself is not right, and notes: where Hausdorff's quotations come from, and what became of the questions that he left open. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 2 words (Abschnitt: segment; Querschnitt: cross-cut).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

AI-transcribed and AI-translated on 23 December 2026. OpenAI GPT-6.3 Astra at reasoning effort max checked the coverage of the earlier English version and compared selected passages on 29 December 2026.

- **German.** Claude Opus 5.6 (Anthropic) at effort low read all 476 printed pages and the front matter from photographs of the original leaves. Claude Sonnet 5.6 at effort low read them a second time without seeing the first text. The two readings were identical on 413 of 483 pages. The 233 differences on the other pages were decided on enlarged photographs by Claude Opus 5.6 at effort max. The book has two families of signs that look alike in a narrow formula, round ones between sets and angular ones between numbers; they were also compared by shape, by program, with the same signs elsewhere in the print. The words were compared with the machine reading of the library.
- **Figures.** Claude Opus 5.6 at effort high drew them from the text and from descriptions of what each figure shows.
- **English.** OpenAI GPT-6.2 Sol at reasoning effort max (Batch API) translated the text. A program carried the formulas over from the German, so that they are the same in both languages. Five readers, Claude Opus 5.6 at effort high, then read the whole translation paragraph by paragraph beside the German and proposed 83 improvements, all of which were taken over. Claude Opus 5.6 at effort max made 52 changes more and read the preface, the openings of the chapters, the footnotes and the appendix for the voice.
- **Misprints.** Seven of the 47 were named by Henry Blumberg in his review of the book in 1920. Five are wrong years in Hausdorff's references; they were found by comparison with the records of the journals at Crossref.
- **Errors in the mathematics.** The translator and the second readers noted what seemed wrong to them, and Claude Opus 5.6 at effort max worked each place out again. Most are a condition that is missing or a step that is taken too quickly. No main result of the book is lost through them. One is a gap in the proof that the sphere can be decomposed as he says (page 470). Blumberg had noticed it in 1920 and called it easy to fill; the table fills it.

The page about Hausdorff's way of talking that the translator received is [here](../method/authors/hausdorff.md). The method is described in [METHOD.md](../METHOD.md).

Photographs: the copy of the University of Toronto in the [Internet Archive](https://archive.org/details/grundzgedermen00hausuoft).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## The other editions of the book

- [Chlee’s English translation](https://www.scribd.com/document/962776950/Hausdorff), *Fundamental of set theory*, is a translation of the 1914 book. In Chapter VII, § 7, Chlee uses *connection* for *Zusammenhang*. This edition uses *connectedness*. The much shorter book translated as Set Theory by John R. Aumann and others in 1957 follows the third edition of Mengenlehre (1935).
- The scholarly edition of the book of 1914, with a commentary in German, is volume II of Hausdorff's *Gesammelte Werke* (Berlin: Springer, 2002).
- Henry Blumberg put some passages of the book of 1914 into English in his [review](https://doi.org/10.1090/S0002-9904-1920-03378-1) (Bulletin of the American Mathematical Society 27, 1920, pages 116 to 129).

This edition was made without *Set Theory* and without the *Gesammelte Werke*.

## Rights

Hausdorff died on 26 January 1942. The book of 1914 is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, drawings, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
