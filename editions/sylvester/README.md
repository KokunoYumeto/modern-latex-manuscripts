# James Joseph Sylvester, *Collected Mathematical Papers*, Volume I (1837–1853)

The first volume of Sylvester's collected papers (Cambridge University Press, 1904, edited by H. F. Baker), set anew in LaTeX: all sixty-eight papers, H. F. Baker's prefatory note and his closing note on Sylvester's theorems on determinants.

**Reader, 22 December 2026:** [PDF](reader/Sylvester_Collected_Mathematical_Papers_I_Reader.pdf) (484 pages) · [LaTeX source](reader/source/)

- The papers are on elimination, determinants, invariants and canonical forms, Sturm's theorem and the roots of equations, conics and quadratic forms, combinatorial analysis and Fresnel's theory of crystals. Paper 57, on the syzygetic relations of two functions, closes with Sylvester's own glossary of his terms.
- Papers 44, 55 and 56 were published in French. They stand in English at their place, and the French originals follow after the last paper.
- The numbers in the margin are the pages of the volume of 1904. H. F. Baker's references to other pages are links.
- The text keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to a list of 231 with the reading that is meant.
- The eleven drawings are redrawn in TikZ. An appendix explains the notation.

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle. The line `\EdMattertrue` in `macros.tex` prints Baker's additions of 1904; with `\EdMatterfalse` they are left out.

## How it was made

OpenAI GPT-5.6 Sol, working in Codex at reasoning effort ultra, transcribed the volume from a [scan of the Internet Archive](https://archive.org/details/collectedmathem01sylvrich) and translated the three French papers by August 2026.

On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort extra high read the whole text against the scan, page by page, and compiled the list of misprints; the text was corrected in 2,822 places. Claude Opus 5.6 at effort max compared the three translations with the French, redrew the drawings, wrote the guide to the notation and made the reader.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Translations

Translations of the volume into Simplified Chinese, Japanese and Korean are [working texts](../../working-texts/sylvester/). They were made before the corrections of the English and are being compared with it.

## Rights

Sylvester died in 1897; his papers are in the public domain. H. F. Baker died in 1956. His additions, published in 1904, are in the public domain in the United States; in the European Union they are protected until the end of 2026. The project dedicates its rights in the AI-produced transcription, translation, corrections and typesetting to the public domain under CC0 1.0. The edition is published for educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open an issue and we will take it down.
