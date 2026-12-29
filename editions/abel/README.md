# Niels Henrik Abel, *Œuvres complètes* (1881)

Both volumes of the edition of Ludwig Sylow and Sophus Lie, whole, in French and in English. We found no other complete English translation.

**Reader, 23 December 2026:** [PDF](reader/Abel_Oeuvres_completes_1881_French_English_Reader.pdf) (1,383 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Abel_Complete_Works_original_and_English.epub) (EPUB, 2.4 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Abel_Complete_Works_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- **Volume I** has the 29 papers that Abel published: among them the equation of the fifth degree (1824 and 1826), the binomial series (1826), the memoir for the Paris Academy (1826) with the theorem that bears his name, the *Recherches sur les fonctions elliptiques* (1827 and 1828) and the equations now called abelian (1829).
- **Volume II** has 19 papers that he left, his letters to Holmboe, Hansteen, Crelle and Legendre, a survey of his manuscripts, and the notes of the editors on both volumes.
- The French has the spelling, the punctuation and the notation of the print. The numbers in the margin are its page numbers. A small circle marks a misprint and leads to the list; a raised S with a number marks an error in the mathematics.
- The English is a new translation, made from this French text.
- The letters at the head of a page lead to the same paper in the other language. The page numbers in the margin lead to the same page.
- The appendix has a glossary of 55 terms with works in English that use them, a guide to the notation, a list of 330 misprints, a table of 54 places where the mathematics itself is wrong, and twelve places in the letters where Abel's own Norwegian says more than the French of 1881. The glossary is also here as a table: [glossary.tsv](glossary.tsv).

**The words, side by side.** The glossary of this book is not a list for it alone: [the French words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/french.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. Where this book has another English word for the same meaning, its next version takes the common one: 1 word (fonction entière: polynomial).

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

## How it was made

AI-transcribed, AI-translated and AI-edited on 22 and 23 December 2026.

- **French.** Claude Opus 5.6 (Anthropic) at effort low read all 959 printed pages from photographs of the original leaves. Claude Sonnet 5.6 at effort low read them a second time without seeing the first text. A program compared the two; they differed in 161 places, on 76 pages. These places, and nearly 500 more that a program or a reader had marked as doubtful, were decided on enlarged photographs by Claude Opus 5.6 at effort high. Letters that are easily confused in italic type (*a* and α, ω and ϖ) were also compared by shape with the same letters elsewhere in the print. Claude Opus 5.6 at effort max wrote the programs, assembled the text and checked it.
- **English.** OpenAI GPT-6.2 Sol at reasoning effort max (Batch API) translated the text. A program carried the formulas over from the French, so that they are the same in both languages. Nine readers, Claude Opus 5.6 at effort high, then read the whole translation paragraph by paragraph beside the French, and 113 of their corrections were made. Claude Opus 5.6 at effort max made some fifty more, among them those that follow from new misprints, and read the letters, the introductions, the preface and the notes for the voice.
- **Misprints.** Two helpers, Claude Opus 5.6 at effort medium, wrote the reasons; Claude Opus 5.6 at effort max read the whole list. The entries of the errata of 1881 are among the 330. One of them is itself mistaken: formula (166) on page 589 of volume I is right as printed.
- **Errors in the mathematics.** The translator and the second readers noted what seemed wrong to them. Each place was checked on the photograph, by a derivation and with numbers. Most are slips in a single line. The editors of 1881 explain eleven of them in their notes. One concerns a theorem: Theorem B in the letter to Crelle of October 1828 (volume II, page 270) says that an irreducible equation of prime degree can be solved by radicals if one root is a rational function of two others. The equation x⁷ − 7x + 3 = 0 shows that this is false. Its group has 168 elements.

The page about Abel's way of talking that the translator received, and the method, are described in [METHOD.md](../METHOD.md).

Photographs: the copy of the University of California, Berkeley, in the [Internet Archive](https://archive.org/details/117742591); for volume II, pages 335 to 341, which are missing there, the copy of the [National Library of Norway](https://urn.nb.no/URN:NBN:no-nb_digibok_2014092209006). Abel's letters in Norwegian: [memorial volume of 1902](https://archive.org/details/nielshenrikabelm00hols).

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Earlier translations into English

- D. E. Smith, *A Source Book in Mathematics* (1929): the pamphlet of 1824 on the equation of the fifth degree (W. H. Langdon), a part of the paper on the binomial series (Albert A. Bennett) and the problem of mechanics (J. D. Tamarkin).
- M. E. Barnes, *Studies on Elliptic Functions*, in *Convergence* (Mathematical Association of America, 2007): the first part of the *Recherches sur les fonctions elliptiques*.
- P. Horowitz, *Abel on Analysis* (Kendrick Press, 2007): papers on elliptic and abelian functions and on series, with letters.
- I. Podlubny, R. L. Magin and I. Trymorush, *Niels Henrik Abel and the birth of fractional calculus* (2017), [arXiv:1802.05441](https://arxiv.org/abs/1802.05441): the first part of the paper of 1823 on definite integrals and the problem of mechanics.
- J. Little, [*Memoir on a general property of a very extensive class of transcendental functions*](https://crossworks.holycross.edu/math_fac_scholarship/25) (College of the Holy Cross, 2025): the memoir for the Paris Academy, with a commentary.

This translation was made without them.

## Rights

Abel died in 1829, Sophus Lie in 1899 and Ludwig Sylow in 1918. The edition of 1881 is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
