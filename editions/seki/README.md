# Seki Takakazu 關孝和, *Hatsubi sanpō* 發微算法 (1674)

*Mathematical Methods for Revealing the Subtle*, the only book that Seki published himself, in the original kanbun and in English. [日本語の説明](#日本語)

**Reader, 31 December 2026:** [PDF](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf) (68 pages) · [LaTeX source](reader/source/)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Seki_Hatsubi_Sanpo_1674_Kanbun_and_English.epub) (EPUB, 0.4 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Seki_Hatsubi_Sanpo_1674_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

- **What the book is about.** In 1671 Sawaguchi Kazuyuki closed his *Kokon sanpōki* with fifteen problems that he left to others. They are about circles, squares, cubes and right triangles, about a triangle in a square, the six lengths of a quadrilateral, and two loans at compound interest. Seki answers all of them. For each he sets up one unknown, names the quantities that he forms from it, and arrives at a single equation. The degrees go from 6 to 1458. He gives the procedures without the derivations, which his pupil Takebe Katahiro explained in 1685.
- **Where to begin.** With [problem 1](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf#page=26), three circles in a circle. The appendix explains [how a procedure is written](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf#page=56), with problem 2 written out in today’s notation, and has a [table of the fifteen problems](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf#page=58) with their answers.
- **The original text** follows the first printing, in the copy of the Japan Academy. It keeps the forms of the signs and the misprints. A small circle marks a misprint and leads to a list with the right reading; the English has the right reading at once. Left out are the reading marks between the columns, the titles at the fold of the leaves and the marks of owners.
- **Finding your way.** The numbers in the margin count the leaves of the print and lead to the same leaf in the other language. The words at the top of a page lead to the same problem, and the circle ○ before a step leads to the same step.
- **The appendix** has a glossary of 59 terms with works in English that use them, a page on the notation, the problems in today’s notation, the two misprints and four remarks, the old books from which words of the preface come, the translation of 1914 by Smith and Mikami beside ours, the sources and the credits.

To set the reader, run pdfLaTeX on `main.tex` in the source folder until the references settle. No Japanese font is needed; the signs are drawn from `glyphs.tex`.

Some of the lists are also here as tables: [glossary](glossary.tsv), [misprints](proofreading/misprints.tsv), [remarks](proofreading/remarks.tsv). The folder [calculation](calculation/) has the programs that carry out the procedures, with the two texts by paragraph from which they read.

## Contents

| | First words of the question | | Leaf of the print |
|---|---|---|---|
|  | 發微算法序 | Title and preface | 1r |
|  | 目録 | Seki’s own contents | 1v |
| | **平圓解空門** | **Voids in a circle** | |
| 1 | 今有平圓內如圖平圓空三箇 | Three circles in a circle | 2r |
| | **平立重積門** | **Squares and cubes** | |
| 2 | 今有大立方小平方各一 | A cube and a square | 2v |
| 3 | 今有甲乙丙丁平方各一 | Four squares and their cube roots | 3v |
| 4 | 今有甲乙丙立方各一 | Three cubes and three different roots | 5v |
| 5 | 今有甲乙丙丁戊立方各一 | Five cubes in equal steps | 7v |
| | **鈎股積分門** | **The right triangle** | |
| 6 | 今有鈎股弦只云鈎再自乘得數 | Right triangle: sums of cubes | 8r |
| 7 | 今有鈎股弦只云弦爲實開平方 | Right triangle: four roots | 9r |
| 8 | 今有鈎股弦只云列鈎股弦三和 | Right triangle: its sides and its area | 10r |
| 9 | 今有鈎股弦內如圖平圓空 | Right triangle with a circle | 10v |
| 10 | 今有鈎股弦內如圖平方空 | Right triangle with a square | 11v |
| 11 | 今有鈎股弦內如圖隔中鈎 | Right triangle with a circle and a square | 12r |
| | **平形斜積門** | **Oblique sides in plane figures** | |
| 12 | 今有三斜內如圖甲乙丙斜 | Triangle with a point inside | 13r |
| 13 | 今有平方內如圖三斜 | Triangle in a square | 15v |
| 14 | 今有兩平錐 | Six lengths in a quadrilateral | 19v |
| | **分子齊同門** | **Making the numerators agree** | |
| 15 | 今有銀七貫目 | Two loans at compound interest | 20r |
| |  | **The end of the book** | |
|  | 右所述一十有五術 | Looking back, postscript, imprint | 21r |

Seki gives the problems no titles. The English titles are ours.

## How it was made

AI-transcribed, AI-translated and AI-edited, on 27 and 28 December 2026. On 29 December the English was read beside the earlier translations of parts of the book and changed in 146 places. On 31 December two terms got the English that they have in our [editions of the Chinese books](https://github.com/KokunoYumeto/chinese-mathematical-classics): 位 is *place*, 開方式 *expression for root extraction*.

- **Kanbun text.** ChatGPT made a first transcription as far as problem 13 in June 2026; the model was not recorded. OpenAI GPT-6.2 Sol at reasoning effort max corrected and completed it from the photographs on 27 December 2026, in seven parts. Claude Opus 5.5 at effort high read it beside the photographs, column by column, in three separate runs. A program had put 44 errors into the text that it read, and it found 43. Claude Opus 5.6 at effort high looked at doubtful signs on enlarged photographs. 126 signs were corrected, most of them other forms of the same sign: the edition keeps the forms of the print, such as 筭 beside 算. A few errors may remain.
- **English.** GPT-6.2 Sol at reasoning effort max translated the whole book anew in the same seven runs. The cost was not recorded.
- **The author’s voice.** The translator was told to imagine the author speaking today: the same person, with the same temper and pace, in an English that a reader takes in at the first reading. The author’s images stay, the English is as formal as the author meant to sound, and nothing is added. The instructions name what makes a translation dead.
- **The check of the English.** Claude Opus 5.5 at effort high read the English beside the kanbun, paragraph by paragraph, and Claude Opus 5.6 at effort max read it once more. Changes of meaning had been put in for both readings, 5 and 24, and all were found. The words of the preface that come from the Chinese classics were looked up there; the appendix prints the old sentences. On 29 December 2026 Claude Opus 5.6 at effort max laid the older English translations of parts of the book beside ours and changed 146 places after them; the products of the lists, the leaf marks and the steps of the two languages were then compared by program once more. On 31 December 2026 two terms got the English of our Chinese books by program, 位 (place) in 556 places and 開方式 with 開之 (expression for root extraction, extract the root) in 30, and the same comparisons were made once more.
- **The calculation.** A program read the 256 products of the lists out of the kanbun and out of the English, and they agree. The other steps were entered by hand, following the text, and the procedures were carried out with exact polynomials, except that of problem 14, of which the book has only a sketch. In problem 5 the print adds a term that has to be subtracted, and in problem 15 seven signs are missing. Takebe has the right words in both places. The equation of problem 7, of degree 52, belongs to a condition other than the one in the question; the question leads to the degree 36, and a later state of the print has this. The answers to all fifteen problems were calculated from their conditions. No mathematician has checked these results.
- **Figures.** GPT-6.2 Sol drew the 14 figures anew after the print. In problems 9 and 11 they stand at the head of the problem, not after the question.
- **What we tried, and what changed.** The instructions had “copies” for 段, the number of times that a product is taken, and “method of inversion” for 飜法. In long lists the first read badly, and to a mathematician the second says something else. They became “times”, in about three hundred places, and “reversal method”. For some expressions, such as 就分, the literature has more than one explanation, or none; the glossary says so. For problem 14 we first took the answers from the literature. Our own calculation showed that three of the six lengths given there belong to another value of one condition. What we tried in all our books stands in how_it_was_made.yaml.
- **Assembly.** OpenAI GPT-6.3 Astra at reasoning effort max (Codex) prepared the parts and put them together. Claude Opus 5.5 at effort max changed headings and single words of the English and wrote two of the footnotes. Claude Opus 5.6 at effort max made the other corrections and the calculations, wrote the glossary and the other pages of the appendix, and set the reader. This was done on 27 and 28 December 2026.

The steps with models and settings, and all instructions in full, are in [how_it_was_made.yaml](how_it_was_made.yaml). The method is described in [METHOD.md](../METHOD.md).

The original: [copy of the Japan Academy](https://doi.org/10.20730/100318900), Kokusho Database, National Institute of Japanese Literature. For doubtful places: Takebe’s commentary, [impression of 1795 at Tōhoku University Library](https://touda.tohoku.ac.jp/collection/iiif/metadata/10020000010285/manifest.json).

The review covers the wording, the procedures and the navigation. No mathematician has checked the results of the calculation. Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues).

## Other translations

- We found no complete English translation. David Eugene Smith and Yoshio Mikami translated problem 1 with its procedure and gave problems 12 and 14 in modern notation ([*A History of Japanese Mathematics*](https://archive.org/details/historyofjapanes00smitiala/page/96/mode/2up), 1914, pp. 96–101).
- A passage of the preface is in Annick Horiuchi, *Japanese Mathematics in the Edo Period (1600–1868)*, translated from the French by Silke Wimmer-Zagier (Basel: Birkhäuser, 2010), p. 140. Silke Wimmer-Zagier and Don Zagier translate the question of problem 4 and discuss Seki’s procedure ([*Some questions and observations around the mathematics of Seki Takakazu*](https://people.mpim-bonn.mpg.de/zagier/files/seki/fulltext.pdf), 2013).
- These passages were read beside ours on 29 December 2026, and our wording was changed where theirs was better. The glossary gives other words of theirs beside ours.
- In modern Japanese: 小川束, 関孝和「発微算法」現代語訳と解説 (1994), and the [collected works of 2023](https://ndlsearch.ndl.go.jp/books/R100000002-I033080751).
- Problem 14 with 60.8 in place of 60.08 was solved by 木村欣司, 平野照比古 and 横山和弘 ([関孝和の問題を解く](https://www.jssac.org/Editor/Suushiki/V11/No3/V11N3,4_105.pdf), 2005); our table has the same six lengths. The appendix names the other studies of the book that we found.

## Rights

Seki died in 1708, and his book is in the public domain. The English passages by David Eugene Smith (died 1944) and Yoshio Mikami (died 1950) appeared in Chicago in 1914 and are in the public domain in the United States. For works first printed outside the European Union by authors from outside it, the member states apply the term of the country of origin (Spain: Intellectual Property Act, article 199.4), so that these passages are in the public domain there too. The project dedicates its rights in the AI-produced transcription, translation, drawings, editing and typesetting to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The outlines of the Chinese and Japanese signs in `glyphs.tex` come from the font Noto Serif CJK and stay under the SIL Open Font License 1.1, whose text stands at the head of that file. The works cited in the glossary and in the notes keep their own terms. The edition is published for educational, non-profit purposes. If you hold rights in a part of it and object to its publication here, please open an issue and we will take that part down.

## 日本語

關孝和『發微算法』の全文を、原文の漢文と英訳で収めた読本である。關が自ら刊行した唯一の書物で、沢口一之が『古今算法記』（1671年）の巻末に残した十五問に答えている。序の日付、延宝二年十二月十四日は1675年1月9日にあたるが、刊年は普通1674年とされる。

**読本：** [PDF](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf)（68頁）・[LaTeXの原稿](reader/source/)

- **本文**は初版、日本学士院所蔵本（国文学研究資料館、[国書データベース 100318900](https://doi.org/10.20730/100318900)）による。漢字は原本の字体に近いものを用い、誤刻もそのまま残して小さな白丸で示した。返り点、送り仮名、柱刻、蔵書印は省いた。
- **英訳**は全文の新しい訳である。漢文と英訳は、頁の上の語、欄外の丁数、術の各段の○で互いに行き来できる。
- **付録**は英文で、用語集、術の書き方の説明、十五問を今の記号で書いた表と答え、誤刻と注記、序の言葉の典拠、スミスと三上義夫の英訳（1914年）との対照、底本と作成の記録がある。漢文の部の終わりに、日本語の「[凡例と注記](reader/Seki_Hatsubi_sanpo_1674_Kanbun_English_Reader.pdf#page=24)」がある。
- **計算。** 概略だけが書かれた第十四問を除いて、すべての術を計算し直した。第五問と第十五問には誤刻があり、どちらも建部賢弘『發微算法演段諺解』（1685年）に正しい形がある。第七問の「五十一乘方」の式は問の条件に合わず、条件からは三十五乘方の式が出る。使ったプログラムは [calculation](calculation/) にある。
- **作成。** 翻刻、英訳、作図、校正、計算、組版はAIによる。使ったモデルとその分担は、読本の表紙と付録、[how_it_was_made.yaml](how_it_was_made.yaml) に記した。数学者による点検は受けていない。
- **権利。** 原本の著作権は消滅している。この版で加えたものは [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.ja) により自由に使える。`glyphs.tex` の字形は Noto Serif CJK によるもので、SIL Open Font License 1.1 に従う。
- 誤りに気づかれた方は、[Issues](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues) で知らせていただきたい。
