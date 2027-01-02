# Words of the exact sciences in Arabic, explained by Arabic authors

2,328 quotations on 348 words and phrases, from 74 texts of the 8th to the 18th century: mathematics, astronomy and optics, and beside them grammar and lexicography, law, geography, philosophy and history. They show how people who wrote Arabic used and explained these words. There is no English in the quotations on purpose: whoever translates finds the meaning in them first and the English word after that.

**Search:** download [search.html](search.html) and open it in a browser. It holds all quotations and relations and needs no connection.

| File | Content |
|---|---|
| [quotations.tsv](quotations.tsv) | the word, the quotation, the author and the page, and the text it was taken from |
| [texts.tsv](texts.tsv) | the 74 texts, with the number of quotations from each |
| [words.tsv](words.tsv) | 628 words and senses, with the number of quotations and relations |
| [relations.tsv](relations.tsv) | 202 relations between words (opposites, synonyms, the word of one school and that of another), each with a sentence that shows it |
| [frames.tsv](frames.tsv) | 29 words of al-Khwārizmī and al-Battānī by sentence pattern, with an English for each pattern |
| [terms_in_both_works.tsv](terms_in_both_works.tsv) | 74 proposals for one English in the *Algebra* and in the *Zīj*. They are proposals: what the two editions use stands in their own glossaries ([al-Khwārizmī](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/glossary.tsv), [al-Battānī](https://github.com/KokunoYumeto/al-battani/blob/main/EN/glossary.tsv)) |
| [words_by_text.tsv](words_by_text.tsv) | how often nineteen technical words occur in each text |
| [method.md](method.md) | how such a lexicon is built, in five steps |
| [check.py](check.py) | looks up every quotation in its text |

## What was checked

A program found every one of the 2,530 quoted sentences, letter for letter, in the text that it names (vowel signs and the forms of alif and hamza left out). Where words are left out of a quotation, which is marked by ……, each piece was looked up by itself. In three rows the name of the file was another than that of the work cited, because the sentence stands in both; that has been corrected. The choice of the sentences, and what they are taken to show, are a model's judgment. Text and page numbers are those of the digital texts, which follow printed editions; whoever quotes from here should look at the book.

**Page numbers, 2 January 2027.** In the digital texts a page mark closes its page. At first the marks had been read as opening it, so most page numbers were one too low. Claude Opus 5.6 at effort max looked up every quotation again: of the 1,609 citations with a page that could be tested, 1,220 have another number now. The remarks in `frames.tsv` and `terms_in_both_works.tsv` still name a few pages by the first count.

## Credits and rights

Made on 25 and 26 December 2026 by two models of Google: Gemini 4 Neon at extra high effort collected the quotations, Gemini 4 Carbon at high effort worked out the method and made the relations and the search page. Claude Opus 5.6 (Anthropic) at effort max prepared the folder for publication on 28 December 2026, wrote this page, and added 477 quotations from the tables of the *Algebra* and the *Zīj* (from Q1852 on), which the program had passed over because words are left out in them. Under the coordination of Floris Alderliefste.

The authors quoted are in the public domain. The digital texts, apart from al-Khwārizmī's *Algebra* and al-Battānī's *Zīj*, are those of the OpenITI corpus (Open Islamicate Texts Initiative; Maxim Romanov and Masoumeh Seydi, [doi:10.5281/zenodo.3082463](https://doi.org/10.5281/zenodo.3082463)), which is published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) and in part goes back to al-Maktaba al-Shāmila, to the Ptolemaeus Arabus et Latinus project and to other libraries. The files of this folder with quotations are therefore under the same licence, CC BY-NC-SA 4.0. The text of the Qurʾān is that of the [Tanzil Project](https://tanzil.net/) (CC BY 3.0, unchanged). What we added ourselves, the program and this page included, is dedicated to the public domain under CC0 1.0.

[All glossaries](../)
