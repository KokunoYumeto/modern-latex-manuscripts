# Leopold Kronecker, *Outlines of an Arithmetical Theory of Algebraic Quantities* (1882) and *On Complex Units* (1845)

*Grundzüge einer arithmetischen Theorie der algebraischen Grössen*, the book that Kronecker wrote for the anniversary of his teacher Kummer, with his Latin dissertation *De unitatibus complexis*. Both works are whole, in the original languages and in English.

**Reader, 27 December 2026, improved on 29 December:** [PDF](reader/Kronecker_Grundzuege_De_unitatibus_complexis_1882_German_Latin_English_Reader.pdf) (227 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Kronecker_Arithmetic_Theory_of_Algebraic_Quantities_original_and_English.epub) (EPUB, 0.8 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Kronecker_Arithmetic_Theory_of_Algebraic_Quantities_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- **What the book is about.** Algebraic numbers and algebraic functions are treated together, as quantities that arise from a domain of given elements. The first part is about these domains of rationality, about genera and discriminants, elimination and Galois’s principle. The second finds a greatest common divisor for any integral algebraic quantities. Where Kummer has ideal numbers and Dedekind ideals, Kronecker takes forms with indeterminate coefficients.
- **The dissertation**, approved when Kronecker was twenty-one, studies the units among the numbers that are made from the periods of the roots of unity.
- **Where to begin.** With the [introduction and § 1](reader/Kronecker_Grundzuege_De_unitatibus_complexis_1882_German_Latin_English_Reader.pdf#page=115), where Kronecker says what a domain of rationality is and why he needs it.
- **The original text** has the spelling, the punctuation and the misprints of the print. A small circle marks a misprint and leads to a list with the right reading; the English has the right reading at once.
- **Finding your way.** The numbers in the margin are the page numbers of the print and lead to the same page in the other language. The words at the top of a page lead to the same section.
- **The appendix** has a glossary of 55 terms with works in English that use them, a guide to the notation, the list of 26 misprints, nine remarks, the sources and the credits.

**The words, side by side.** The glossary of this book is not a list for it alone: the German and Latin words of all our books side by side ([German](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/german.md) · [Latin](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/latin.md)) show where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 those tables are also the common lists from which our translations start: one English word for one meaning, and the authors' own words kept with a note. The two words in which this book had differed were changed on 29 December 2026: ganze Function: polynomial; ganze algebraische Zahl: algebraic integer.

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

Some of the lists are also here as tables: [glossary](glossary.tsv), [misprints](proofreading/misprints.tsv), [remarks](proofreading/remarks.tsv).

## Contents

| | | Page of the print |
|---|---|---|
| | **The Festschrift** | |
|  | The title pages |  |
|  | Dedication to Ernst Eduard Kummer |  |
|  | Table of contents |  |
|  | Introduction | 1 |
| | **Grundzüge, part one** | |
| § 1 | Domains of rationality | 3 |
| § 2 | Algebraic quantities; their classification into genera | 5 |
| § 3 | Natural domains of rationality and genus domains | 7 |
| § 4 | The decomposition of polynomials in variables into irreducible factors | 10 |
| § 5 | Integral algebraic quantities; their classification into species | 13 |
| § 6 | Linear representation of the quantities of the principal species by a finite number of elements | 16 |
| § 7 | Special cases in which the linear representation of the quantities of the species requires only as many elements as the order | 19 |
| § 8 | The discriminants of genera and species | 20 |
| § 9 | The relations between discriminants of different genera, one of which is contained in the other | 25 |
| § 10 | Systems of equations; their discriminants and their various resolvents | 27 |
| § 11 | The special systems of equations defining conjugate algebraic quantities. *Galois*’s algebraic principle | 32 |
| § 12 | The genera of rational functions of several indeterminate quantities | 34 |
| § 13 | Establishing the arithmetical existence of algebraic quantities | 42 |
| | **Grundzüge, part two** | |
| § 14 | The greatest common divisors of integral algebraic quantities | 45 |
| § 15 | The algebraic divisors | 48 |
| § 16 | The algebraic divisors formed from linear forms | 53 |
| § 17 | The general algebraic divisors; their equivalence to the special ones formed from linear forms | 55 |
| § 18 | The decomposition of the algebraic divisors into irreducible factors | 60 |
| § 19 | The algebraic integers and their divisors. *Kummer*’s principle of equivalence | 63 |
| § 20 | Introduction of divisor systems of different levels | 70 |
| § 21 | The properties of divisor systems | 77 |
| § 22 | The integral algebraic forms of the various levels; their absolute equivalence; their resolution into irreducible factors | 84 |
| § 23 | The relative equivalence of integral algebraic forms | 96 |
| § 24 | The fundamental forms, in particular the linear forms of the realm of algebraic numbers | 98 |
| § 25 | The fundamental equations; the discriminant forms and their divisors of the various levels | 108 |
| | **De unitatibus complexis** | |
|  | On complex units. Introduction | 123 |
| § 1 | First part | 124 |
| § 8 | Second part | 144 |

## How it was made

AI-transcribed, AI-translated and AI-edited. Most of the work was done on 27 December 2026.

- **German and Latin text.** ChatGPT transcribed pages 1 to 29 in June 2026; the model was not recorded. OpenAI GPT-6.2 Sol at reasoning effort max transcribed pages 30 to 174 on 27 December 2026, in ten parts. Claude Sonnet 5.6 at effort medium read every page beside the photograph, in nine separate runs, and once more after the corrections, in nine runs with better photographs. A program had put errors into the text that it read. The first reading found 166 of 174, the second 171 of 178. Claude Opus 5.5 at effort high decided doubtful places on enlarged photographs. A few errors may remain.
- **English.** GPT-6.2 Sol at reasoning effort max translated pages 30 to 174 in the same runs in which it transcribed them. The title pages, the contents and pages 1 to 29 it translated in whole paragraphs, through the Batch API: a program took out the displayed formulas and put them back afterwards. For the openings of Kronecker’s Grundzüge, Picard’s Traité d’analyse I and Poincaré’s Œuvres I together this cost $2.92. The cost of the other parts was not recorded.
- **The author’s voice.** The translator was told to imagine the author speaking today: the same person, with the same temper and pace, in an English that a reader takes in at the first reading. The author’s images stay, the English is as formal as the author meant to sound, and nothing is added. The instructions name what makes a translation dead, and they had a paragraph on how Kronecker speaks.
- **The check of the English.** Claude Opus 5.5 at effort medium, in three runs, read the English of pages 30 to 174 beside the original, paragraph by paragraph, and Claude Opus 5.6 at effort max that of the opening. Changes of meaning had been put in for this reading too. In the newer parts of this book and of three others 58 of 60 were found, in the opening all 18. Programs compared the formulas, the page marks and the notes of the two languages. On 29 December 2026 Claude Opus 5.6 at effort max read the earlier English of two passages, Fine’s article of 1892, Edwards’s lecture of 1992 and Penchèvre’s study of 2018 beside our text and changed about 240 places, nearly all of them for two words: polynomial and algebraic integer.
- **Misprints.** The original text keeps every reading of the print. The translator and the readers noted what seemed wrong in it. Claude Opus 5.5 at effort high looked these places up on the photographs, and other runs of Claude Opus 5.5 and 5.6 at effort high tried to refute each correction by calculation. In this book, Picard’s and Poincaré’s they tested 209 corrections, and 27 fell. Claude Opus 5.6 at effort max decided what remained and added misprints that it found itself. The list has not yet been reviewed in full by a human reader.
- **What we tried, and what changed.** The pages were read twice because the pictures of the first reading were too small; it would have been cheaper to fetch the best photographs first. The opening had an older English that was stiff. It was translated again, with instructions that put the author’s voice first. Asking a reader to refute a correction of the print is worth its cost: 27 of 209 fell.
- **Assembly.** OpenAI GPT-6.3 Astra at reasoning effort max (Codex) prepared the title page and put the parts together. Claude Opus 5.6 at effort max made the corrections, compiled the glossary and the guide to the notation, and set the reader. This was done on 27 December 2026.

The steps with models, settings and costs, and all instructions in full, are in [how_it_was_made.yaml](how_it_was_made.yaml). The method is described in [METHOD.md](../METHOD.md).

Photographs: the copies at the Internet Archive [scanned by Google](https://archive.org/details/grundzgeeinerar01krongoog) and of the [University of California](https://archive.org/details/grundarithmetisc00kronrich); title page of the [copy of the ETH Library in Zurich](https://doi.org/10.3931/e-rara-101354).

The review covers the wording, the formulas and the navigation. It does not certify every mathematical argument. Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other editions

- We found no complete English translation of either work. § 4, pp. 10–11, was translated by Mark van Atten and Göran Sundholm ([arXiv:1511.01113](https://arxiv.org/abs/1511.01113), notes 40 and 41), and three statements of § 22 in a shortened form by Yvon Gauthier ([doi:10.4467/20842589RM.13.002.1254](https://doi.org/10.4467/20842589RM.13.002.1254)).
- Henry B. Fine retold §§ 1–13 in English: [*Kronecker and his arithmetical theory of the algebraic equation*](https://doi.org/10.1090/S0002-9904-1892-00065-1) (1892).
- Studies: Harold M. Edwards, [*Kronecker’s Arithmetical Theory of Algebraic Quantities*](https://www.math.uni-bielefeld.de/JB_DMV/JB_DMV_094_3.pdf) (1992, pp. 130–139), and Erwan Penchèvre, [*La théorie arithmétique des grandeurs algébriques de Kronecker (1882)*](https://arxiv.org/abs/1801.04327) (2018).
- Our translation was made without these works. On 29 December 2026 they were read beside it. Since then *ganze Function* is *polynomial* here, as Edwards has it; the glossary gives Fine’s words; Penchèvre’s misprint on p. 33 is in the list; and seven remarks come from this reading.
- Not read yet: Jules Molk’s commentary in French ([Acta mathematica 6](https://doi.org/10.1007/BF02400412), 1885) and Edwards’s book *Divisor Theory* (Boston: Birkhäuser, 1990).

## Rights

Kronecker died on 29 December 1891. The dissertation appeared in 1845 and 1882, the treatise in 1882. Both are in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, editing and typesetting to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The works cited in the glossary and in the notes keep their own terms. The edition is published for educational, non-profit purposes. If you hold rights in a part of it and object to its publication here, please open an issue and we will take that part down.
