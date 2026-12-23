# What we tried, what worked, what did not

Before we spent money on a whole book we made short tests, and some things we learned only on the way. This page goes with every edition we publish, so that you need not make the same tests again. All of it is from December 2026; the prices are those of the batch interfaces. How we work now is described in [METHOD.md](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/METHOD.md).

## Why we do this

Much of the best mathematics of the nineteenth and early twentieth centuries exists in one language only, in scans that cannot be searched. A mathematician who does not read German, French or Italian cannot read it. A good translation of a whole book has become cheap: a few dollars and an evening. So we make them, give them away, and say how it is done, in the hope that others do the same for the books and the languages they care about.

## Reading the scan

| We tried | What happened | What we do now |
|---|---|---|
| One reading by a strong model at a high setting, every page in two enlarged halves | A good text for 6 to 10 cents a page. Nothing shows where it is wrong. | Two cheaper readers, and a look at every place where they differ: 3 cents a page. |
| The same thirteen difficult pages in six settings ($2.16) | Claude Opus 5.6 read the same thing at low, medium and high effort, with one picture a page or with two: at most one small difference on the thirteen pages. Claude Haiku 5.5 at high effort differed at a dozen places, for a tenth of the price. | Opus at low effort reads first, Haiku second. |
| A model that sees only an enlarged strip decides the differences | Nearly always right. In Landau's book it took a speck for a sign, or one Greek letter for another, three times, and we followed it. | What it says is looked at on the whole page, and in a second copy of the book where a dot or a thin stroke decides. |
| Asking about a few examples of a difference that comes up often | In a paper by Frobenius a worn 0 had been read as 1 in 39 places. The answers were right, but nobody carried them over to the other places. | If one place of a group goes against the first reading, all of them are looked at. |
| Trusting two readers who agree | Both miss a sign that has lost a stroke in the print, such as ≤ that looks like <. | A program picks out these signs by their shape, and we look at them. |
| Trusting a typed text that volunteers had proofread | Maxwell's *Treatise* and Gibbs's papers at Wikisource looked finished, but pages marked as proofread still differed from the print in two to four places, mostly in formulas, indices and tables. | Every page is read beside the print by Claude Sonnet 5.6 at medium effort, with errors planted in the text: it found 1,160 of 1,163. Then the formulas are read for what they say, which brings out the misprints of the print itself. |
| Grok 4.7 as a reader of pages | At high effort 26 to 28 cents and eight minutes a page; at low effort 8 cents, with small slips. | We do not use it for pages. It was the judge in the tests below. |
| Looking for italics and spaced words by eye | In our German text of Emmy Noether's papers about two hundred stressed words and phrases had lost their stress, although every page had been looked at. | A program measures the slant and the spacing of every printed word and lists what the text does not mark ([tools/typeface.py](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/editions/method/tools)). It needs less than a minute for a book. |
| The same program on a book that stresses by spacing alone | In Minkowski's *Geometrie der Zahlen* the gaps inside short words without tall letters gave many false alarms, and spaced words were hidden among them. | A second program learns the width of every letter from the plain words and compares each word with its letters ([tools/wordwidth.py](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/editions/method/tools)). Spaced words are four to seven pixels a gap too wide, plain ones less than one. It found 25 stressed words that two readings had not marked. |

## Translating

| We tried | What happened | What we do now |
|---|---|---|
| The model writes the whole LaTeX again, formulas included | Two to five times the price (partly because the parts were small), and now and then an index had changed without a word. | A program takes the displayed formulas out and puts them back. The model reads them and returns only the words. |
| Short parts | At its highest setting GPT-6.2 Sol thinks 30,000 to 57,000 tokens about a request, almost whatever its length. A thousand words of prose cost 30 cents in parts of 1,900 words, 7 to 10 cents in parts of 4,000, and 4 to 4.5 cents in parts of 7,000. | Parts of about 7,000 words, or 50 to 60 printed pages. |
| A stronger model, GPT-6.3 Astra | Five times the price. In a blind comparison of the 53 passages that differed most it came out about even. | GPT-6.2 Sol. |
| Cutting the text at every displayed formula | Cheap and safe, but it cuts an author's sentences to pieces. | Whole paragraphs, with a mark for each displayed formula. |
| Asking for the author's voice in general words | A long text about the voice made the authors sound more alike. Without names, a judging model recognized the author in 90 percent of the passages; in the originals it was 99. | The text about the voice, and a page about how this author talks, made from the original. With it the judge was right in 99 percent. |
| Translation by Claude Opus 5.6 | The closest to the words of the original. Read alone it mostly sounded like a translation, and it never came first in thirty comparisons. | Claude makes the page about the author, checks the meaning and sets the book. |
| Translating a book anew that already had an accurate English version | The gain is in the passages where somebody talks or explains. Between chains of formulas there is little to gain. | Paragraphs with running text are translated again. |
| Leaving out the paragraphs with few words between the formulas | In Emmy Noether's papers the old stiff English was left standing in 292 paragraphs, side by side with the new. A second batch for them cost 76 cents. | Every paragraph with four words or more goes along. The short rest is searched for stiff phrases: "is put", "there results", "it is to be remarked that". |

## Checking

| We tried | What happened | What we do now |
|---|---|---|
| Comparing the formulas by program | All formulas were right, and still a section number, a stressed word, small capitals or a cited title had gone. | The program compares commands, numbers, notes, page marks and stress as well, paragraph by paragraph. |
| A second model reads the English beside the original | We plant wrong meanings in its copy, so that we know how much it finds: 27 of 28 in Landau, 40 of 42 in Riemann, 42 of 42 in Noether. Low, medium and high effort found the same. | Every paragraph is read this way. |
| Letting that reader improve the English | The text became more exact and harder to read. | A correction has to read at least as easily as what it replaces. |
| Taking the stress off the names of persons by a rule | The rule was made for Landau's *Handbuch*, where nearly every spaced capital is a name. In Minkowski's *Geometrie der Zahlen* it took about 200 stressed terms (boundary, interior, volume) for persons and set them plain, in the German and in the English alike, so that comparing the two showed nothing. | The names are listed for each book, and every build prints the words it took for names. |
| Comparing two builds of a book by their text | A picture that had been cut off did not show. | The pages are compared as pictures too. |
| Putting new paragraphs into an older translation | The older English had moved a conclusion out of a displayed formula, or a condition into one. So about ten clauses were lost or stood twice. Three small pieces that belonged to no paragraph had gone as well, among them a footnote. Six readers had read every paragraph and not noticed. | After the text is put back, programs compare all formulas, numbers, notes and headings with the original and list what has no partner ([tools](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/editions/method/tools)). |
| Reading the source instead of the page | In the same book fifty commas and full stops stood behind their displayed formulas. In the LaTeX they looked right. | We look at some fifty printed pages of every book. |
| Calling an edition complete because every chapter has its translation | In al-Battānī's *Zīj* 690 small notes, printed under the tables of places and stars, stood in English only as a few words in the tables, while the description said that everything was translated. A moderator at Hexagon noticed it. | A program compares original and translation page by page and note by note. Every page that is much shorter in English is looked at before we call an edition complete. |
| One English word where the original has two | Landau defines a *Polynom* as a *ganze rationale Funktion* with rational coefficients. The translation had “polynomial” for both, so his first definition ran in a circle. The reading beside the original did not notice, because every single sentence was right. | The definitions of a book are read once more by themselves, as a reader meets them. Landau's now has the older “rational integral function”. |
| Links set by a program at every “(5)” and “Theorem 12” | Most were right. Some led to the formula of the same number in another section, and references inside italic statements were missed. | Two lists are made and read: every link beside the first words of the place it leads to, and every reference that has no link. |
| Having a finished transcription checked by a third reader | The reader finds nothing, and nobody knows how hard it looked. | A program first spoils the text. In Dedekind's writings on ideals it put two errors on each of 72 pages drawn at random. The third reader found all 144 of them, and no mistake of ours. |
| Writing notes on what became of an author's questions, from what the model knew | For Dedekind one proof was placed in the wrong paper, and seven later results were missing. The remarks of Emmy Noether and Øystein Ore in his collected works had them. | The notes of earlier editors are read first and credited. Then every reference is looked up. |
| Listing a misprint from one scan | Of the first 68 for Landau four were specks, or type that had broken in one copy. | A misprint that hangs on a dot or a missing stroke is looked up in a second copy. |

## What we do not know

- The judge of the voice was a model, and the tests were small. Whether a translation is good to read is for its readers to say, and we should like to hear from them.
- We have made the tests for English only. For another language the page about the author and the list of what makes a translation sound dead have to be made afresh.
- A mistake that both readers of a scan make in the same way is not found, unless it is one of the kinds we look for by program. Where a formula matters, look at the scan.

This page is dedicated to the public domain under CC0 1.0.
