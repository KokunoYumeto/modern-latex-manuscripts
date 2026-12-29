# Émile Picard, *Treatise on Analysis*, Volume I (1891)

*Traité d’analyse*, tome I: simple and multiple integrals, Laplace’s equation and its applications, expansions in series, geometric applications of infinitesimal calculus. The first edition, whole, in French and in English, with the 21 figures.

**An earlier translation.** Chlee translated this volume into English before us: *Treatise on Analysis, Vol I*, 28 August 2025, [on Scribd](https://www.scribd.com/document/962782804/Traite-Danalyse-Picard-2) (416 pages, the text of 1891 in English). We did not know of it when we made ours from the French. We then compared the two sentence by sentence and changed 53 places of ours; three slips of the print were found on the way, and the glossary gives Chlee’s word beside ours. What this edition has besides: the French text, linked page by page, a guide to the notation and a list of the misprints.

**Reader, 27 December 2026, corrected on 29 December:** [PDF](reader/Picard_Traite_d_analyse_I_1891_French_English_Reader.pdf) (578 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Picard_Treatise_on_Analysis_I_original_and_English.epub) (EPUB, 1.3 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Picard_Treatise_on_Analysis_I_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- **What the book is about.** The volume grew out of Picard’s lectures at the Paris Faculty of Sciences. It begins with the definite integral, goes on to curvilinear, surface and multiple integrals, and applies them to Laplace’s equation and the potential. Then come power series, trigonometric series and multiple series, and at the end a course on the geometry of curves and surfaces.
- **Where to begin.** The [introduction](reader/Picard_Traite_d_analyse_I_1891_French_English_Reader.pdf#page=288) says what Picard wants with the book. The text asks for nothing beyond the elements of differential calculus, and the third part can be read by itself.
- **The original text** has the spelling, the punctuation and the misprints of the print. A small circle marks a misprint and leads to a list with the right reading; the English has the right reading at once.
- **Finding your way.** The numbers in the margin are the page numbers of the print and lead to the same page in the other language. The words at the top of a page lead to the same section.
- **The appendix** has a glossary of 127 terms with works in English that use them, a guide to the notation, the list of 95 misprints, five remarks, the sources and the credits.

**The words, side by side.** The glossary of this book is not a list for it alone: [the French words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/french.md) shows where the same word occurs in several of our books, what each has for it, and why, where they differ. Since 29 December 2026 that table is also the common list from which our translations start: one English word for one meaning, and the authors' own words kept with a note. The three words in which this book had differed were changed on 29 December 2026: module (of a complex number): absolute value; premier membre: left-hand side; second membre: right-hand side.

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle.

Some of the lists are also here as tables: [glossary](glossary.tsv), [misprints](proofreading/misprints.tsv), [remarks](proofreading/remarks.tsv).

## Contents

| | | Page of the print |
|---|---|---|
| | **Front matter** | |
|  | Title pages |  |
|  | Introduction | v |
|  | Table of contents | vii |
| | **Part one. Single and multiple integrals** | |
| **I** | **Definite integrals** | 1 |
| I | Definition of the definite integral, its fundamental properties | 1 |
| II | A function whose derivative is a given function. Geometric applications | 7 |
| III | Integration by parts. Taylor’s formula. Change of variable | 13 |
| IV | Extension of the notion of the definite integral. Cases in which the function or the limits become infinite | 20 |
| V | Differentiation under the integral sign | 29 |
| VI | Integral of a complex function of a real variable | 35 |
| **II** | **Indefinite integrals** | 38 |
| I | Integrals of rational fractions | 38 |
| II | Hyperelliptic integrals | 42 |
| III | Integrals of algebraic differentials | 50 |
| IV | Integrals of rational functions of $\sin x$ and $\cos x$ | 65 |
| **III** | **Curvilinear integrals** | 70 |
| I | Definition of curvilinear integrals | 70 |
| II | Condition for the curvilinear integral $\int \mathrm{P}\,dx+\mathrm{Q}\,dy$ to depend only on its limits | 73 |
| III | The curvilinear integral as a function of its upper limit | 81 |
| IV | Examples of integrals taken along a closed contour. Common roots of two equations | 83 |
| **IV** | **Double integrals** | 88 |
| I | Definition of double integrals | 88 |
| II | Change of variables in double integrals | 98 |
| III | Applications. Volumes and surfaces | 104 |
| IV | Definition of surface integrals | 110 |
| V | Condition for the surface integral $\iint \mathrm{A}\,dy\,dz+\mathrm{B}\,dz\,dx+\mathrm{C}\,dx\,dy$ to depend only on the contour | 114 |
| VI | Stokes’ formula | 117 |
| VII | Common roots of three equations | 123 |
| **V** | **Multiple integrals** | 128 |
| I | Definition and fundamental properties of multiple integrals | 128 |
| II | Cases in which the function becomes infinite or indeterminate | 133 |
| III | A few formulas for triple integrals | 136 |
| | **Part two. Laplace’s equation. Expansions in series** | |
| **VI** | **Laplace’s equation** | 141 |
| I | Fundamental formula. Statement of Dirichlet’s principle | 141 |
| II | The Dirichlet problem for a sphere | 147 |
| III | On a generalization of Gauss’s integral | 153 |
| IV | Dirichlet’s principle for a convex surface | 158 |
| **VII** | **Attraction and potential** | 163 |
| I | Definitions and first properties of the potential | 163 |
| II | Poisson’s formula. Characteristic properties of the potential. Attraction of an ellipsoid | 168 |
| III | Attraction of a surface layer. Mr. Bertrand’s theorem | 177 |
| IV | Mr. Robin’s method for finding a layer that exerts no force at an interior point | 188 |
| **VIII** | **Integration of series. Power series** | 195 |
| I | Uniformly convergent series | 195 |
| II | Series arranged in increasing integral powers of the variable | 199 |
| **IX** | **Trigonometric series** | 215 |
| I | General remarks. Dirichlet’s integral | 215 |
| II | The Fourier series. Order of magnitude of the coefficients. Its uniform convergence | 227 |
| III | On the most general trigonometric series. Mr. Cantor’s theorem | 239 |
| IV | The Poisson integral. Approximate representation of functions | 248 |
| **X** | **Multiple series** | 264 |
| I | General remarks on multiple series. Cauchy’s theorem | 264 |
| II | Some applications | 270 |
| III | Examples of multiple series in which the integers are not arbitrary | 280 |
| | **Part three. Geometric applications** | |
| **XI** | **Theory of envelopes. Ruled surfaces. Congruences and complexes** | 289 |
| I | Theory of envelopes. Developable surfaces | 289 |
| II | Ruled surfaces. Line congruences | 301 |
| III | General remarks on complexes. Linear complexes | 311 |
| **XII** | **Theory of contact. Curvature** | 318 |
| I | Contact of plane curves | 318 |
| II | Curvature of plane curves. Evolutes and involutes | 326 |
| III | Contact of space curves. Contact of curves and surfaces | 335 |
| IV | Remarks on algebraic space curves; Cayley’s formulas. Curves whose tangents belong to a linear complex | 348 |
| **XIII** | **Curvature and torsion of space curves. Fundamental formulas** | 360 |
| I | Curvature and torsion of space curves. Center of curvature | 360 |
| II | Frenet’s formulas. Some applications | 365 |
| III | Evolutes of space curves. Helices. Spherical curves | 371 |
| **XIV** | **Curves drawn on a surface** | 380 |
| I | Curvature of curves drawn on a surface. Euler’s and Meusnier’s theorems | 380 |
| II | Lines of curvature. General properties and equations | 387 |
| III | Joachimsthal’s theorem. Dupin’s theorem | 394 |
| IV | A surface that is the envelope of spheres. Dupin’s cyclide | 399 |
| V | General remarks on asymptotic lines. A few examples | 404 |
| VI | Asymptotic lines of certain ruled surfaces | 410 |
| **XV** | **Applicable surfaces. Conformal representation. Geographical maps** | 420 |
| I | Expression for the square of the element of arc on a surface | 420 |
| II | Conformal representation of a plane on a plane | 429 |
| III | A few examples of conformal representation. On linear substitutions | 435 |
| IV | Map of a surface | 451 |

## How it was made

AI-transcribed, AI-translated and AI-edited. Most of the work was done on 27 December 2026.

- **French text.** ChatGPT transcribed pages 1 to 87 in June 2026; the model was not recorded. OpenAI GPT-6.2 Sol at reasoning effort max transcribed pages 88 to 457 on 27 December 2026, in twenty parts. Claude Sonnet 5.6 at effort medium read every page beside the photograph, in twenty separate runs, and once more after the corrections, in twenty runs with the photographs of another copy. A program had put errors into the text that it read. The first reading found 426 of 432, the second 459 of 464. Claude Opus 5.5 at effort high decided doubtful places on enlarged photographs. A program looked up every word in a French dictionary. A few errors may remain.
- **English.** GPT-6.2 Sol at reasoning effort max translated pages 88 to 457 in the same runs in which it transcribed them. The introduction, the contents and pages 1 to 87 it translated in whole paragraphs, through the Batch API: a program took out the displayed formulas and put them back afterwards. For the openings of Kronecker’s Grundzüge, Picard’s Traité d’analyse I and Poincaré’s Œuvres I together this cost $2.92. The cost of the other parts was not recorded.
- **The author’s voice.** The translator was told to imagine the author speaking today: the same person, with the same temper and pace, in an English that a reader takes in at the first reading. The author’s images stay, the English is as formal as the author meant to sound, and nothing is added. The instructions name what makes a translation dead, and they had a paragraph on how Picard speaks.
- **The check of the English.** Claude Opus 5.5 at effort medium, in five runs, read the English of pages 88 to 457 beside the French, paragraph by paragraph, and Claude Opus 5.6 at effort max that of the opening. Changes of meaning had been put in for this reading too. In the newer parts of this book and of three others 58 of 60 were found, in the opening 29 of 30. On 29 December 2026 the English was laid beside Chlee’s translation of 2025, which we had not known, sentence by sentence. A program marked 791 pairs of sentences in which the two may say different things. Claude Opus 5.6 read these at effort max and 1,581 others at effort medium, and looked up the French wherever there was a doubt. In the remaining pairs, about 1,520, the two have nearly the same words; the words that differ were read there as a list. After this 53 places of ours were changed, and three slips of the print were added to the list of misprints. Another 24 places took the word that our other books have for the same thing. Programs compared the formulas, the page marks and the notes of the two languages.
- **Misprints.** The original text keeps every reading of the print. The translator and the readers noted what seemed wrong in it. Claude Opus 5.5 at effort high looked these places up on the photographs, and other runs of Claude Opus 5.5 and 5.6 at effort high tried to refute each correction by calculation. In this book, Kronecker’s and Poincaré’s they tested 209 corrections, and 27 fell. Claude Opus 5.6 at effort max decided what remained and added misprints that it found itself. The list has not yet been reviewed in full by a human reader.
- **Figures.** ChatGPT drew figures 1 and 2, Claude Opus 5.6 at effort max figures 3 to 7 and GPT-6.2 Sol figures 8 to 21, after the print. Each was compared with the print side by side.
- **What we tried, and what changed.** The pages were read twice because the pictures of the first reading were too small; it would have been cheaper to fetch the best photographs first. The opening had an older English that was stiff. It was translated again, with instructions that put the author’s voice first. Asking a reader to refute a correction of the print is worth its cost: 27 of 209 fell.
- **Assembly.** OpenAI GPT-6.3 Astra at reasoning effort max (Codex) put the parts together. Claude Opus 5.6 at effort max made the corrections, compiled the glossary and the guide to the notation, and set the reader. This was done on 27 December 2026.

The steps with models, settings and costs, and all instructions in full, are in [how_it_was_made.yaml](how_it_was_made.yaml). The method is described in [METHOD.md](../METHOD.md).

Photographs: the copies of the [Boston Public Library](https://archive.org/details/traitdanalyse01pica) and of the [University of California](https://archive.org/details/traitedanalyse01picarich), both at the Internet Archive.

The review covers the wording, the formulas and the navigation. It does not certify every mathematical argument. Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other editions

- An earlier English translation of all three volumes: Émile Picard, *Treatise on Analysis*, translated by Chlee, on Scribd: [Volume I](https://www.scribd.com/document/962782804/Traite-Danalyse-Picard-2) (28 August 2025), [Volume II](https://www.scribd.com/document/962782806/Traite-Danalyse-Picard-1) (19 October 2025), [Volume III](https://www.scribd.com/document/962782787/Traite-Danalyse-Picard) (19 November 2025). We did not know of it when we made ours from the French. On 29 December 2026 we compared the two sentence by sentence and changed 53 places of ours; the glossary gives Chlee’s word beside ours.
- An unfinished Japanese translation by Toshiya Saitō was printed by the mathematics department of Keio University in 2002 ([CiNii BA57726156](https://ci.nii.ac.jp/ncid/BA57726156)). We have not seen it.
- The *Traité* went on with two more volumes, on the theory of functions and on differential equations. They are not in this edition. Later editions of the first volume were revised.

## Rights

Picard died on 11 December 1941. The book appeared in 1891. It is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, drawings, editing and typesetting to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The works cited in the glossary and in the notes keep their own terms. The edition is published for educational, non-profit purposes. If you hold rights in a part of it and object to its publication here, please open an issue and we will take that part down.
