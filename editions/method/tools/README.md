# The programs

These are the programs with which the running text of a book is translated again from its LaTeX, as we use them ourselves: small, dense, and written for our own files. They make no network calls and send nothing; you send the batch file yourself. Python 3.10 or later; `typeface.py`, `typesheet.py` and `wstrip.py` also need OpenCV, NumPy and Pillow, and Tesseract for the word boxes. Written by Claude Opus 5.6 (Anthropic) at effort max in December 2026. Public domain (CC0 1.0).

## A book is a folder

`BOOKS` is an environment variable with the folder that holds the folders of your books.

```text
BOOKS/my_book/book.json           what the two texts are and which commands they use
BOOKS/my_book/base/*.tex          the original and, if there is one, the older translation, each in one file
BOOKS/my_book/text/glossary.tsv   original TAB translation TAB remark (where the word comes from)
BOOKS/my_book/text/titles.tsv     number of the paper or chapter TAB its title in your language
```

The head of `rv.py` says what `book.json` holds. The texts are cut at empty lines, and the paragraphs of the two languages are paired paper by paper, by their formulas, marks and lengths.

## The order

| Step | Command | What comes out |
|---|---|---|
| Pair the two texts | `rv.py my_book pairs -v` | how well the paragraphs match; look at the bad ones |
| Which terms does the old translation use? | `terms.py my_book` | terms with their translations |
| Look at the conversion | `conv.py my_book list` | the paragraphs that will be translated, and the displayed formulas that need a look |
| Plan and write the requests | `req.py my_book plan`, then `write` | the number of requests, the likely and the highest cost; the batch file |
| Read one request yourself, send two parts, read them, then send the rest | | |
| Unpack the answers | `take.py my_book raw FILE.jsonl` | one file for each answer, with tokens and cost |
| Compare with the original | `take.py my_book check` | paragraphs where a formula, number, command, note or stressed word differs |
| Files for the reader who checks, with planted errors | `readfiles.py my_book write 6`, later `score` | the reading files, and how many planted errors were found |
| Put the text back | `take.py my_book put` | the new book in LaTeX; corrections are read from `corrections/after.tsv` |
| Compare all formulas and numbers of the new book with the original | `mathdiff.py my_book - 0` | paragraphs in which a sign, a letter or a number of a formula differs: a formula put in twice, a clause lost at the join |
| Look for what nobody translated | `gaps.py my_book` | blocks without a partner, headings that have gone, paragraphs that became much shorter |
| Count the notes | `notecount.py original.tex english.tex` | papers in which the number of notes differs |
| Compare the stressed words | `stresscmp.py my_book` | paragraphs in which one language stresses more words than the other |
| Commands that are new in the text | `macros.py my_book` | their definitions |

The four comparisons after `put` are for a book that already had a translation. There the new paragraphs go into the older text, and at the joins things get lost that no reader of the paragraphs can notice. After that, look at some fifty printed pages: a comma behind a displayed formula looks right in the source and wrong on the page.

`instructions_paragraphs.txt`, `voice.txt` and `rules.json` are the parts of the instruction; `req.py` puts them together with the glossary and the page about the author from [../authors](../authors). They are for translations into English: change them for another language.

## The type of the print

`typeface.py` finds the italics and the letter-spaced words of a printed book. It needs a picture of every page, the word boxes of Tesseract (`tesseract page.jpg page --psm 4 tsv`), and page marks in the LaTeX. For every word it looks for the shear that makes the letters stand upright, and measures the gaps between them; `typediff.py` lists the phrases that the print stresses and the text does not, and the other way round. In Emmy Noether's papers real italics measured 11 to 15 degrees and upright words 0. Words of two or three letters give false alarms, so look at the list on `typesheet.py`'s strips before you change anything.

`wordwidth.py` is for books that stress by spacing the letters. It runs after `typeface.py` with the same settings file, learns the width of every letter from the words that the text does not mark, and lists the words that are much wider than their letters. In Minkowski's *Geometrie der Zahlen* (240 pages, nine seconds) spaced words were four to seven pixels a gap too wide and plain words less than one, and the list was short enough to look at every place on the page.
