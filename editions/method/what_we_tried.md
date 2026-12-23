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

## Translating

| We tried | What happened | What we do now |
|---|---|---|
| The model writes the whole LaTeX again, formulas included | Two to five times the price (partly because the parts were small), and now and then an index had changed without a word. | A program takes the displayed formulas out and puts them back. The model reads them and returns only the words. |
| Short parts | At its highest setting GPT-6.2 Sol thinks 30,000 to 57,000 tokens about a request, almost whatever its length. A thousand words of prose cost 30 cents in parts of 1,900 words, 7 to 10 cents in parts of 4,000, and 4 to 4.5 cents in parts of 7,000. | Parts of about 7,000 words, or 50 to 60 printed pages. |
| A stronger model, GPT-6.3 Astra | Five times the price. In a blind comparison of the 53 passages that differed most it came out about even. | GPT-6.2 Sol. |
| Cutting the text at every displayed formula | Cheap and safe, but it cuts an author's sentences to pieces. | Whole paragraphs, with a mark for each displayed formula. |
| Asking for the author's voice in general words | A long text about the voice made the authors sound more alike. Without names, a judging model recognized the author in 90 percent of the passages; in the originals it was 99. | The text about the voice, and a page about how this author talks, made from the original. With it the judge was right in 99 percent. |
| Translation by Claude Opus 5.6 | The closest to the words of the original. Read alone it mostly sounded like a translation, and it never came first in thirty comparisons. | Claude makes the page about the author, checks the meaning and sets the book. |
| Translating a book anew that already had an accurate English version | The gain is in the passages where somebody talks or explains. Between chains of formulas there is little to gain. | Only paragraphs with running text (three or four words to every formula) are translated again. The rest is searched for stiff phrases: "is put", "there results", "it is to be remarked that". |

## Checking

| We tried | What happened | What we do now |
|---|---|---|
| Comparing the formulas by program | All formulas were right, and still a section number, a stressed word, small capitals or a cited title had gone. | The program compares commands, numbers, notes, page marks and stress as well, paragraph by paragraph. |
| A second model reads the English beside the original | We plant wrong meanings in its copy, so that we know how much it finds: 27 of 28 in Landau, 40 of 42 in Riemann, 42 of 42 in Noether. Low, medium and high effort found the same. | Every paragraph is read this way. |
| Letting that reader improve the English | The text became more exact and harder to read. | A correction has to read at least as easily as what it replaces. |
| Comparing two builds of a book by their text | A picture that had been cut off did not show. | The pages are compared as pictures too. |
| Listing a misprint from one scan | Of the first 68 for Landau four were specks, or type that had broken in one copy. | A misprint that hangs on a dot or a missing stroke is looked up in a second copy. |

## What we do not know

- The judge of the voice was a model, and the tests were small. Whether a translation is good to read is for its readers to say, and we should like to hear from them.
- We have made the tests for English only. For another language the page about the author and the list of what makes a translation sound dead have to be made afresh.
- A mistake that both readers of a scan make in the same way is not found, unless it is one of the kinds we look for by program. Where a formula matters, look at the scan.

This page is dedicated to the public domain under CC0 1.0.
