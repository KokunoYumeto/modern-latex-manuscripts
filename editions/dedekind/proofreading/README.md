# Proofreading of the Dedekind reader

All of it was done by Claude Opus 5.6 (Anthropic) at effort max on 22 December 2026.

- **The two works.** The German text was read against the first printings (1872 and 1888), page by page. The preface to the second edition was read against the printing of 1893, the preface to the third edition against that of 1918. The words and the punctuation were then compared by program with the machine readings of the first two printings of each work, and the numbers in the second work with those of 1888, 1893 and 1918. Every difference was looked up in the scans.
- **The lecture, the posthumous pieces, the letters and Emmy Noether's notes.** The German text was read against the collected works of 1932, page by page, and its words were compared by program with a machine reading of the scans.
- **The English** was read against the German, sentence by sentence, by the model that had made it. Formulas, article numbers, notes and emphasis were compared by program.

Files:

- [corrections.tsv](corrections.tsv): the places where the earlier German text of this repository, in `working-texts/dedekind.zip`, had other words or formulas than the prints. For the two works that text followed the collected works, so some of the differences are those between the printings. Spelling, punctuation and emphasis were restored throughout and are not listed one by one.
- [misprints_of_the_print.tsv](misprints_of_the_print.tsv): four misprints of the first printings and seven misprints and slips of the collected works. They stay in the German text, are marked there with a small circle, and are listed in the appendix of the reader. The translation follows the corrected reading.
