# Proofreading of the texts, 21 and 22 December 2026

The numbers of the papers are those of the folders 01 to 18.

- German: all eighteen papers read whole against scans of the prints, page by page, by Claude Opus 5.6 (Anthropic) at effort max, and compared by program with a machine reading (OCR) of the scans.
- English: all eighteen papers read whole against the German by Claude Opus 5.6 at effort max. The formulas, notes, page numbers and emphasis of the two texts were compared by program.
- Chinese: translated from the corrected German by Claude Opus 5.6 (max), then read whole against the German, paragraph by paragraph, by two further runs of Claude Opus 5.6 (high): 68 parts, 2,300 paragraphs. To test this reading, 37 errors (omitted sentences, exchanged formulas, lost negations, changed quantifiers and directions) were put into six of the parts beforehand without the readers knowing; all 37 were reported. The reading led to corrections at 34 places, single words and terms, and found one more misprint of the 1912 print. The formulas are taken from the German by program, which also compared notes, page markers, marks of misprints and the length of the paragraphs. The Chinese texts of August 2026 were not used.
- Figures: the 33 figures are redrawn in TikZ and compared with the scans.

Files:

- [changes_german_english.tsv](changes_german_english.tsv): 4260 rows, the changes made to the German and English texts of August 2026.
- [changes_chinese.tsv](changes_chinese.tsv): 23 rows, the changes made to the new Chinese after the reading against the German. «5» stands for the fifth formula of the paragraph.
- [misprints_of_the_prints.tsv](misprints_of_the_prints.tsv): 225 misprints of the original printings. They stay in the text, are marked there with a small circle, and are listed in the appendix of the reader.
- [open_places.tsv](open_places.tsv): 2 places where the scan is cut and the reading comes from the context.
