# Italian: the words of our books side by side

The glossaries were made for one book each, before it was translated. They are one piece of work all the same: the same word ought to
have the same English in all books, or there ought to be a reason. This page has every Italian word that stands in the lists of two or more of
our books (11 rows, one for each meaning), with its English, the books that use it, the English books the word comes from, and why,
where the books differ. [`italian.tsv`](italian.tsv) beside it is the same table, from which every new translation starts.

On 29 December 2026 the lists were made to agree. 1 words had different English in different books for the same meaning; one word was
chosen for each, and those books change in their next versions: [`italian_changes.tsv`](italian_changes.tsv) lists them book by
book, with the number of places where the book's present English word stands in its reader (an upper bound where that word has other uses
as well). 3 words have different English because they mean different
things, or because an author used them in his own way; each keeps its own English, and the last column says why.

| Book | List |
|---|---|
| Luigi Bianchi, *Gruppi continui finiti di trasformazioni* | [93 words](https://github.com/KokunoYumeto/bianchi-lezioni/blob/main/gruppi-continui/glossary.tsv) |
| Luigi Bianchi, *Lezioni di geometria differenziale* | [171 words](https://github.com/KokunoYumeto/bianchi-lezioni/blob/main/geometria-differenziale/proofreading/glossary_italian_english.tsv) |
| Federigo Enriques, *Le superficie algebriche* | [137 words](https://github.com/KokunoYumeto/enriques-superficie-algebriche/blob/main/glossary.tsv) |

## How the words were chosen

1. One meaning, one English word: the standard one, where a reader of today understands it rightly.
2. An author's own word, or a word whose meaning in his time differs from today's, keeps its faithful English, with a note saying what is said today.
3. An English word of the time that would mislead a reader today is replaced; the old word stands in the note.
4. A word with several meanings has a row for each, with the books that use it so.
5. Two words that an author keeps apart keep two English words.
6. American spelling. The sources are the English books of the author's time and of today that the lists themselves cite.

## Please check us

Nobody behind these books is an expert on this language. They were made by a person who checks whether things make sense, and by AI
models that know something about the language and about the mathematics. If you know better, please tell us in an
[issue](https://github.com/KokunoYumeto/modern-latex-manuscripts/issues): a word that is wrong, a word that should be chosen differently, a
book that we ought to know. A line is enough.

## The table

| Italian | meaning | English | books | source of the English | why |
|---|---|---|---|---|---|
| aggiunta, aggiunta (curva), aggiunta (superficie) | of a field | adjunction | Bianchi, Gruppi continui | Dickson 1903 | different meanings |
| aggiunta, aggiunta (curva), aggiunta (superficie) | of a curve or surface | adjoint curve; adjoint surface | Enriques | Baker V, p. 65; Zariski, p. 64 | different meanings |
| birapporto |  | cross ratio | Bianchi, Geometria differenziale, Enriques | Coolidge, p. 74; Baker V, p. 18 |  |
| caratteristica (di una matrice), caratteristica (serie) | of a matrix | characteristic (of a matrix) | Bianchi, Gruppi continui | ours | the author's own word; today the rank |
| caratteristica (di una matrice), caratteristica (serie) | of a linear system of curves | characteristic series | Enriques | Zariski, pp. 27, 51 | different meanings |
| elemento lineare | of the metric of a surface: ds | linear element | Bianchi, Geometria differenziale | Eisenhart 1909, p. 5 | different meanings; today also: line element |
| elemento lineare | in the theory of groups: a point with a direction through it | lineal element | Bianchi, Gruppi continui | Cohen 1911 | different meanings; Campbell has linear element |
| falda |  | sheet | Bianchi, Geometria differenziale, Enriques | Eisenhart 1909, p. 180 |  |
| omografia |  | homography | Bianchi, Geometria differenziale, Enriques | Sommerville, p. 95 = homographic; Baker VI, p. 101 (homographic transformation) |  |
| superficie rigata |  | ruled surface | Bianchi, Geometria differenziale, Enriques | Eisenhart 1909, p. 241; Zariski, Ch |  |
| varietà | in Bianchi | manifold | Bianchi, Geometria differenziale, Bianchi, Gruppi continui | Eisenhart 1926, p. 254; Campbell; Merker | **made one**; Eisenhart 1933 has 'variety'; today 'variety' is the word of algebraic geometry |
