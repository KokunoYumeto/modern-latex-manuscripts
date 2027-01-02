# Glossaries

**All our glossaries stand together in [mathematical-glossaries](https://github.com/KokunoYumeto/mathematical-glossaries)** since 2 January 2027: every list in the same form, a table for each language, and [a page where you can look up a word](https://kokunoyumeto.github.io/mathematical-glossaries/) in all of them. A program renews it every night from the editions. It also has lists that are not on this page: the term decisions of EGA, FGA and SGA in Spanish, Portuguese, Vietnamese, Chinese, Japanese and Korean, SGA 2 and SGA 6, Grothendieck's archive, Illusie, Verdier and Deligne, every defined term of the Stacks project and of the Open Logic Text, and Emmy Noether in Turkish, Ukrainian, Russian and Interslavic. This page goes further into the old books: it sets their words side by side, explains them in their own language, and says how the lists are made.

For each of our translations we write down which English word stands for which word of the original, where it occurs, and which works in English use that word. The lists are printed at the end of the books. Here they are as tables, so that one can search them, correct them and use them for other translations.

**All of them in one table:** [all_terms.tsv](all_terms.tsv), 11,194 lines from 91 glossaries with 10,809 entries. The columns: original, English, language, author, work, place in the work, remarks and works in English, file. Al-Khwārizmī and al-Battānī appear there with the Latin and German words as well. The tables are plain text with tabs between the columns and open in any spreadsheet program. To look up a word in a downloaded copy: `grep -i "integral" all_terms.tsv`.

**Side by side:** the lists belong together. One page for each of the old languages shows where the same word stands in several books, what each has for it, and why, where they differ: [Sanskrit](side-by-side/sanskrit.md) · [Chinese, with the Korean and the Japanese book](side-by-side/chinese.md) · [Arabic](side-by-side/arabic.md). Whoever knows these languages is invited to check them: nobody here is an expert, and an [issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues) with one line is enough.

[Arabic, Sanskrit, Chinese and Japanese](#arabic-sanskrit-chinese-and-japanese) · [Latin, Italian, French and German](#latin-italian-french-and-german) · [Emmy Noether](#emmy-noether) · [Grothendieck and his school](#grothendieck-and-his-school) · [Open Logic](#open-logic) · [Stacks project](#stacks-project) · [Courses in Indonesian](#courses-in-indonesian) · [Open-source mathematics in Chinese](#open-source-mathematics-in-chinese) · [Words explained in their own language](#words-explained-in-their-own-language) · [What the translator gets](#what-the-translator-gets) · [How a glossary is made](#how-a-glossary-is-made)

## Arabic, Sanskrit, Chinese and Japanese

All into English.

| Author | Work | From | Terms | |
|---|---|---|---:|---|
| al-Khwārizmī | *Algebra*, *Arithmetic*, astronomical tables, with the Latin and the German of the old translations | Arabic | 93 | [glossary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/glossary.tsv) |
| al-Khwārizmī | *Algebra* in the Latin of Gerard of Cremona | Latin | 29 | [glossary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/algebra_gerard/glossary.tsv) |
| al-Khwārizmī | *Arithmetic* (*Dixit Algorizmi*) | Latin | 35 | [glossary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/arithmetic/EN/glossary.tsv) |
| al-Khwārizmī | the Jewish calendar | Arabic | 14 | [glossary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/calendar/EN/glossary.tsv) |
| al-Khwārizmī | *Geography* | Arabic | 9 | [glossary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/geography/EN/glossary.tsv) |
| al-Battānī | *Zīj*, with Nallino’s Latin | Arabic | 380 | [glossary](https://github.com/KokunoYumeto/al-battani/blob/main/EN/glossary.tsv) |
| al-Battānī | the commentary on the *Zīj* | Arabic | 43 | [glossary](https://github.com/KokunoYumeto/al-battani/blob/main/EN/commentary/glossary.tsv) |
| al-Ṭūsī | كتاب الشكل القطاع *On the Cutting Figure* | Arabic | 70 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/tusi-cutting-figure/glossary.tsv) |
| al-Bīrūnī | القانون المسعودي *The Canon of Masʿūd* | Arabic | 185 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/biruni-masudi-canon/glossary.tsv) |
| al-Bīrūnī | استخراج الأوتار *On Finding the Chords in the Circle* | Arabic | 102 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/biruni-chords/glossary.tsv) |
| al-Karajī | الكافي في الحساب *What Suffices in Arithmetic* | Arabic | 99 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/karaji-what-suffices/glossary.tsv) |
| al-Kāshī | الرسالة المحيطية *The Treatise on the Circumference* | Arabic | 68 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/kashi-circumference/glossary.tsv) |
| Bahāʾ al-Dīn al-ʿĀmilī | خلاصة الحساب *The Essence of Arithmetic* | Arabic | 104 | [glossary](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/bahai-essence-of-arithmetic/glossary.tsv) |
| an Ethiopian handbook | ባሕረ፡ሐሳብ *Baḥra Ḥasāb, The Sea of Reckoning*, on the calendar | Geʿez | 88 | [glossary](https://github.com/KokunoYumeto/bahra-hasab/blob/main/glossary.tsv) |
| Brahmagupta | *Brāhmasphuṭasiddhānta* | Sanskrit | 87 | [glossary](https://github.com/KokunoYumeto/brahmagupta/blob/main/translation/glossary_cited.tsv) |
| Brahmagupta | *Khaṇḍakhādyaka*, with what the old commentators say | Sanskrit | 39 | [words](https://github.com/KokunoYumeto/brahmagupta/blob/main/khandakhadyaka/read/appendices/words.md) |
| Nīlakaṇṭha | आर्यभटीयभाष्यम् *Commentary on the Āryabhaṭīya* | Sanskrit | 104 | [glossary](https://github.com/KokunoYumeto/nilakantha/blob/main/glossary.tsv) |
| Nīlakaṇṭha | the words of his world, with what he and other Sanskrit authors say of them | Sanskrit | 53 | [words](https://github.com/KokunoYumeto/nilakantha/blob/main/glossary/words.tsv) |
| Bhāskara I | आर्यभटीयभाष्यम् *Commentary on the Āryabhaṭīya* (629) | Sanskrit | 133 | [glossary](https://github.com/KokunoYumeto/bhaskara-i/blob/main/glossary.tsv) |
| Dharmakīrti | प्रमाणवार्त्तिकम् *Pramāṇavārttika*, on knowledge and proof | Sanskrit | 282 | [glossary](https://github.com/KokunoYumeto/dharmakirti/blob/main/glossary.tsv) |
| Master Sun | 孫子算經 | Chinese | 65 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/sunzi-suanjing/glossary.tsv) |
|  | 九章算術 *The Nine Chapters*, with Liu Hui’s commentary | Chinese | 112 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/glossary.tsv) |
| Li Ye | 測圓海鏡 *Sea Mirror of Circle Measurements* | Chinese | 70 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/ceyuan-haijing/glossary.tsv) |
| Qin Jiushao | 數書九章 *Nine Sections* | Chinese | 81 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/shushu-jiuzhang/glossary.tsv) |
| Zhu Shijie | 算學啓蒙 *Introduction to Mathematical Studies* | Chinese | 185 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/suanxue-qimeng/glossary.tsv) |
| Zu Chongzhi | 大明曆 *A New Reckoning of the Heavens* | Chinese | 94 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/zu-chongzhi/glossary.tsv) |
| Minggatu | 割圜密率捷法 *Swift Methods for Circle-Division and Precise Rates* | Chinese | 78 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/minggatu/glossary.tsv) |
| Yang Hui | 詳解九章算法 *Mathematical Methods of the Nine Chapters Explained in Detail* | Chinese | 146 | [glossary](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/yang-hui/glossary.tsv) |
| Choi Seok-jeong | 九數略 *Outline of the Nine Numbers*, from Korea | Chinese | 162 | [glossary](https://github.com/KokunoYumeto/gusuryak/blob/main/glossary.tsv) |
| Seki Takakazu | 發微算法 *Hatsubi sanpō* | Chinese (kanbun) | 59 | [glossary](../editions/seki/glossary.tsv) |
| Yoshio Mikami | *The Development of Mathematics in China and Japan*: its terms and titles in characters | Chinese, Japanese | 747 | [glossary](https://github.com/KokunoYumeto/mikami-development-of-mathematics-in-china-and-japan/blob/main/appendix-20261223/glossary_en.tsv) |

## Latin, Italian, French and German

All into English.

| Author | Work | From | Terms | |
|---|---|---|---:|---|
| Niels Henrik Abel | *Œuvres complètes* | French | 55 | [glossary](../editions/abel/glossary.tsv) |
| Luigi Bianchi | *Lezioni di geometria differenziale* | Italian | 156 | [glossary](https://github.com/KokunoYumeto/bianchi-lezioni/blob/main/geometria-differenziale/proofreading/glossary_italian_english.tsv) |
| Luigi Bianchi | *Gruppi continui finiti di trasformazioni* | Italian | 84 | [glossary](https://github.com/KokunoYumeto/bianchi-lezioni/blob/main/gruppi-continui/glossary.tsv) |
| Georg Cantor | the papers | German, French | 91 | [glossary](../editions/cantor/glossary.tsv) |
| Alfred Clebsch and Paul Gordan | *Theorie der Abelschen Functionen* | German | 77 | [glossary](https://github.com/KokunoYumeto/paul-gordan/blob/main/abelsche-functionen/glossary.tsv) |
| Richard Dedekind | *Stetigkeit und irrationale Zahlen*, *Was sind und was sollen die Zahlen?* | German | 110 | [glossary](../editions/dedekind/glossary.tsv) |
| Richard Dedekind | *Ideals, Fields and Modules* | German, French | 91 | [glossary](../editions/dedekind-ideals/glossary.tsv) |
| Richard Dedekind | *Papers and Reviews*, 1852–1912 | German | 63 | [glossary](../editions/dedekind-papers/glossary.tsv) |
| James Joseph Sylvester | *Collected Mathematical Papers* II to IV, the French papers, 1854–1897 | French | 68 | [glossary](../editions/sylvester/glossary.tsv) |
| P. G. Lejeune Dirichlet | *Werke* I | French, German, Latin | 339 | [glossary](https://github.com/KokunoYumeto/dirichlet-collected-works/blob/main/volume-1/glossary.tsv) |
| P. G. Lejeune Dirichlet | *Werke* II | German, French | 260 | [glossary](https://github.com/KokunoYumeto/dirichlet-collected-works/blob/main/volume-2/glossary.tsv) |
| Gotthold Eisenstein | the papers in Crelle’s journal | German, French, Latin | 136 | [glossary](https://github.com/KokunoYumeto/eisenstein-mathematical-papers/blob/main/glossary.tsv) |
| Federigo Enriques | *Le superficie algebriche* | Italian | 133 | [glossary](https://github.com/KokunoYumeto/enriques-superficie-algebriche/blob/main/glossary.tsv) |
| Georg Frobenius | the papers | German | 143 | [glossary](../editions/frobenius/glossary.tsv) |
| Gaston Floquet | *Papers on Linear Differential Equations with Periodic Coefficients* (1883, 1884) | French | 45 | [glossary](../editions/floquet-papers/glossary.tsv) |
| Robert Fricke | *Lehrbuch der Algebra* I (1924) | German | 100 | [glossary](../editions/fricke-algebra-1/glossary.tsv) |
| Robert Fricke | *Lehrbuch der Algebra* II (1926) | German | 190 | [glossary](../editions/fricke-algebra-2/glossary.tsv) |
| Robert Fricke | *Lehrbuch der Algebra* III (1928) | German | 169 | [glossary](../editions/fricke-algebra-3/glossary.tsv) |
| Évariste Galois | *Œuvres mathématiques*, *Manuscrits* | French | 68 | [glossary](https://github.com/KokunoYumeto/evariste-galois-en/blob/main/reader_french_english/glossary.tsv) |
| Carl Friedrich Gauss | *Werke*: the parts translated anew in December 2026 | German, Latin, French | 194 | [glossary](https://github.com/KokunoYumeto/gauss-collected-works/blob/main/reading-editions/new-english/glossary.tsv) |
| Paul Gordan | *Vorlesungen über Invariantentheorie* I | German | 75 | [glossary](https://github.com/KokunoYumeto/paul-gordan/blob/main/vorlesungen/translation/glossary_I.tsv) |
| Paul Gordan | *Vorlesungen über Invariantentheorie* II | German | 90 | [glossary](https://github.com/KokunoYumeto/paul-gordan/blob/main/vorlesungen/translation/glossary_II.tsv) |
| Paul Gordan | dissertation, theta functions, *Formensystem* | Latin, German | 92 | [glossary](https://github.com/KokunoYumeto/paul-gordan/blob/main/short-works/glossary.tsv) |
| Felix Hausdorff | *Grundzüge der Mengenlehre* | German | 101 | [glossary](../editions/hausdorff/glossary.tsv) |
| Erich Hecke | *Theorie der algebraischen Zahlen* | German | 119 | [glossary](../editions/hecke/glossary.tsv) |
| Erich Hecke | *Papers on Zeta Functions and Modular Forms* (1917–1928) | German | 185 | [glossary](../editions/hecke-papers/glossary.tsv) |
| Kurt Hensel | *Zahlentheorie* | German | 82 | [glossary](../editions/hensel/glossary.tsv) |
| Kurt Hensel | *Papers on p-adic Numbers* and *Theorie der algebraischen Zahlen* (1897–1908) | German | 151 | [glossary](../editions/hensel-papers/glossary.tsv) |
| Charles Hermite | *Sur quelques applications des fonctions elliptiques* | French | 72 | [glossary](../editions/hermite/glossary.tsv) |
| Charles Hermite | *Papers and Letters on Numbers, Forms and Functions* (1843–1873) | French | 106 | [glossary](../editions/hermite-papers/glossary.tsv) |
| Felix Klein and Robert Fricke | *Elliptische Modulfunctionen* I, II | German | 113 | [glossary](../editions/klein-fricke/glossary.tsv) |
| Adolf Kneser | *Lehrbuch der Variationsrechnung*, with Chinese | German | 72 | [glossary](https://github.com/KokunoYumeto/kneser-lehrbuch-der-variationsrechnung/blob/main/glossary.tsv) |
| Leopold Kronecker | *Grundzüge einer arithmetischen Theorie der algebraischen Grössen*, *De unitatibus complexis* | German, Latin | 55 | [glossary](../editions/kronecker/glossary.tsv) |
| Ernst Eduard Kummer | *Papers on the Theory of Numbers*, 1837–1874, with his letters to Kronecker | German, Latin, French | 82 | [glossary](../editions/kummer/glossary.tsv) |
| Edmund Landau | *Handbuch der Lehre von der Verteilung der Primzahlen* | German | 163 | [glossary](../editions/landau/glossary.tsv) |
| Edmund Landau | *Einführung in die … Theorie der algebraischen Zahlen und der Ideale* | German | 45 | [glossary](../editions/landau-einfuehrung/glossary.tsv) |
| Edmund Landau | *Papers on Prime Numbers, Prime Ideals and Class Numbers* (1903–1918) | German | 94 | [glossary](../editions/landau-papers/glossary.tsv) |
| Sophus Lie and Friedrich Engel | *Theorie der Transformationsgruppen* II, III | German | 231 | [glossary](https://github.com/KokunoYumeto/lie-engel-transformationsgruppen/blob/main/terms/glossary.tsv) |
| Ernst Lindelöf | *Le calcul des résidus* | French | 83 | [glossary](../editions/lindelof/glossary.tsv) |
| Ernst Lindelöf | *Three Papers* (1894, 1908), one with Edvard Phragmén | French | 48 | [glossary](../editions/lindelof-papers/glossary.tsv) |
| Hermann Minkowski | *Geometrie der Zahlen* | German | 98 | [glossary](../editions/minkowski-geometrie/glossary.tsv) |
| Hermann Minkowski | *Diophantische Approximationen* | German | 68 | [glossary](../editions/minkowski-approximationen/glossary.tsv) |
| Hermann Minkowski | *Papers on the Geometry of Numbers and on Convex Bodies* (1891–1911) | German, French | 203 | [glossary](../editions/minkowski-papers/glossary.tsv) |
| August Ferdinand Möbius | *Gesammelte Werke* I (1885) | German | 95 | [glossary](../editions/moebius-werke-1/glossary.tsv) |
| August Ferdinand Möbius | *Gesammelte Werke* II (1886) | German | 99 | [glossary](../editions/moebius-werke-2/glossary.tsv) |
| August Ferdinand Möbius | *Gesammelte Werke* III (1886) | German | 74 | [glossary](../editions/moebius-werke-3/glossary.tsv) |
| August Ferdinand Möbius | *Gesammelte Werke* IV (1887) | German, Latin | 110 | [glossary](../editions/moebius-werke-4/glossary.tsv) |
| Émile Picard | *Traité d’analyse* I | French | 127 | [glossary](../editions/picard/glossary.tsv) |
| Henri Poincaré | *Papers on Fuchsian Functions, Uniformization and the Arithmetic of Curves* (1887–1912) | French | 125 | [glossary](../editions/poincare-papers/glossary.tsv) |
| Henri Poincaré | *Œuvres* I | French | 81 | [glossary](https://github.com/KokunoYumeto/poincare-oeuvres-tome-1/blob/main/glossary.tsv) |
| Bernhard Riemann | *Gesammelte mathematische Werke* | German, French, Latin | 318 | [glossary](https://github.com/KokunoYumeto/riemann-collected-works/blob/main/glossary.tsv) |
| Friedrich Schottky | *Abel’sche Functionen von drei Variabeln* | German | 74 | [glossary](../editions/schottky/glossary.tsv) |
| Friedrich Schottky and Heinrich Jung | *Papers on Conformal Mapping, Schottky Groups and Abelian Functions* (1877–1912) | German | 109 | [glossary](../editions/schottky-papers/glossary.tsv) |
| Ernst Steinitz | the papers, with Chinese | German | 88 | [glossary](../editions/steinitz/glossary.tsv) |
| Jacob Steiner | *Gesammelte Werke* (1881, 1882) | German, French, Italian | 129 | [glossary](../editions/steiner-werke/glossary.tsv) |
| Heinrich Weber | *Lehrbuch der Algebra* I–III | German | 179 | [glossary](https://github.com/KokunoYumeto/weber-lehrbuch-der-algebra/blob/main/proofreading/glossary.tsv) |
| Karl Weierstrass | *Theorie der Abel’schen Functionen*, with the papers of 1849 and 1854 | German | 44 | [glossary](../editions/weierstrass/glossary.tsv) |
| Karl Weierstrass | *Papers on the Theory of Functions and on Bilinear Forms* (1856–1886) | German | 111 | [glossary](../editions/weierstrass-papers/glossary.tsv) |

## Emmy Noether

| List | Terms | |
|---|---:|---|
| Selected papers, German–English, with works in English | 112 | [list](https://github.com/KokunoYumeto/emmy-noether/blob/main/glossary/german_english.tsv) |
| The same terms in Spanish, French, Russian, Ukrainian, Vietnamese, Chinese, Japanese and Korean, with 369 references to 60 books in these languages | 112 | [list](https://github.com/KokunoYumeto/emmy-noether/blob/main/glossary/nine_languages.tsv) · [references](https://github.com/KokunoYumeto/emmy-noether/blob/main/glossary/nine_languages_references.tsv) |
| Collected works, German–English–Arabic–Persian | 180 | [list](https://github.com/KokunoYumeto/emmy-noether/blob/main/glossary/arabic_persian.tsv) |
| Collected works, German–Vietnamese | 421 | [list](https://github.com/KokunoYumeto/emmy-noether-vi/blob/main/GLOSSARY_vi.tsv) |
| Collected works, German–Korean | 273 | [list](https://github.com/KokunoYumeto/emmy-noether-ko/blob/main/source/terms.csv) |
| Collected works, German–Japanese | 18 | [list](https://github.com/KokunoYumeto/emmy-noether-ja/blob/main/source/terms.csv) |
| Interslavic: the dictionary of the edition, with Russian and Ukrainian | 1,191 | [list](https://github.com/KokunoYumeto/mathematical-glossaries/blob/main/lists/noether_interslavic-mathematical-dictionary.tsv) · [release with the files](https://github.com/KokunoYumeto/emmy-noether-isv/releases/tag/noether-isv-selected-2026-12-22) |

## Grothendieck and his school

| List | Terms | |
|---|---:|---|
| The core vocabulary of EGA and SGA in English, German, Spanish, Portuguese, Vietnamese, Chinese, Japanese and Korean, with the places where mathematicians use the words | 115 | [ega-sga](ega-sga/) |
| EGA I, Chinese | 72 | [list](https://github.com/KokunoYumeto/ega-zh-hans-cn/blob/main/releases/2026-09-23-ega-i-iii/36_ega1-TERMINOLOGY.jsonl) |
| EGA, French–English | 286 | [list](https://github.com/KokunoYumeto/ega-en/blob/main/raw/retranslation_20261025/GLOSSARY.md) |
| EGA, Korean | 172 | [list](https://github.com/KokunoYumeto/ega-ko/blob/main/evidence/terms.jsonl) |
| *La Longue Marche à travers la théorie de Galois*, French–English | 116 | [list](https://github.com/KokunoYumeto/grothendieck-derivateurs/blob/main/en/glossary/GLOSSARY_LM.csv) |
| *Les Dérivateurs*, French–English | 171 | [list](https://github.com/KokunoYumeto/grothendieck-derivateurs/blob/main/en/glossary/GLOSSARY_DER.csv) |
| SGA 4, French–English | 1,326 | [list](https://github.com/KokunoYumeto/sga-en/blob/main/raw/pro_returns/SGA4_READERS_20261112/RECORDS/GLOSSARY_SGA4_FR_EN.tsv) |
| SGA 4½, French–English | 877 | [list](https://github.com/KokunoYumeto/sga-en/blob/main/raw/pro_returns/SGA4HALF_READERS_20261113/RECORDS/GLOSSARY_SGA4HALF_FR_EN.tsv) |
| SGA 5, French–English | 320 | [list](https://github.com/KokunoYumeto/sga-en/blob/main/raw/pro_returns/SGA5_READERS_20261113/RECORDS/GLOSSARY_SGA5_FR_EN.tsv) |
| SGA 7, French–English | 910 | [list](https://github.com/KokunoYumeto/sga-en/blob/main/raw/pro_returns/SGA7_READERS_20261112/RECORDS/GLOSSARY_SGA7_FR_EN.tsv) |

## Open Logic

The [Open Logic Text](https://openlogicproject.org/), from English.

| Into | Terms | |
|---|---:|---|
| Arabic | 275 | [list](https://github.com/KokunoYumeto/OpenLogic-ar/blob/main/TERMS.tsv) |
| Bengali | 247 | [list](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/blob/main/TERMS.tsv) |
| Chinese | 127 | [list](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/blob/main/TERMS.tsv) |
| Common Turkic (constructed) | 607 | [list](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic/blob/main/register/LEXICON.tsv) |
| Dutch | 1,107 | [list](https://github.com/KokunoYumeto/OpenLogic-nl/blob/main/TERMS.tsv) |
| French | 141 | [list](https://github.com/KokunoYumeto/OpenLogic-fr/blob/main/provenance/TERM_DECISIONS.jsonl) |
| Gujarati | 232 | [list](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/blob/main/TERMS.tsv) |
| Hindi | 433 | [list](https://github.com/KokunoYumeto/open-logic-hi/blob/main/TERMS.tsv) |
| Hindi, everyday language | 1,142 | [list](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal/blob/main/TERMS.tsv) |
| Indonesian | 225 | [list](https://github.com/KokunoYumeto/OpenLogic-id/blob/main/TERMS.tsv) |
| Javanese | 207 | [list](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/blob/main/TERMS.tsv) |
| Marathi | 264 | [list](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/blob/main/TERMS.tsv) |
| Pashto | 448 | [list](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/blob/main/TERMS.tsv) |
| Persian | 696 | [list](https://github.com/KokunoYumeto/OpenLogic-fa-ir/blob/main/TERMS.tsv) |
| Portuguese, the glossary of Pedro Lima’s own translation of *Set Theory* | 155 | [list](https://github.com/KokunoYumeto/OpenLogic-pt/blob/main/courses/set-theory/include/glossario-termos.tex) |
| Punjabi (Gurmukhi script) | 1,420 | [list](https://github.com/KokunoYumeto/OpenLogic-pa-Guru-IN/blob/main/TERMS.tsv) |
| Punjabi (Shahmukhi script) | 282 | [list](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/blob/main/TERMS.tsv) |
| Romance interlingua (constructed) | 204 | [list](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua/blob/main/TERMINOLOGY_WORKING.tsv) |
| Spanish | 81 | [list](https://github.com/KokunoYumeto/OpenLogic-es/blob/main/TERMS.tsv) |
| Tamil | 431 | [list](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/blob/main/TERMS.tsv) |
| Telugu | 2,164 | [list](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/blob/main/TERMS.tsv) |
| Turkish | 263 | [list](https://github.com/KokunoYumeto/OpenLogic-tr/blob/main/TERMS.tsv) |
| Ukrainian | 1,816 | [list](https://github.com/KokunoYumeto/OpenLogic-uk/blob/main/TERMS.tsv) |
| Urdu | 1,066 | [list](https://github.com/KokunoYumeto/OpenLogic-ur/blob/main/TERMS.tsv) |

The Dutch list exists also as a [page to read](https://github.com/KokunoYumeto/OpenLogic-nl/blob/main/WOORDENLIJST.md).

## Stacks project

From English, with the places where each word stands.

| Into | Terms | |
|---|---:|---|
| Chinese | 333 | [list](https://github.com/KokunoYumeto/stacks-zh-hans-cn/blob/main/editions/2026-12-23-c304430/TERMS.tsv) |
| French | 333 | [list](https://github.com/KokunoYumeto/stacks-fr/blob/main/editions/2026-12-23-c304430/annexes/TERMES.tsv) |
| Japanese | 333 | [list](https://github.com/KokunoYumeto/stacks-ja-jp/blob/main/editions/2026-12-23-c304430/TERMS.tsv) |
| Korean | 333 | [list](https://github.com/KokunoYumeto/stacks-ko-kr/blob/main/editions/2026-12-23-c304430/TERMS.tsv) |

## Courses in Indonesian

| Course | Terms | |
|---|---:|---|
| **All 40 courses (A00–D120): standard source-cited Indonesian mathematics glossary** | 1,738 | [glossary](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/main/glossary_id_mathematics.tsv) · [479 conflict decisions](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/main/CONFLICT_DECISIONS_479.tsv) |
| **All 40 courses (A00–D120): unified cross-book concept DAG (English–Indonesian–Chinese, 2,116 edges)** | 3,587 | [table](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/main/docs/data/unified-concepts-v1/unified_concepts_v1.tsv) · [explorer](https://kokunoyumeto.github.io/program-matematika-indonesia/backend/unified-concepts/index.html) |
| Emmy Noether, *Kumpulan Karya Matematika* (Jerman–Indonesia, 46 karya) | 384 | [glossary](https://github.com/KokunoYumeto/emmy-noether-id/blob/main/GLOSSARY_id.tsv) |
| Brenner, *Algebraische Kurven* and *Bündel, Garben und Kohomologie* | 343 | [list](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/main/00_control/TERMINOLOGY.csv) |
| Brenner, *Differentialgeometrie* | 314 | [list](https://github.com/KokunoYumeto/brenner-differentialgeometrie-id/blob/main/00_control/TERMINOLOGY.csv) |
| Brin, *Tea Time Numerical Analysis* | 593 | [list](https://github.com/KokunoYumeto/tea-time-numerical-analysis-id/blob/main/backend/translation/terms.id-ID.jsonl) |
| Erdman, *Functional Analysis and Operator Algebras* | 425 | [list](https://github.com/KokunoYumeto/functional-analysis-erdman-id/blob/main/backend/terminology.jsonl) |
| Fremlin, *Measure Theory* 1–2 | 145 | [list](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/main/00_control/TERMINOLOGY_DECISIONS.md) |
| Hefferon, *Linear Algebra* | 114 | [list](https://github.com/KokunoYumeto/hefferon-linear-algebra-id/blob/main/00_control/TERMINOLOGY.csv) |
| How to work on mathematics so that every step can be traced, a practical book | 19 | [list](https://github.com/KokunoYumeto/kerja-matematika-yang-dapat-ditelusuri-id/blob/main/controls/TERMINOLOGY.csv) |
| Judson, *Abstract Algebra: Theory and Applications* | 473 | [list](https://github.com/KokunoYumeto/abstract-algebra-theory-and-applications-id/blob/main/backend/v1/exports/csv/terms.id-ID.csv) |
| Keller and Trotter, *Applied Combinatorics* | 633 | [list](https://github.com/KokunoYumeto/applied-combinatorics-id/blob/main/terminology/TERMINOLOGY_DECISION_REVIEW_LOG.csv) |
| Lebl, *Basic Analysis*, *Notes on Diffy Qs*, *Guide to Cultivating Complex Analysis* | 798 | [list](https://github.com/KokunoYumeto/lebl-mathematics-family-id/blob/main/00_control/TERMINOLOGY.csv) |
| Lega, *Introduction to Mathematical Modeling* | 321 | [list](https://github.com/KokunoYumeto/mathematical-modeling-nonlinear-dynamics-id/blob/main/00_control/TERMINOLOGY.csv) |
| Levin, *Discrete Mathematics*, the part on graphs | 21 | [list](https://github.com/KokunoYumeto/discrete-mathematics-open-introduction-id/blob/main/backend/pilot/graph-intro/projections/csv/terms.csv) |
| *Mathematical Programming and Operations Research* 1 | 140 | [list](https://github.com/KokunoYumeto/open-optimization-or-book-id/blob/main/backend/dist/csv/terms.csv) |
| *OpenIntro Statistics* | 324 | [list](https://github.com/KokunoYumeto/statistika-berbasis-data-id/blob/main/backend/exports/views/terminology.csv) |
| OpenStax, *Prealgebra* | 95 | [list](https://github.com/KokunoYumeto/openstax-prealgebra-2e-id-ID/blob/main/TERMINOLOGY_AND_ADVERSE_LEDGER.id-ID.csv) |
| Penn State, *STAT 415: Introduction to Mathematical Statistics* | 192 | [list](https://github.com/KokunoYumeto/penn-state-stat-415-id/blob/main/00_control/TERMINOLOGY_GLOSSARY_ID_ID.csv) |
| Petrunin, *Euclidean Plane and Its Relatives* | 120 | [list](https://github.com/KokunoYumeto/bidang-euklides-dan-kerabatnya-id/blob/main/00_control/TERMINOLOGY.csv) |
| Poritz, *Yet Another Introductory Number Theory Textbook* | 216 | [list](https://github.com/KokunoYumeto/yet-another-introductory-number-theory-textbook-id/blob/main/00_control/TERMINOLOGY.md) |
| Roberts, algebraic topology | 526 | [list](https://github.com/KokunoYumeto/algebraic-topology-id/blob/main/00_control/TERMINOLOGY.csv) |
| Siegrist, *Random*, and QuantEcon: probability and stochastic processes | 249 | [list](https://github.com/KokunoYumeto/measure-theoretic-probability-stochastic-processes-id/blob/main/00_control/TERMINOLOGY.csv) |
| Siegrist, *Random*, the chapters on statistics | 42 | [list](https://github.com/KokunoYumeto/mathematical-statistics-id/blob/main/00_control/TERMINOLOGY_GLOSSARY_ID_ID.csv) |
| Wen-Wei Li, *Methods of Algebra* 1 | 690 | [list](https://github.com/KokunoYumeto/metode-aljabar-jilid-1-id/blob/main/00_control/TERMINOLOGY.id-ID.csv) |
| Wen-Wei Li, *Methods of Algebra* 2 | 511 | [list](https://github.com/KokunoYumeto/metode-aljabar-jilid-2-id/blob/main/backend/terms.csv) |
| Wen-Wei Li, *Methods of Algebra* 2, into English | 511 | [list](https://github.com/KokunoYumeto/methods-of-algebra-volume-2-en/blob/main/backend/terms.csv) |

## Open-source mathematics in Chinese

From English and French into mainland Simplified Chinese (`zh-Hans-CN`), with cited textbook and national-standard (*数学名词*) witnesses.

| Corpus | Terms | |
|---|---:|---|
| **Standard source-cited Simplified Chinese open-source mathematics glossary** (OpenStax *Prealgebra 2e*, *Algebra and Trigonometry 2e*, *Calculus Volumes 1–3*, Open Logic, Stacks, EGA) | 1,725 | [glossary](https://github.com/KokunoYumeto/openstax-foundational-stem-zh-hans-cn/blob/main/glossary_zh_open_math.tsv) · [30 conflict & review decisions](https://github.com/KokunoYumeto/openstax-foundational-stem-zh-hans-cn/blob/main/CONFLICT_DECISIONS_ZH.tsv) |
| *Éléments de géométrie algébrique* (EGA I–IV), French–English–Chinese | 115 | [glossary](https://github.com/KokunoYumeto/ega-zh-hans-cn/blob/main/GLOSSARY_zh.tsv) · [resolved open terms](https://github.com/KokunoYumeto/ega-zh-hans-cn/blob/main/TERMINOLOGY_DECISIONS_20270102.tsv) |
| al-Battānī, *Zīj*, Arabic–Chinese | 243 | [glossary](https://github.com/KokunoYumeto/al-battani/blob/main/ZH/DICTIONARY_ZH.tsv) |

## Words explained in their own language

Some words of old books have no English counterpart, and the customary ones bring in ideas that the author did not have. For these we collect what the author says elsewhere, what the books say that are being quoted, and how the commentators and dictionaries of the same tradition explain the word, in the original language and with the place.

| Language | What | Quotations | |
|---|---|---:|---|
| Arabic | the exact sciences from the 8th to the 18th century: 348 words and phrases, 74 texts | 2,328 | [arabic-exact-sciences](arabic-exact-sciences/) |
| Arabic | words of al-Khwārizmī's *Algebra* | 816 | [table](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/algebra_rosen/old_readers/old_readers_ar.tsv) |
| Arabic | words of al-Battānī's *Zīj* | 826 | [table](https://github.com/KokunoYumeto/al-battani/blob/main/EN/old_readers/old_readers_ar.tsv) |
| Arabic | words of al-Ṭūsī's *On the Cutting Figure*, with English | 33 | [table](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/tusi-cutting-figure/quotations.tsv) |
| Arabic | what al-Bīrūnī says about his own words in the *Canon of Masʿūd*, with English | 143 | [table](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/biruni-masudi-canon/his-own-words.tsv) |
| Chinese | words of the prefaces of the four classics, with English | 52 | [table](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/translation-20261224/old-readers.tsv) |
| Chinese | words of the *Introduction to Mathematical Studies*, with English | 25 | [table](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/suanxue-qimeng/quotations.tsv) |
| Chinese | words of the *Outline of the Nine Numbers*, with English | 50 | [table](https://github.com/KokunoYumeto/gusuryak/blob/main/quotations.tsv) |
| Sanskrit | words of the *Brāhmasphuṭasiddhānta*, with English | 124 | [table](https://github.com/KokunoYumeto/brahmagupta/blob/main/translation/old_readers.tsv) |
| Sanskrit | words of Nīlakaṇṭha's *Commentary on the Āryabhaṭīya*, with English | 227 | [table](https://github.com/KokunoYumeto/nilakantha/blob/main/glossary/witnesses.tsv) |
| Sanskrit | words of the *Khaṇḍakhādyaka*, with what its old commentators say | | [page](https://github.com/KokunoYumeto/brahmagupta/blob/main/khandakhadyaka/read/appendices/words.md) |

The large Arabic table contains the two of the single works.

## Pre-translation master glossaries and compact book layout

Before an old book in Sanskrit, Arabic, Chinese or Geʿez is translated, its words are looked up in a list that was made for the whole language: 1,064 entries with 1,054 passages from the old texts themselves, excerpts for eight books, and a program that sets such a list as the appendix of a book: [pre-translation](pre-translation/) · [specimen PDF](pre-translation/pre_translation_glossary_specimen.pdf).

## What the translator gets

The model that translates gets a shorter list, with notes on what it must watch: [for-the-translator](for-the-translator/). The instructions that go with them are on the page [The two prompts](../editions/method/prompts.md).

## How a glossary is made

1. **Collect.** The technical words of the book, the words it stresses, and the words in which the author speaks for himself, in the preface above all.
2. **Look up.** For every technical word a work in English that uses the English term. If there is none, the remark says that the word is ours.
3. **Look at the old translations with care.** Words for peoples, religions and institutions often came in through missionaries or colonial officials. What the word means is looked up in the text itself and in the writings of its own tradition. A word is not wrong because an older translator used it: where the text bears it out, it stays, and the one who coined it is named. [An example with the pages, for Sanskrit astronomy](https://github.com/KokunoYumeto/nilakantha/blob/main/OLDER_WORKS.md).
4. **Explain in the original language** what no English word covers (above).
5. **Send the list with every part of the text,** and read the finished translation against it. The page in the last list is one where the word stands in both texts.

A mistake, or a better word? Please open an [issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Credits and rights

Who made a glossary stands in the README of its edition. This page and the tables were put together by Claude Opus 5.6 (Anthropic) at effort max on 28 December 2026. Under the coordination of Floris Alderliefste. What is ours in these lists is dedicated to the public domain under CC0 1.0. The works that they name belong to their authors. The folder [arabic-exact-sciences](arabic-exact-sciences/) has a licence of its own, because of the digital texts that it quotes.
