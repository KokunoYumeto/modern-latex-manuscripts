# Partly hallucinated drafts

The readers in this folder are AI-produced drafts of mathematical classics from China and India, and the translations
and combined volumes made from them. They are partly hallucinated: they contain problems, commentary or verses that
the historical authors did not write, presented as if they were the original text. Do not quote or cite them as the
historical texts.

## Editions and adoption

The *Nine Chapters*, the *Ceyuan haijing* and Qin Jiushao's *Shushu jiuzhang* have editions made from the received texts, with complete English translations: 45-01 to 45-03 on the non-European shelf, and the repository [chinese-mathematical-classics](https://github.com/KokunoYumeto/chinese-mathematical-classics). Zhu Shijie's *Suanxue qimeng* has one in the same repository, made from the scan of the print of 1839. So has Yang Hui's *Xiangjie jiuzhang suanfa* since 2 January 2027: all that the print of 1842 and two volumes of the *Yongle Encyclopedia* have kept, in Chinese and English ([yang-hui](https://github.com/KokunoYumeto/chinese-mathematical-classics/tree/main/yang-hui)). al-Ṭūsī's book on the cutting figure is whole, in Arabic and English, in [arabic-mathematical-classics](https://github.com/KokunoYumeto/arabic-mathematical-classics). Use those, not the drafts.

The *Āryabhaṭīya* and the *Līlāvatī* are up for adoption: our compute is limited and we cannot say when we will return to them. Anyone is welcome to take one up. Work from a printed edition (the text on Sanskrit Wikisource is a good start for the *Āryabhaṭīya*); the drafts show the planned scope and layout, not the text. Announce a scope with the [adoption issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues/new?template=adopt.yml); the [adoption board](../../../docs/adopt.md) lists the other open projects.

## What is wrong in each file

| Files | What is not the historical text |
|---|---|
| 40-01 Chinese Original – *Nine Chapters*, vols. 1–9 | Many problem statements are genuine, but the commentary attributed to Liu Hui is largely invented; it uses modern terms such as 最大公約數, 長方體 and 圓柱體. About 16% of the text occurs in the *Sibu congkan* edition. |
| 10-01 English, 20-01 modern Chinese | Made from 40-01. |
| 40-02 Chinese Original – Li Ye, *Ceyuan haijing*, vols. 1–12 | Volume 1 and volumes 5–8 follow the *Siku quanshu* text; volumes 2–4 and 9–12 are mostly summaries written in classical style; the appendix is modern. |
| 10-02 English, 20-02 modern Chinese, 30-01 Arabic | Made from 40-02. |
| 40-05 Chinese Original – Qin Jiushao, *Shuxue jiuzhang*, fasc. 1–9 | A paraphrase in modern Chinese with invented details. In 推計土功, for example, it adds hauling distances that are not in Qin's problem and gives 1,260 丈 where Qin has 一千二十六丈 (1,026). |
| 10-03 English, 20-04 modern Chinese, 30-02 Arabic | Made from 40-05. |
| 40-08 Chinese Original – Zhu Shijie, *Suanxue qimeng*, parts 1–2 | The general principles (總括) follow the received text; of the problems only some are Zhu Shijie's. Of the eleven problems of the section 身外加法門 in the copy of Peking University the first three are in the file; the other eight are missing, and others stand in their place, some with wrong answers: 42 斤 3 兩 of silk at 240 文 the 兩 cost 162 貫, not 10 貫 175 文. |
| 10-06 English, 20-07 modern Chinese | Made from 40-08. |
| 40-07 Chinese Original – Yang Hui, *Xiangjie jiuzhang suanfa*, parts 1–3 (on the shelf itself, one folder up) | Not a transcription. Problems of the *Nine Chapters*, on which Yang Hui comments, are altered or replaced. In the problem of the hound and the hare (chapter 6, problem 14) the received text has the hound run 250 步 and fall 30 short; the file has 150 and 10, and its own method ends at “84 3/3” 步 instead of the answer it states, 107 1/7. |
| 10-05 English, 20-06 modern Chinese, 30-03 Arabic (on the shelf itself) | Made from 40-07. |
| 50-01 Indian Original – Āryabhaṭa, *Āryabhaṭīya* | The *Daśagītikā* verses are not Āryabhaṭa's: they give the numbers of planetary revolutions in Sanskrit number words, where his text uses his syllabic numerals (verse 1.3: युगरविभगणास् ख्युघृ … गुरु ख्रिच्युभ …). |
| 10-07 English | Made from 50-01. |
| 50-03 Indian Original – Bhāskara II, *Līlāvatī* | A 16-page introduction with selected problems and a vocabulary, not the text. |
| 10-09 English | Made from 50-03. |
| 60-03 Islamic Original – al-Ṭūsī, *Shakl al-Qatta* (on the shelf itself) | Not the original. It is a digest in English with parts of the French of 1891 and a few passages in Arabic, and these are not al-Ṭūsī's words. The preface is a different text from his. Another passage says that some later scholars call the figure the pentagonal one, because it has five sides; there is nothing of the kind in his book. |
| 10-13 English – al-Ṭūsī (on the shelf itself) | The same digest with the same Arabic passages: 22 pages, where his Arabic fills 156 in the edition of 1891. |
| 01–05 Combined volumes; pages 60–75 of 06 (on the shelf itself) | Contain the drafts above. |

The comparisons were made with the *Sibu congkan* and *Siku quanshu* texts on Chinese Wikisource and with the
*Āryabhaṭīya* on Sanskrit Wikisource.

The entries on Zhu Shijie and Yang Hui were added on 27 December 2026, after a comparison with the scan of the
*Suanxue qimeng* in Peking University and with the *Nine Chapters*, those on al-Ṭūsī on 28 December 2026, after
a comparison with the edition of Constantinople, 1891 (Claude Opus 5.6 at effort max).

The other AI-produced readers in `reader-pdfs/non-european/` (the *Fenlei shishu* and geometry readers, *Sunzi suanjing*,
*Bījagaṇita*, and the al-Kāshī and Khayyām readers, and the reference selections) have not been compared with
printed sources. Brahmagupta and al-Khwārizmī have new editions from the printed texts:
[brahmagupta](https://github.com/KokunoYumeto/brahmagupta), [al-khwarizmi-public](https://github.com/KokunoYumeto/al-khwarizmi-public). *Sunzi suanjing* follows the
received text for the most part, with modern explanations added. The transcriptions of Rosen (1831), Ruska (1917) and
Smith and Karpinski (1911) follow their printings.
