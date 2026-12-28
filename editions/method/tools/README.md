# The programs

These are the programs with which the running text of a book is translated again from its LaTeX, as we use them ourselves: small, dense, and written for our own files. They make no network calls and send nothing; you send the batch file yourself. Python 3.10 or later; `typeface.py`, `typesheet.py`, `wstrip.py`, `wordwidth.py` and `tworead.py` also need OpenCV, NumPy and Pillow, and Tesseract for the word boxes; `ink.py` needs OpenCV and NumPy; `whitespace.py` and `divided.py` need PyMuPDF, `hyphen_th.py` needs pdfLaTeX. Written by Claude Opus 5.6 (Anthropic) at effort max in December 2026. Public domain (CC0 1.0).

## A book is a folder

`BOOKS` is an environment variable with the folder that holds the folders of your books.

```text
BOOKS/my_book/book.json           what the two texts are and which commands they use
BOOKS/my_book/base/*.tex          the original and, if there is one, the older translation, each in one file
BOOKS/my_book/text/glossary.tsv   original TAB translation TAB remark (where the word comes from)
BOOKS/my_book/text/titles.tsv     number of the paper or chapter TAB its title in your language
```

The head of `rv.py` says what `book.json` holds. The texts are cut at empty lines, and the paragraphs of the two languages are paired paper by paper, by their formulas, marks and lengths. When several people speak in a book, or it is written in several languages, `book.json` says who speaks where and in which language; the paragraphs of one speaker then go into requests of their own, with the page about that person.

## The order

| Step | Command | What comes out |
|---|---|---|
| Pair the two texts | `rv.py my_book pairs -v` | how well the paragraphs match; look at the bad ones |
| Which terms does the old translation use? | `terms.py my_book` | terms with their translations |
| Look at the conversion | `conv.py my_book list` | the paragraphs that will be translated, and the displayed formulas that need a look |
| Fix the numbers of the paragraphs | `rv.py my_book fix` | from now on the pairs do not change, whatever is corrected in the texts |
| Plan and write the requests | `req.py my_book plan`, then `write` | the number of requests, the likely and the highest cost; the batch file |
| Read one request yourself, send two parts, read them, then send the rest | | |
| Unpack the answers | `take.py my_book raw FILE.jsonl` | one file for each answer, with tokens and cost |
| Compare with the original | `take.py my_book check` | paragraphs where a formula, number, command, note or stressed word differs |
| Files for the reader who checks, with planted errors | `readfiles.py my_book write 6`, later `score` | the reading files, and how many planted errors were found |
| Put the text back | `take.py my_book put` | the new book in LaTeX; corrections are read from `corrections/after.tsv` |
| Compare all formulas and numbers of the new book with the original | `mathdiff.py my_book - 0` | paragraphs in which a sign, a letter or a number of a formula differs: a formula put in twice, a clause lost at the join |
| Look for what nobody translated | `gaps.py my_book` | blocks without a partner, headings that have gone, paragraphs that became much shorter |
| Count the notes | `notecount.py original.tex english.tex` | papers in which the number of notes differs |
| Compare the length of every page | `pagelen.py my_book` | printed pages that are much shorter or longer in the translation than usual |
| Compare the stressed words | `stresscmp.py my_book` | paragraphs in which one language stresses more words than the other |
| Commands that are new in the text | `macros.py my_book` | their definitions |

The four comparisons after `put` are for a book that already had a translation. There the new paragraphs go into the older text, and at the joins things get lost that no reader of the paragraphs can notice. After that, look at some fifty printed pages: a comma behind a displayed formula looks right in the source and wrong on the page.

`instructions_paragraphs.txt`, `voice.txt` and `rules.json` are the parts of the instruction; `req.py` puts them together with the glossary and, if `book.json` names one under `voice`, with a page about the author from [../authors](../authors). With an empty list (`"voice": []`) the general text stands alone; that is how we do it since 24 December 2026. They are for translations into English: change them for another language.

## The type of the print

`typeface.py` finds the italics and the letter-spaced words of a printed book. It needs a picture of every page, the word boxes of Tesseract (`tesseract page.jpg page --psm 4 tsv`), and page marks in the LaTeX. For every word it looks for the shear that makes the letters stand upright, and measures the gaps between them; `typediff.py` lists the phrases that the print stresses and the text does not, and the other way round. In Emmy Noether's papers real italics measured 11 to 15 degrees and upright words 0. Words of two or three letters give false alarms, so look at the list on `typesheet.py`'s strips before you change anything.

`wordwidth.py` is for books that stress by spacing the letters. It runs after `typeface.py` with the same settings file, learns the width of every letter from the words that the text does not mark, and lists the words that are much wider than their letters. In Minkowski's *Geometrie der Zahlen* (240 pages, nine seconds) spaced words were four to seven pixels a gap too wide and plain words less than one, and the list was short enough to look at every place on the page.

## The words against two machine readings

`tworead.py` compares the words of a finished text with two machine readings of the same pages: Tesseract's, and the one that the Internet Archive keeps beside its scan (the file that ends in `_djvu.xml`), or Tesseract's reading of a second copy. Either of them alone differs from a correct text in thousands of places, because machine readings of old print are poor. But the two make different mistakes. The program lists only the words where both read something else and agree with each other, words that neither has, words that both have and the text lacks, and umlauts and accents that nothing bears out. In the second volume of Dirichlet's *Werke* that left about 200 places out of 91,480 words, and four of them were mistakes in our text. Look at each place on the page with `wstrip.py`. The program says nothing about formulas, full stops and commas.

`firstprint.py` compares a paper in collected works with its first printing, for example the volume of the journal that the Internet Archive has with its machine-read text. It finds the paper in the volume by itself and lists the places where the first printing has another real word, one more or one less. For sixteen papers of Dirichlet this showed which misprints are new in the collected edition and which the first printing has too.

## Pen or print

`ink.py OURS OTHER OUT` lays the pages of one copy of a book over the same pages of another copy, or of a facsimile, and lists the ink that only one of them has: corrections that a former reader made with a pen, letters that have fallen out of the type, specks. It takes about two seconds a page and writes a sheet for each page with the largest pieces side by side. In Kummer's papers (799 pages) it showed nine places where two readings had taken a correction in ink for print. A stroke added to a sign of level strokes, which turns = into the sign of congruence, hides between the others; such signs are looked at separately.

## The finished book

| Command | What it lists |
|---|---|
| `signs.py my_book/en` | the signs behind displayed formulas: two signs, a sign that stands alone behind a formula, a full stop before a small letter, a comma before a new sentence |
| `ends.py my_book/en.tex` | displayed formulas without a sign before a new sentence or at the end of a paragraph |
| `whitespace.py book.pdf` | pages with a large white space inside, or that end early |
| `divided.py book.pdf 5 243` | the words divided at the ends of lines, to be read through once |
| `hyphen_th.py original.tex list.tsv` | the right divisions of German words in the old spelling with th |

A book in another language needs that language set in its LaTeX, and a book in three languages needs it for every paper. Without it the words are divided by English rules, and no warning shows it. Our own first readers of Dirichlet had this fault for days: "relati-ven", "Coordinatena-xen". In LaTeX, `\usepackage[ngerman,english]{babel}` with `\selectlanguage{ngerman}` for the German part does it. The German patterns are made for the modern spelling and break Kreistheilung into "Kreist-heilung"; `hyphen_th.py` makes the list for `\hyphenation{...}` that prevents this.
