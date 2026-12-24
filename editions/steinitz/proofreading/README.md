# Proofreading of the texts, 21 to 24 December 2026

The numbers of the papers are those of the reader; papers 1 to 18 are the folders 01 to 18.

## Papers 1 to 18, 21 and 22 December

- German: all eighteen papers read whole against scans of the prints, page by page, by Claude Opus 5.6 (Anthropic) at effort max, and compared by program with a machine reading (OCR) of the scans.
- English: all eighteen papers read whole against the German by Claude Opus 5.6 at effort max. The formulas, notes, page numbers and emphasis of the two texts were compared by program.
- Chinese: translated from the corrected German by Claude Opus 5.6 (max), then read whole against the German, paragraph by paragraph, by two further runs of Claude Opus 5.6 (high): 68 parts, 2,300 paragraphs. To test this reading, 37 errors (omitted sentences, exchanged formulas, lost negations, changed quantifiers and directions) were put into six of the parts beforehand without the readers knowing; all 37 were reported. The reading led to corrections at 34 places, single words and terms, and found one more misprint of the 1912 print. The formulas are taken from the German by program, which also compared notes, page markers, marks of misprints and the length of the paragraphs. The Chinese texts of August 2026 were not used.
- Figures: the 33 figures are redrawn in TikZ and compared with the scans.

## Papers 19 to 23, 23 and 24 December

- German: read twice from the page images, by Claude Opus 5.6 (low), whose reading is the text, and by Claude Haiku 5.5 (high). The two readings were compared word by word, and the places where they differed were decided on the scan.
- English: translated by GPT-6.2 Sol (OpenAI) at reasoning effort max, then read whole beside the German by two runs of Claude Opus 5.6 (high). To test this reading, fourteen mistakes were put into the English beforehand without the readers knowing where; all fourteen were reported. Claude Opus 5.6 (max) decided on their remarks and changed 16 places. Formulas, notes and page numbers of the two texts were compared by program.
- Figures: the 15 figures are drawn in TikZ and compared with the scans.
- Chinese: these five papers are not translated into Chinese.

## The list of misprints

Every entry of the list was read on the page image of the print.

## Files

- [changes_german_english.tsv](changes_german_english.tsv): 4260 rows, the changes made to the German and English texts of August 2026 (papers 1 to 18).
- [changes_english_19_to_23.tsv](changes_english_19_to_23.tsv): 16 rows, the changes made to the English of papers 19 to 23 after the reading. The paragraphs are counted in each paper.
- [changes_chinese.tsv](changes_chinese.tsv): 23 rows, the changes made to the new Chinese after the reading against the German. «5» stands for the fifth formula of the paragraph.
- [misprints_of_the_prints.tsv](misprints_of_the_prints.tsv): 243 misprints of the original printings. They stay in the text, are marked there with a small circle, and are listed in the appendix of the reader.
- [open_places.tsv](open_places.tsv): 2 places where the scan is cut and the reading comes from the context.
