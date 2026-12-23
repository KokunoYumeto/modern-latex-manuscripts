# Proofreading of the Dedekind reader

It was done by Claude Opus 5.6 (Anthropic) on 22 and 23 December 2026, at effort max where nothing else is said.

- **The two works.** The German text was read against the first printings (1872 and 1888), page by page. The preface to the second edition was read against the printing of 1893, the preface to the third edition against that of 1918. The words and the punctuation were then compared by program with the machine readings of the first two printings of each work, and the numbers in the second work with those of 1888, 1893 and 1918. Every difference was looked up in the scans.
- **The lecture, the posthumous pieces, the letters and Emmy Noether's notes.** The German text was read against the collected works of 1932, page by page, and its words were compared by program with a machine reading of the scans.
- **The letter to Borchardt (1877)** was transcribed by eye from the first printing, page by page. **The explanations of the fragments of Riemann (1892)** were read against the second edition of Riemann's works, page by page, and their formulas were recalculated. The words of both were compared by program with a machine reading of volume I of the collected works (1930).
- **The English** was compared with the German, sentence by sentence, by two second readers at effort high, who had not made it. They reported 123 places, all of which were looked at. Formulas, article numbers, notes and emphasis were compared by program.

Files:

- [corrections.tsv](corrections.tsv): the places where the earlier German text of this repository, in `working-texts/dedekind.zip`, had other words or formulas than the prints. For the two works that text followed the collected works, so some of the differences are those between the printings. Spelling, punctuation and emphasis were restored throughout and are not listed one by one.
- [misprints_of_the_print.tsv](misprints_of_the_print.tsv): four misprints of the first printings of the two works, seven misprints and slips of the collected works of 1932, two misprints of the letter to Borchardt and two of the explanations of 1892. They stay in the German text, are marked there with a small circle, and are listed in the appendix of the reader. The translation follows the corrected reading.
