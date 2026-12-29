# Richard Dedekind, *Stetigkeit und irrationale Zahlen* (1872) and *Was sind und was sollen die Zahlen?* (1888), with a lecture, posthumous pieces, letters and two papers on elliptic modular functions

The two works in which Dedekind founds arithmetic, whole, and what he said and wrote about them elsewhere, in German and in English.

**Reader, 23 December 2026:** [PDF](reader/Dedekind_Stetigkeit_1872_Zahlen_1888_German_English_Reader.pdf) (219 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Dedekind_Continuity_and_Numbers_original_and_English.epub) (EPUB, 0.4 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Dedekind_Continuity_and_Numbers_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

**On Hexagon:** [hexagon:2612.06352](https://hexagonmath.org/2612.06352), the two works of 1872 and 1888 alone, with glossary, notation and list of misprints (103 pages)

**The words, side by side.** The glossary of this book is not a list for it alone: [the German words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 6 words (Gefährte: companion; Grenzwerth: limit; Inbegriff: totality, and others).

The two works, after the first printings:

- *Stetigkeit und irrationale Zahlen* defines the real numbers by cuts in the system of the rational numbers.
- *Was sind und was sollen die Zahlen?* derives the natural numbers, complete induction, definition by induction and the number of the elements of a finite system from the concepts of system and mapping. All three prefaces (1888, 1893, 1911) are included.

From volume III of the *Gesammelte mathematische Werke* (1932):

- the habilitation lecture of 30 June 1854, on the extension of concepts such as product and power to new numbers (LX)
- a proof of the equivalence theorem for sets, dated 11 July 1887 (LXII)
- the second definition of the finite, of 9 March 1889, which does without the natural numbers (LXIII)
- letters to Rudolf Lipschitz, 1876, on the theory of ideals and on the question whether Euclid already had the real numbers (LXV)
- letters to Heinrich Weber, 1876 to 1888, on the teaching of arithmetic, on algebraic functions and on why a cardinal number is not a class (LXVI)
- Emmy Noether's notes on these pieces and on the second work

On the elliptic modular functions:

- the letter to Carl Wilhelm Borchardt (*Journal für die reine und angewandte Mathematik* 83, 1877), which builds the theory of these functions without the elliptic functions, with the first appearance of what is now called the Dedekind eta function. We know of no earlier English translation.
- the explanations of two fragments of Riemann (Riemann's *Werke*, second edition, 1892), with the sums now called Dedekind sums

How to use the reader:

- The numbers in the margin are the page numbers of the prints. They and the letters at the head of a page lead to the same place in the other language.
- In the second work and in the second definition of the finite the references to numbered articles are links.
- The appendix has a glossary of 110 terms with works in English that use them, a guide to the notation and a list of the misprints of the prints. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

New on 23 December 2026: the two papers on modular functions, and a new English version of everything else, made to sound like Dedekind in the English of today. The version of the day before stays in the history of this folder.

## What is left out

Two recollections of Felix Bernstein (pp. 449 and 481 of the *Werke*) are still protected in the European Union, since he died in 1956. A few lines of our own say what is in them. The unsigned note of the editors on the first work (p. 334) is left out too, and its content is given in the credits of the reader.

## How it was made

OpenAI GPT-5.5 Pro in ChatGPT, at reasoning effort ultra, transcribed the German text from the collected works in June 2026. In December 2026 OpenAI Codex with GPT-6.3 Astra at reasoning effort max corrected 17 formulas in the first work and the letters to Weber. Claude Opus 5.5 (Anthropic) at effort xhigh, over the Message Batches API, transcribed the explanations of the fragments of Riemann on 19 December 2026 for the [edition of Riemann's works](https://github.com/KokunoYumeto/riemann-collected-works).

On 22 and 23 December 2026 Claude Opus 5.6 (Anthropic) at effort max transcribed the letter to Borchardt from the first printing, read the whole German text page by page against the prints, corrected it and restored their spelling, punctuation and emphasis. It translated all of it into English and made the glossary, the guide to the notation, the list of misprints and the reader. Two second readers, Claude Opus 5.6 at effort high, compared the whole translation with the German, sentence by sentence. The [record of the proofreading](proofreading/) lists what was corrected.

Scans in the Internet Archive, from the Institute of Mathematics of the Polish Academy of Sciences in Warsaw ([RCIN](https://rcin.org.pl)): [1872](https://archive.org/details/rcin.org.pl.WA35_13029_4795_Stetigkeit_2281), [1888](https://archive.org/details/rcin.org.pl.WA35_13030_4797_Was-sind_5138), and the collected works for the [second work](https://archive.org/details/rcin.org.pl.WA35_176312_15883-3_Art6_142188), the [lecture](https://archive.org/details/rcin.org.pl.WA35_176321_15883-3_Art15_142310), the pieces of [1887](https://archive.org/details/rcin.org.pl.WA35_176323_15883-3_Art17_142326) and [1889](https://archive.org/details/rcin.org.pl.WA35_176324_15883-3_Art18_142327) and the letters to [Lipschitz](https://archive.org/details/rcin.org.pl.WA35_176327_15883-3_Art20_142332) and [Weber](https://archive.org/details/rcin.org.pl.WA35_176329_15883-3_Art21_142334). Also [1892](https://archive.org/details/stetigkeitundir00dedegoog) and [1893](https://archive.org/details/wassindundwasso00dedegoog), digitized by Google, and [1918](https://archive.org/details/WasSindUndWasSollenDieZahlen), from the University Library in Bonn, and [Riemann's works of 1892](https://archive.org/details/gesammeltemathem00riemuoft), from the University of Toronto. The scan of [Crelle's Journal](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0083) is that of the Göttingen State and University Library.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## More of Dedekind

His writings on algebraic numbers, algebraic functions, groups and lattices, with the forewords to Dirichlet's lectures and the memories of Gauss, are in a second volume, [*Ideals, Fields and Modules*](../dedekind-ideals/). His early papers, the paper on hydrodynamics and the reviews are in a third one, [*Papers and Reviews*](../dedekind-papers/). The [guide to Dedekind](../../docs/dedekind-map.md) lists everything that is here.

## Rights

The rights in the original works belong to their authors or the authors' representatives or heirs. Dedekind died in 1916, Lipschitz, whose letters he quotes, in 1903, and Noether in 1935, so their texts are in the public domain in the European Union. What Dedekind and Lipschitz wrote is in the public domain in the United States too: the pieces of 1932 had no renewal there, and their protection in Germany had ended before 1996. Noether's notes of 1932 are still protected in the United States.

Our transcription, translation, corrections and typesetting were produced by AI. Where any right of ours exists in them, it is dedicated to the public domain under CC0 1.0. That does not license the use of an original work that is still protected. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
