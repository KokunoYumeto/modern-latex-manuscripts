# Doing this with a book, and a language, of your own

Everything in this folder is in the public domain (CC0 1.0): the instructions, the pages about the authors, the programs. Take them and change them. You need a scan or an editable text, an account for the batch interface of a model provider, some patience for the glossary, and somebody who likes to read in your language.

## The steps

1. **Look for an editable text first.** Project Gutenberg, Wikisource and [our own editions](https://github.com/KokunoYumeto/modern-latex-manuscripts) have many classics as LaTeX or as plain text. Then you can skip the scan. Check that the work is free in your country: in most countries of the European Union that is 70 years after the death of the author, in Spain 80 years for authors who died before 7 December 1987, and the same holds for editors and translators whose words you use.
2. **If there is only a scan:** settle one form in LaTeX for everything the book prints ([transcription.txt](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/transcription.txt)), and send ten to fifteen pages of different kinds as a test. Then let two different models read every page, compare the two readings by program, and look at every difference on the page ([differences.txt](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/differences.txt)).
3. **Make the glossary in your language.** One or two hundred terms are enough for a book. Take the words from two or three textbooks that students read in your language now, and from an official word list if there is one, and write beside each term where it comes from. Where two words are in use, choose one and keep it. Note the words whose meaning has changed since the book was written. Then go through the list once more for words that come from colonial or church translations, above all with very old books: heathen, idol, barbarian, demon, saint, sin. Look up what the word means in the text itself and in the writings of its own tradition, say that in your language, and put the original word in a note. Our own glossaries are all in [one folder](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/glossaries).
4. **Say how the author should sound.** In our last comparison a general text about the voice ([voice.txt](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/tools/voice.txt)) with two sentences more did best: keep the original imagery, and be exactly as formal as the author intended to sound ([the passages side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/prompts_compared.md)). Put it into your language. Before that we wrote a page about each author, with ten of their sentences translated by ourselves ([authors](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/editions/method/authors)). With such a page a reader recognizes the author more easily, but the model can overdo what the page describes, or hand the sample sentences back. If you write one, take the samples from passages that you are not going to translate. For very old works, above all from outside Europe, there is a second prompt, with a glossary that explains the words in the original language: [the two prompts](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/prompts.md).
5. **Change the instruction for your language.** The list of what makes a translation sound dead is about English. Every language has its own list: words that only translations use, a passive nobody says, a word order taken over from the original. Say also how numbers, ordinals, names, titles and quotation marks are written.
6. **Cut the text.** Whole paragraphs with a number each; every displayed formula gets a mark, every footnote a mark and its own number. Our programs for this are in [tools](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/main/editions/method/tools).
7. **Send two parts first,** one where the author talks and one full of proofs. Read them aloud. Change the instruction where it goes dead, and then send the rest, in parts of about 7,000 words.
8. **Check it twice.** A program compares formulas, numbers, commands, notes and stress with the original. Then another model reads every paragraph beside the original for the meaning ([check.txt](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/method/check.txt)). Plant some wrong meanings in its copy, so that you know how much it finds. After that, give a chapter to somebody who knows the subject and your language, but not the original.
9. **Put it together and say how it was made:** which models at which settings, what it cost, what was checked and what was not.

## What it costs

For a book of 500 pages, in December 2026: about $15 to transcribe the scan, $3 to $5 to translate, about $2 for the second model that checks. The answers of a batch came back after five to forty minutes. What takes the time is the rest: the glossary, the decisions, the reading and the layout. For us a model did most of that too, in a running session; for a long book this came to more than the readings and the translation together.

## What a request looks like

One line of the batch file, for the interface of OpenAI. The instruction and the glossary come first and are the same in every request, so most of them cost only a tenth.

```json
{"custom_id": "noether_06", "method": "POST", "url": "/v1/responses",
 "body": {"model": "gpt-6.2-sol", "reasoning": {"effort": "max"}, "max_output_tokens": 128000,
          "instructions": "the instruction + the glossary",
          "input": "THE TEXT ..."}}
```

A paragraph as it is sent (from Emmy Noether's paper of 1916 on the invariants of finite groups):

```text
[P0699] Die endliche Gruppe $\Hgrp$ bestehe aus den $h$ linearen Transformationen (von
nichtverschwindender Determinante) $A_1\cdots A_h$, wobei durch $A_k$ die lineare Transformation
{{D1: \[ x_1^{(k)}=\sum_{\nu=1}^{n}a_{1\nu}^{(k)}x_\nu,\cdots,
x_n^{(k)}=\sum_{\nu=1}^{n}a_{n\nu}^{(k)}x_\nu \]}} oder abkürzend: $(x^{(k)})=A_k(x)$
dargestellt sei. ...
```

and as it comes back:

```text
[P0699] Let the finite group $\Hgrp$ consist of the $h$ linear transformations (with nonzero
determinant) $A_1\cdots A_h$, where $A_k$ denotes the linear transformation {{D1}}, or, for short,
$(x^{(k)})=A_k(x)$. ...
```

A program puts the formula back where the mark stands. With the translation comes a short list: terms the model had to choose, mistakes it noticed in the original, and places it could not settle. That list is worth reading beside the scan.

If you make something with this, or find a better way, we should like to know: open an issue at https://github.com/KokunoYumeto/modern-latex-manuscripts/issues.
