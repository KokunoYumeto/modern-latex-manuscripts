# Proofreading of Sylvester's *Collected Mathematical Papers*

## Volume I

- The whole text (650 printed pages) was read against the scan, page by page, by Claude Opus 5.6 (Anthropic) at effort extra high on 22 December 2026. The six places where that reading left a doubt were settled by Claude Opus 5.6 at effort max on enlargements of the scan.
- The English of the three French papers (44, 55 and 56) was compared with the French by Claude Opus 5.6 at effort max.
- The words were compared by program with the text layer of the Internet Archive's scan, and the paragraph breaks at the page changes were measured on the scan.
- On 28 December 2026 the formulas were compared by program with a second machine reading of the scan. In a trial the program had shown all of 639 planted errors. It leaves commas out, and commas between the entries of determinants are missing in many places of our text.
- Sixteen pages chosen at random were read once more, with 32 errors put in on purpose. All were found.
- The eleven drawings are redrawn in TikZ and were laid over the originals.

Files: [corrections.tsv](corrections.tsv), the 2,853 corrections of the reading, with the page of the volume, the text before and the text after; [misprints_of_the_print.tsv](misprints_of_the_print.tsv), the 231 misprints of the print of 1904.

## Volumes II to IV

- `misprints_II.tsv`, `misprints_III.tsv`, `misprints_IV.tsv`: page and paper, what the print has, what is meant, and a remark. Entries that begin with *Uncertain* are not settled.
- `errors_in_the_mathematics_II.tsv`, `_III.tsv`, `_IV.tsv`: the places where the text says something that is not true, with the number that the reader gives them. Some are slips of the pen in a calculation, others concern a statement. The remark tells how the place was checked. The checks were made by AI models; no mathematician has gone through the lists so far.
- Words compared with the machine readings of the libraries: all pages except eleven (III 40, 193, 298, 458, 618; IV 24, 99, 189, 379, 559, 649) and about fifty pages that consist of tables.

The formulas are in LaTeX between dollar signs. A few commands are those of the edition: `\Qbr` is Cayley's bracket (two round brackets that cross), `\Dnm` the sign of the denumerant (a D turned round), `\Egt` and `\Elt` an equals sign above *greater* or *less*, `\DFrac` a fraction with a double stroke, `\Heb` a Hebrew letter. They are defined in `sylvester.tex` in the source folders.
