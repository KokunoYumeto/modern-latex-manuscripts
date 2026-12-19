# Ernst Steinitz: collected papers in German, English and Simplified Chinese

Eighteen works of Ernst Steinitz (1871–1928), each in three languages: the German text transcribed from the page images of
the print, an English translation and a Simplified Chinese translation made from that German. This is the edition finished on
24 August 2026; it replaces the earlier German and English readers in [reader-pdfs/steinitz](../../reader-pdfs/steinitz/)
and [sources/steinitz](../../sources/steinitz/), which are kept for their history (see [docs/steinitz-map.md](../../docs/steinitz-map.md)).

Each folder holds `de/`, `en/` and `zh_hans/`, each with the LaTeX source of the reader (one file, its parts inlined) and its
PDF, and `figures/` where the work has figures (cleaned crops of the scan of the print). The German and English sources compile
with pdfLaTeX, except where the preamble loads fontspec (1899 Stetigkeit, 1912 Rechteckige Systeme I–II: XeLaTeX); the Chinese
sources compile with XeLaTeX and CJK fonts. The 1910 *Algebraische Theorie der Körper* is the exception: its German and English
readers set §§1–22 from a PDF (`base_*_1-22.pdf`) and only §§23–24 from LaTeX, because the LaTeX of §§13–14 and 17–19 has not
been found; its Chinese is LaTeX throughout.

## How it was made

The edition was made in a project to transcribe every work of Steinitz for which a lawful page image could be found. The German
was transcribed from the page images of the print and checked against them; the English and the Chinese were made from the German
so fixed, with the formulas carried over unchanged. The work was done by GPT-5.6 Sol (OpenAI) in Codex at reasoning effort ultra
(22 threads, one of which ran at reasoning effort high), in August 2026. For six works (1894, 1899 Moduln, 1905, 1906, 1910,
1913) the first text was made in June 2026 by OpenAI models at reasoning effort ultra and taken into the August project. The
whole was made under the coordination of Floris Alderliefste, who has checked it and takes responsibility for its quality.

On 19 December 2026 Claude Opus 5.5 (Anthropic) at effort max
- compared the letters of every German and English part, built with pdfLaTeX, with the edition's own PDFs (the same letters,
  each as often, where the PDF's text layer gives them back);
- found that the English PDFs of the 1914 *Fortsetzung* and of *Polyeder und Raumeinteilungen* printed the section sign as
  “ğ” and “ß” as “SS” (a fault of their font set-up), and rebuilt those two PDFs with pdfLaTeX from the same source;
- made a spot check of 8 pages: printed p. 294 of the 1897 paper (German, and the Chinese of the same passage), pp. 62–63 of
  *Stetigkeit und Differentialquotient*, p. 127 of the Reye paper (German and English), p. 40 of the *Beiträge zur Analysis
  situs* and p. 138 of the 1928 paper, each against the scan. What it found is in the table.

## The works, and the checks each has had

| Folder | Year | Work | Checks (August 2026 unless dated otherwise) |
|---|---|---|---|
| [01_1894_configurationen](01_1894_configurationen/) | 1894 | *Über die Construction der Configurationen n₃* (Inaugural-Dissertation, Breslau (L. Köhler), 1894, 45 pp.) | The German and English were first made in June 2026 and carried into the August project, which qualified the copy of the 1894 print used as source, rebuilt both texts and reviewed every page of both (13 August 2026). No page-by-page reading of this German against the scan is recorded. |
| [02_1897_configurationen_zug](02_1897_configurationen_zug/) | 1897 | *Über die Unmöglichkeit, gewisse Configurationen n₃ in einem geschlossenen Zuge zu durchlaufen* (Monatshefte für Mathematik und Physik 8 (1897), 293–296) | The German was read again against the page images of pp. 293–296, whole pages and enlarged crops of the dense passages, and the English was revised directly against the German; every page was reviewed (13 August 2026). Spot check, 19 Dec 2026: A spot check on 19 December 2026 compared printed p. 294 of the German with the scan (and the Chinese of the same page with the German): the words agree, but the Greek ν of the print is set as v (three places) and the Fraktur 𝔟 as b (four places); two paragraph breaks and one comma were added. The English and Chinese carry the same letters. |
| [03_1899_moduln](03_1899_moduln/) | 1899 | *Zur Theorie der Moduln* (Mathematische Annalen 52 (1899), 1–57) | The German and English were first made in June 2026 and carried into the August project, which rebuilt both and reviewed all 43 German and 38 English pages. No page-by-page reading of this German against the scan is recorded. |
| [04_1899_stetigkeit](04_1899_stetigkeit/) | 1899 | *Stetigkeit und Differentialquotient* (Mathematische Annalen 52 (1899), 58–69) | The German was finished against the scan in August 2026, with the fractions normalised; every page and every dense block of formulas was rendered and inspected (13 August 2026). Spot check, 19 Dec 2026: A spot check on 19 December 2026 compared printed pp. 62–63 of the German with the scan: one sentence is reworded (the print reads “wird, so folgt aus [formulas] unter Berücksichtigung von (5) und (10)”, the text “wird. Ferner ist [formulas] Unter Berücksichtigung von (5) und (10) folgt daher”), the formula (9) has an x = the print does not have, the product dot in (5) is dropped, and the second of two equations the print numbers (14) is numbered (14′). |
| [05_1901_abelsche_gruppen](05_1901_abelsche_gruppen/) | 1901 | *Zur Theorie der Abel'schen Gruppen* (Jahresbericht der Deutschen Mathematiker-Vereinigung 9 (1901), 80–85) | The German was repaired against the scan, the dense displays of quotients and polynomials one by one, and every page was reviewed (13 August 2026). |
| [06_1901_reye](06_1901_reye/) | 1901 | *Die Geraden der Reye'schen Configuration* (Archiv der Mathematik und Physik (3) 1 (1901), 124–132) | The German was read against a high-resolution scan of pp. 124–132 with no reading left undecided, and the English was made from the German so fixed (14 August 2026). Spot check, 19 Dec 2026: A spot check on 19 December 2026 compared printed p. 127 of the German with the scan, and the English of that page with the German: the German agrees with the print word for word, and the English renders it faithfully, with one loose term: “vollständiges Vierkant” (a complete four-edge) is given as “complete quadrangle”. |
| [07_1905_polyeder_einseitig](07_1905_polyeder_einseitig/) | 1905 | *Über ein merkwürdiges Polyeder von einseitiger Gesamtfläche* (Journal für die reine und angewandte Mathematik 130 (1905), 281–307) | The text was first made in June 2026; in August it was compared again with the scan of the Göttingen digitisation (GDZ), every page reviewed and the dense passages inspected at very high magnification (24 August 2026). The six figures are cleaned crops of that scan. |
| [08_1906_euler_polyeder](08_1906_euler_polyeder/) | 1906 | *Über die Eulerschen Polyederrelationen* (Archiv der Mathematik und Physik (3) 11 (1906), 86–88) | The German and English are those of June 2026, carried into the August project unchanged. No reading of them against the scan is recorded. |
| [09_1908_analysis_situs](09_1908_analysis_situs/) | 1908 | *Beiträge zur Analysis situs* (Sitzungsberichte der Berliner Mathematischen Gesellschaft 7 (1908), 29–49) | The German was made from the page images of pp. 29–49 with no reading left undecided, and the English from that German, with a second look at pp. 36–42 (August 2026). Spot check, 19 Dec 2026: A spot check on 19 December 2026 compared printed p. 40 of the German with the scan: it agrees with the print word for word, footnote included; one letter-spaced phrase is not letter-spaced. |
| [10_1910_koerper](10_1910_koerper/) | 1910 | *Algebraische Theorie der Körper* (Journal für die reine und angewandte Mathematik 137 (1910), 167–309) | The German and English (§§1–24) were made in June 2026; in August their readers were rebuilt with the page numbers repaired, the text unchanged, and every page rendered (14 August 2026). No page-by-page reading of §§1–22 against the scan is recorded. The Chinese is complete (§§1–24). |
| [11_1912_rechteckige_systeme_I](11_1912_rechteckige_systeme_I/) | 1912 | *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I* (Mathematische Annalen 71 (1912), 328–354) | The German was made again from the scan in August 2026, because the earlier text had condensed it; every page was reviewed at 180 dpi. The English was made from that German and checked against the scan at 600 dpi where formulas were dense (14 August 2026). |
| [12_1912_rechteckige_systeme_II](12_1912_rechteckige_systeme_II/) | 1912 | *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. II* (Mathematische Annalen 72 (1912), 297–345) | The German was made again from 49 page images at 400 ppi, every page checked whole and at high magnification, and the English was made from it (21 August 2026). |
| [13_1913_bedingt_konvergente_reihen_I](13_1913_bedingt_konvergente_reihen_I/) | 1913 | *Bedingt konvergente Reihen und konvexe Systeme. I* (Journal für die reine und angewandte Mathematik 143 (1913), 128–175) | The German and English were first made in June 2026; in August the German was checked against the 49-page scan (14 August 2026). |
| [14_1914_bedingt_konvergente_reihen_II](14_1914_bedingt_konvergente_reihen_II/) | 1914 | *Bedingt konvergente Reihen und konvexe Systeme. (Fortsetzung)* (Journal für die reine und angewandte Mathematik 144 (1914), 1–40) | The German was corrected against the 40-page scan, every page reviewed at 180 dpi (15 August 2026), and the English was corrected with it. |
| [15_1916_bedingt_konvergente_reihen_III](15_1916_bedingt_konvergente_reihen_III/) | 1916 | *Bedingt konvergente Reihen und konvexe Systeme. (Schluß)* (Journal für die reine und angewandte Mathematik 146 (1916), 1–52) | The German was finished in August 2026 with a replay of every defect found earlier, and the English with no reading left undecided (22 August 2026). |
| [16_1922_polyeder_und_raumeinteilungen](16_1922_polyeder_und_raumeinteilungen/) | 1922 | *Polyeder und Raumeinteilungen* (Encyklopädie der mathematischen Wissenschaften III.1.2, Heft 9, article III AB 12 (completed 1916, published 1922), 1–139) | The German was transcribed directly from the page images in thirteen blocks, the dense passages checked one by one, with no reading left undecided; the English was made from it and repaired after a full sweep (15 August 2026). |
| [17_1927_isoperimetrische_probleme_I](17_1927_isoperimetrische_probleme_I/) | 1927 | *Über isoperimetrische Probleme bei konvexen Polyedern* (Journal für die reine und angewandte Mathematik 158 (1927), 129–153) | The German was made from the page images of pp. 129–153 with no reading left undecided, pp. 141–153 checked a second time, and the English made from it (August 2026). |
| [18_1928_isoperimetrische_probleme_II](18_1928_isoperimetrische_probleme_II/) | 1928 | *Über isoperimetrische Probleme bei konvexen Polyedern (Fortsetzung)* (Journal für die reine und angewandte Mathematik 159 (1928), 133–143) | The German was made from the page images unit by unit and every page reviewed, and the English made from it (August 2026). Spot check, 19 Dec 2026: A spot check on 19 December 2026 compared printed p. 138 of the German with the scan: the words agree with the print; seven emphases of the print (italics, letter-spacing) are not reproduced. |

## What is not done

- A further full reading of the German of every work against the scans (by Gemini, or by an agent at effort medium or high).
  The spot check found departures from the print in *Stetigkeit und Differentialquotient* (a reworded sentence and three
  small normalisations on pp. 62–63), so that work may need a new pass; in the 1897 paper the Greek ν is set as v and the
  Fraktur 𝔟 as b.
- The LaTeX of §§1–22 of the 1910 *Algebraische Theorie der Körper* in German and English (§§1–12, 15, 16 and 20 exist in
  earlier June 2026 files; §§13–14 and 17–19 have not been found).
- A note of 24 October 2026 on the earlier readers says that the English had one compressed passage in each of the 1894,
  1899 Moduln, 1905 and 1912 papers; these passages have not been located in this edition.
- Works of Steinitz not transcribed: the 1897 note on homogeneous linear congruences (Jahresbericht DMV 5), the 1903
  *Sitzungsberichte* paper on linear transformations of a determinant, *Über die Anziehung hyperboloidischer Schalen*
  (Crelle 129, 1905), the 1908 *Archiv* paper on convex polyhedra not derivable from a tetrahedron, the Encyklopädie article
  III AB 5a *Konfigurationen der projektiven Geometrie* (1910), *Über Konfigurationen* (Archiv (3) 16, 1910; no page images
  obtained) and *Über die Maximalzahl der Doppelpunkte bei ebenen Polygonen von gerader Seitenzahl* (Math. Z. 17, 1923).
- The figures are cleaned crops of the scan; drawing them in TikZ is open.

Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Rights

Steinitz died in 1928 and every work here was published between 1894 and 1928, so all of them are in the public domain in the
Netherlands and the rest of the European Union, and in the United States. The transcription, the translations, the corrections
and the typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright;
where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0.
