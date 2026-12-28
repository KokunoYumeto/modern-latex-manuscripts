# The two prompts

Since 24 December 2026 we translate with two prompts. Which one is taken depends on the book. This page says what stands in them, where they are in full, which books were translated with them, and how the glossary is made that goes with the second.

| | For | The text, with <<marks>> for what changes from book to book | A complete example |
|---|---|---|---|
| **1** | Mathematical books, whatever the language, in which most of the text is mathematics | [instructions_paragraphs.txt](tools/instructions_paragraphs.txt) with [voice.txt](tools/voice.txt) | [for passages of al-Khwārizmī](translation_general_example.txt) |
| **2** | Old works of other traditions, whose words have been loaded with other people's ideas in earlier translations, and passages in which the author talks: prefaces, quarrels, stories | [prompt_old_works.txt](prompt_old_works.txt) | [for the *Nine Chapters*](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/translation-20261224/spoken-voice/request.txt) |

## The first: the author's voice

A general text about the voice says: listen first, imagine the author speaking today, keep what the author chose and turn into good English what the language of the time made everybody write. Two sentences decide the rest: "Keep the original imagery. Be exactly as formal as the author intended to sound: if the English sounds more formal than the author would have sounded to their audience then, it is too formal; if it sounds less formal, it is not formal enough." We compared five versions on [the same passages](prompts_compared.md) and chose the one with these two sentences.

A page about how this particular author talks, which we used to send along ([authors](authors/)), is no longer part of it: with such a page the translation talked more than the author does. The three instructions of 23 December, [from German](translation_from_german.txt), [from French](translation_from_french.txt) and [from Italian](translation_from_italian.txt), are the older form.

## The second: somebody is talking

It is much shorter. In its first paragraph the translator learns that in every passage somebody is talking, to people who know what the talk is about, and is asked to read until it is clear what is going on and then to say it in English in one go. The second paragraph says why this is needed: "a lot of translations of these old works have a strange history behind them". Then follow the book, a glossary, two examples without any explanation, and rules on exactness that are as strict as in the first prompt.

**The glossary is in the language of the original.** That made the difference. In the first sentence of Liu Hui's preface to the *Nine Chapters* stands 神明之德, and the customary English is "the powers of the spirits". We asked for this and other passages in many ways: more respect, more care with connotations, a question for the exact meaning. Told only in general, the translator (here Claude Opus 5.6 at effort medium) wrote "spirits" or "the divine" in 14 of 15 runs. When it saw beside the word what old readers say about it, in Chinese, it did not, in 4 of 4 runs. A list of forbidden English words also removes the wrong word, but then the translator writes around it everywhere, also where the text does speak of ghosts. The same quotations showed us a mistake in our own published English: 昆崙旁薄 in Qin Jiushao is no mountain but a phrase from Yang Xiong's *Supreme Mystery* for what is still whole. These were small trials, one or two runs each, on four to nine passages, and we judged them ourselves.

How such a glossary is made:

1. List the words in which the author speaks for himself, and everything that may be quoted from older books.
2. For each word look up, in this order: what the author says about it elsewhere; the book from which the phrase comes; the commentators of that book; the old dictionaries.
3. Copy the sentence in the original language, with author, book and place. No English.
4. Technical words get one English word, the same everywhere, and beside it a sentence of the author that shows what it means.
5. Afterwards somebody reads the English beside the original with three questions: Does it carry what the first readers heard? Is the meaning exact, and settled by the author's own use of the word? Does it read plainly today?

Examples: [Chinese](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/translation-20261224/old-readers.tsv) (47 quotations), [Sanskrit](https://github.com/KokunoYumeto/brahmagupta/blob/main/khandakhadyaka/read/appendices/words.md), [Arabic](../../glossaries/arabic-exact-sciences/) (2,328 quotations). For the Arabic one Gemini 4 Carbon worked out a [procedure in five steps](../../glossaries/arabic-exact-sciences/method.md), which also sorts the uses of a word by the sentence patterns in which it stands.

## Which books were translated with which

Each link leads to the request as it was sent, with the glossary of the book.

**The first prompt**

| Book | |
|---|---|
| al-Battānī, *Zīj* | [request](https://github.com/KokunoYumeto/al-battani/blob/main/EN/voice/instructions_chapters.txt) |
| al-Khwārizmī | [*Algebra*, from Arabic](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_algebra_arabic.txt) · [*Algebra*, from Latin](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_algebra_latin.txt) · [*Arithmetic*](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_arithmetic_latin.txt) · [Ruska’s study](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_ruska_german.txt) · [Suter’s commentary](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_suter_german.txt) · [astronomical tables](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/voice/instructions_tables_latin.txt) |
| Bianchi, *Lezioni di geometria differenziale* III | [request](https://github.com/KokunoYumeto/bianchi-lezioni/blob/main/geometria-differenziale/translation/english_2026-12-24/INSTRUCTIONS.txt) |
| Enriques | [request](https://github.com/KokunoYumeto/enriques-superficie-algebriche/blob/main/how_it_was_made.yaml) |
| Frobenius | [request](../frobenius/how_it_was_made.yaml) |
| Gauss | [request](https://github.com/KokunoYumeto/gauss-collected-works/blob/main/reading-editions/new-english/instructions.txt) |
| Gordan; Clebsch and Gordan | [Clebsch and Gordan](https://github.com/KokunoYumeto/paul-gordan/blob/main/abelsche-functionen/translation/english_2026-12-24/INSTRUCTIONS.txt) · [short works, German](https://github.com/KokunoYumeto/paul-gordan/blob/main/short-works/translation/english_2026-12-24/INSTRUCTIONS_German.txt) · [short works, Latin](https://github.com/KokunoYumeto/paul-gordan/blob/main/short-works/translation/english_2026-12-24/INSTRUCTIONS_Latin.txt) · [*Invariantentheorie* I](https://github.com/KokunoYumeto/paul-gordan/blob/main/vorlesungen/translation/english_2026-12-24/INSTRUCTIONS.txt) · [*Invariantentheorie* II](https://github.com/KokunoYumeto/paul-gordan/blob/main/vorlesungen/translation/english_2026-12-24/INSTRUCTIONS_Volume_II.txt) |
| Kneser | [request](https://github.com/KokunoYumeto/kneser-lehrbuch-der-variationsrechnung/blob/main/translation/english_2026-12-24/INSTRUCTIONS.txt) |
| Kronecker | [request](../kronecker/how_it_was_made.yaml) |
| Li Ye | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/ceyuan-haijing/translation-20261224/instruction.txt) |
| Lie and Engel | [volume II](https://github.com/KokunoYumeto/lie-engel-transformationsgruppen/blob/main/volume-2/how_it_was_made.yaml) · [volume III](https://github.com/KokunoYumeto/lie-engel-transformationsgruppen/blob/main/volume-3/how_it_was_made.yaml) |
| Master Sun | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/sunzi-suanjing/translation-20261224/instruction.txt) |
| The *Nine Chapters* | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/translation-20261224/instruction.txt) |
| Picard | [request](../picard/how_it_was_made.yaml) |
| Poincaré | [request](https://github.com/KokunoYumeto/poincare-oeuvres-tome-1/blob/main/how_it_was_made.yaml) |
| Qin Jiushao | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/shushu-jiuzhang/translation-20261224/instruction.txt) |
| Seki | [request](../seki/how_it_was_made.yaml) |
| Weber | [request](https://github.com/KokunoYumeto/weber-lehrbuch-der-algebra/blob/main/reader_german_english/how_it_was_made.yaml) |

**The second prompt**

| Book | |
|---|---|
| al-Ṭūsī, *On the Cutting Figure* | [request](https://github.com/KokunoYumeto/arabic-mathematical-classics/blob/main/tusi-cutting-figure/translation-20261228/instruction.txt) |
| Brahmagupta, *Khaṇḍakhādyaka* | [request](https://github.com/KokunoYumeto/brahmagupta/blob/main/khandakhadyaka/method/request.md) |
| Li Ye | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/ceyuan-haijing/translation-20261224/spoken-voice/request.txt) |
| Master Sun | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/sunzi-suanjing/translation-20261224/spoken-voice/request.txt) |
| The *Nine Chapters* | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/jiuzhang-suanshu/translation-20261224/spoken-voice/request.txt) |
| Qin Jiushao | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/shushu-jiuzhang/translation-20261224/spoken-voice/request.txt) |
| Zhu Shijie, *Introduction to Mathematical Studies* | [request](https://github.com/KokunoYumeto/chinese-mathematical-classics/blob/main/suanxue-qimeng/translation-20261228/instruction.txt) |

The four Chinese classics were first translated with the first prompt and then, on the same evening, once more with the second; the printed English follows the second translation. In the accounts of an edition (the files `how_it_was_made.yaml`) the request stands under `instructions` and `rules_of_translation`. 

**Before the two sentences came in,** on 22 to 24 December, these works went out with the older form of the first prompt and a [page about the author](authors/): Abel, Bianchi's *Gruppi continui*, Cantor, Dedekind, the second volume of Dirichlet, Eisenstein, Galois, Hausdorff, Hecke, Klein and Fricke, Landau, Minkowski and Emmy Noether. Of Hensel, Hermite, Lindelöf, Riemann, Schottky and Weierstrass the running text was translated in that way and the remaining paragraphs with the first prompt. The first volume of Dirichlet had the first prompt, and pages about the persons who speak in it.

## More

[What we tried](what_we_tried.md) · [How to do this with a book, and a language, of your own](do_it_yourself.md) · [All glossaries](../../glossaries/) · [How we transcribe and translate](../METHOD.md)

The prompts were worked out on 23 and 24 December 2026 by Floris Alderliefste, whose idea it was that one should hear the author speaking today and who gave the instruction in the second paragraph of the second prompt, and by Claude Opus 5.6 (Anthropic) at effort max, which also wrote this page. Dedicated to the public domain under CC0 1.0.
