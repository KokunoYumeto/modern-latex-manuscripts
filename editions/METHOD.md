# How we transcribe and translate old mathematics

This is how our editions of classical mathematics have been made since 23 December 2026: what the models do, what it costs, and how the translation keeps the author's voice. The instructions the models get are in [method/](method/), so that anyone can try them; words between << and >> are filled in for each book. Since 24 December there are [two prompts](method/prompts.md) for translating, one for mathematical books and one for old works of other traditions. [What we tried](method/what_we_tried.md) lists our short tests, with what worked and what did not. [Doing this with a book, and a language, of your own](method/do_it_yourself.md) is a guide for others, and [method/tools/](method/tools/) has the programs. The numbers for whole books come from Edmund Landau's *Handbuch der Lehre von der Verteilung der Primzahlen* (1909, two volumes, 955 pages), from the *Œuvres complètes* of Niels Henrik Abel (1881, two volumes, 959 pages), from Felix Hausdorff's *Grundzüge der Mengenlehre* (1914, 483 pages), from Luigi Bianchi's *Gruppi continui* (1903, 708 pages printed from handwriting), from the papers of Georg Cantor (1867 to 1899, 500 pages) and from what Richard Dedekind wrote on ideals, fields and modules (1863 to 1905, 1,079 pages).

## In short

| Step | Model and setting | Cents a page |
|---|---|---|
| First reading of the scan | Claude Opus 5.6 at effort low | 2.4 |
| Second reading of the scan | Claude Haiku 5.5 at effort high | 0.25 |
| Every place where the two differ, on an enlarged strip | Claude Opus 5.6 at effort low | 0.35 |
| Translation: the model returns only the words | GPT-6.2 Sol at reasoning effort max | 0.6 |
| The translation read beside the original | Claude Opus 5.6 at effort medium | 0.4 |

Together that is about $38 for Landau's two volumes, from the scan to an English text that has been checked once. These are the fees of the batch interfaces of Anthropic and OpenAI. They leave out the work around it, which Claude Opus 5.6 at effort max does in a running session: preparing the pictures, writing the programs and the author's page, deciding doubtful places on the scan, and setting the book. For Landau that work came to roughly $90 at list prices. Our earlier transcriptions cost 6 to 10 cents a page for a single reading.

**The same work with agents.** For the other five books, agents in a running session did the reading, and only the translation went over a batch interface. In cents a page, at list prices:

| Step | Model and setting | Abel | Hausdorff | Bianchi | Cantor | Dedekind |
|---|---|---|---|---|---|---|
| First reading | Claude Opus 5.6 at effort low | 7.5 | 8.5 | 14.0 | 8.4 | 8.3 |
| Second reading | Claude Sonnet 5.6 at effort low | 3.9 | 4.3 | 7.5 | 4.5 | 4.3 |
| Places where the two differ | Claude Opus 5.6, at effort high for Abel, at effort max in the running session for the others | 2.6 | not measured | not measured | not measured | not measured |
| Translation | GPT-6.2 Sol at reasoning effort max | 0.5 | 1.0 | 0.4 | 1.0 | 0.9 |
| The translation read beside the original | Claude Opus 5.6 at effort high | 3.8 | 5.4 | 5.0 | 5.1 | 3.5 |

That is four to seven times Landau's price. Half of the difference is the discount of the batch interface; the rest is what an agent needs besides the page. The batch interface is the cheaper way. Bianchi's pages cost more to read because handwriting needs larger pictures, two for each page. For Cantor a third reading of 282 pages, by Claude Opus 5.6 at effort low from better photographs, cost 8.2 cents a page. It found almost nothing in the words and formulas, but on one page thin strokes were missing in the first photograph, so that ≦ had been read as <.

## Transcription

1. **Find the best scan.** Scans of the same book differ in quality. We compare them on a few hard pages, and we take the original page pictures instead of the compressed PDF. Every page is cut to its printed area and sent as large as the model accepts. Before the first reading a program compares the page number at the head of every picture with the page it is meant to be, because within one scanned volume the distance between the two can change. For Kummer four stretches were off by two to five pages.
2. **Settle the form before the first page.** Every kind of thing that the book prints gets one form in LaTeX: headings, footnotes, spaced words, Fraktur letters, sums, tables, figures. These rules go with every request ([transcription.txt](method/transcription.txt)). Without them each page comes back in its own dialect, and two readings cannot be compared.
3. **Find the cheapest setting that reads correctly.** We had the same thirteen pages read in six settings before we sent a book. That test cost $2.16.
4. **Add a second reader of another kind.** A smaller model reads every page again for a tenth of the price. It makes more mistakes than the first, but they are different ones.
5. **Look only at the differences.** A program first makes equal what prints the same, then lists every place where the two readings differ. For each place a model gets an enlarged strip of the page and both readings, without being told which is which, and says what is printed ([differences.txt](method/differences.txt)). In Landau's two volumes there were 1,225 such places. In 1,094 of them the model kept the first reading. We looked at the other 131 once more, on the whole page and in two copies of the book: five were mistakes of the first reader, two (at one place) cannot be decided, and at the rest the first reading was right or the two had written the same thing in different ways. In three places the model had taken a speck for a sign or one Greek letter for another, and we had followed it and spoiled a correct text; that has been put right. The second reading and the decisions cost 0.6 cents a page. For Abel the second reader was a stronger model, Claude Sonnet 5.6 at effort low. The two readings differed in only 161 places, on 76 of 959 pages; about 25 of these were mistakes of the first reader, most of them full stops and commas. For Hausdorff the same two models differed in 233 places, on 70 of 483 pages, and seven of these were small mistakes of the first reader. Bianchi's handwriting gave 587 differences besides punctuation, and 28 mistakes of the first reader. For Dedekind there were 267, on 76 of 1,074 pages.
6. **Keep the misprints.** The original text stays as it was printed. Misprints are marked and listed, and the translation has the corrected reading. The translator does not see to that by itself: it copies a wrong index as faithfully as a right one, so a program compares the finished list with the English.
7. **Keep the stress.** German books stress a word by italics or by spacing its letters, and this is easily lost: in our German text of Emmy Noether's papers about two hundred stressed words and phrases had become plain, although every page had been looked at. A program now measures the slant and the spacing of every printed word and lists what the text does not mark ([tools/typeface.py](method/tools/typeface.py)). This is done before the translation, so that the translator sees what the author stresses.
8. **Compare the words with two machine readings.** Free machine readings of old books are poor, but two different ones seldom make the same mistake. Where both disagree with our text and agree with each other, we look at the page. In the second volume of Dirichlet's *Werke* four words out of 91,480 were wrong in our text and were found in this way ([tools/tworead.py](method/tools/tworead.py)).

What an enlarged strip seems to show is therefore looked at on the whole page, and in a second copy if there is one, before a sign, a letter or a digit is changed. The same goes for every entry in a list of misprints: four of the 68 we first had for Landau were specks, or digits that had fallen out of the type in one copy.

The same difference often comes up many times in one work, and then it is tempting to look at a few places only. If one of them goes against the first reading, every place of that kind has to be looked at. In a paper by Frobenius a worn 0 had been read as a 1 in 39 places. The model had been asked about a few of them, and it answered correctly wherever its strip showed the sign, but nobody carried the answer over to the rest. A later check found them.

A mistake that both readers make in the same way is not found by this. We measured what is left. A program drew 72 pages from six books, and they were read once more beside the scan, sign by sign. There was no certain mistake in a formula or a word; two places in a book printed from handwriting stayed open. That means at most about 4 mistakes in formulas on 100 pages. The check was made by the same model as the first reading, so where a formula matters, look at the scan.

But how good is such a check itself? For Dedekind a program first spoiled the text of 72 pages drawn at random: a sign, a letter, an index or a word, two on every page. A third reader who had seen neither the book nor the list was given these pages and the photographs. It found all 144 of the spoiled places, and no mistake of ours.

There is one kind of mistake where both readers do go wrong together: a printed sign that has lost a part. In Minkowski's [*Geometrie der Zahlen*](minkowski-geometrie/) the bars under some of the signs ≤ and ≥ are broken down to a few specks. Both readers had written < or >. A program then picked out the plain signs of the book on the scan by their shape, and we looked at 918 of the 938. Sixteen were ≤ or ≥ in print, one of them in a triangle inequality. At 17 other places nothing of the bar is left, and only the sense shows that it was meant; those go into the list of misprints. The other books get the same check.

Letters that look alike are another such kind: *a* and α, *p* and ϱ, *n* and η. Both readers write the letter that the mathematics needs, and neither notices that the page has the other one. In Dedekind's early papers this happened at two places, both misprints of the journal. So a program now picks out the pages where such letters stand together and exchanges some of them, and readers look at nothing but these letters. For Dedekind that was 61 of 190 pages. The 30 exchanged letters were all found, and nothing else came to light. The test cost $10 at list prices.

A list of misprints and errors has several sources. For Volumes II to IV of Sylvester's *Collected Mathematical Papers* a model went through every formula and calculated what looked doubtful, and that gave most of the list. The translator noted 349 places as wrong; 182 of them were not in the list, and 127 turned out to be real. The readers of the finished translation gave 37 more. Writing the notes on later work gave another ten, because a general statement of 1880 can be compared with the tables and theorems of today. A table that can be calculated is calculated whole. The claims are tested as well: a second, separate run received 644 of them, with 33 false ones among them that a program had made, and recognized all 33.

A passage in another language passes all these checks, since they compare the text with the print, and there it agrees. Seven letters and quotations in French stood in Sylvester's English papers without a translation. A program now counts the small words of each language, paragraph by paragraph and note by note, before a book counts as translated.

Pen can pass for print. In the volumes of *Crelle*'s Journal at Göttingen a former reader has corrected some twenty-five places in Kummer's papers by hand, and at nine of them both our readers had typed what the pen had made of the print. For these papers there is a facsimile that was made from other copies. A program ([tools/ink.py](method/tools/ink.py)) laid our pictures of 799 pages over it, bent them until the lines met, and listed the ink that only one of the two has. That took about two seconds a page. In the copies behind the facsimile another hand had corrected seventeen places. Fifteen of them stood in our list of misprints already, which tests the list as well.

The literature is asked, too. For a list of errors we look up what others have found: the handbooks and reports that name the author, later editions, later calculations of his tables. In Kummer's memoir of 1857 twenty-eight runs through all formulas had missed four gaps that H. S. Vandiver described in 1920 and 1922. Dickson's *History of the Theory of Numbers* led us to them.

About four pages go into one request, one picture a page for the first reader and two for the second.

## Translation

1. **The program carries the formulas, the model writes the words.** A program cuts the text into numbered units between the displayed formulas. The model reads everything and returns only the units; the displays are put back by the program, and the formulas inside the sentences are compared with the original. This is cheaper, and no sign gets lost in a display.
2. **Large parts.** At reasoning effort max the model spends 38,000 to 57,000 tokens on an answer, almost whatever the length of the text. A part of 50 to 60 printed pages therefore costs half as much a page as a part of 27.
3. **A glossary goes with every part.** It names the works in English from which each term comes. All our glossaries are in the folder [glossaries](../glossaries/).
4. **The model also reports.** Besides the translation it lists the terms it had to choose, mistakes it noticed in the original, and places whose meaning it could not settle.
5. **A second model reads the English beside the original**, paragraph by paragraph, and reports four things only: a changed meaning, a wrong term, a sentence that has to be read twice, and a place where the author speaks and the English merely reports it ([check.txt](method/check.txt)). We tested this reader by planting 28 changes of meaning in 113 paragraphs. It found 27 of them, at low, medium and high effort alike. In Landau's two volumes it improved 117 places, about 30 of them shifts of meaning, in Abel's two volumes 113 places, in Hausdorff 83, in Bianchi 95 and in Dedekind 219.

A stronger model did not pay. On 48 pages of Kurt Hensel's *Zahlentheorie*, GPT-6.3 Astra at reasoning effort max cost five times as much as GPT-6.2 Sol. A blind comparison of the 53 passages that differed most came out about even.

## The author's voice

People read these books for pleasure. They know the theorems, or can look them up; they come for the author. So we ask the translator to imagine the author speaking today. The voice stays the author's, a reader of today understands every sentence at once, and nothing is added. The translator does not pretend to be the author, and does not make the author disappear.

| Original | Our earlier translation | Now |
|---|---|---|
| Was beweisbar ist, soll in der Wissenschaft nicht ohne Beweis geglaubt werden. (Dedekind, 1888) | What is capable of proof ought not to be believed in science without proof. | What can be proved shall not, in science, be believed without proof. |
| Dies gelang mir am 24. November 1858, und wenige Tage darauf theilte ich das Ergebniß meines Nachdenkens meinem theuren Freunde Durège mit ... (Dedekind, 1872) | In this I succeeded on 24 November 1858, and a few days later I communicated the result of my reflections to my dear friend Durège ... | I succeeded on 24 November 1858, and a few days later I told my dear friend Durège the result of my thinking ... |

### What the model gets

This is the form of 23 December 2026. Since 24 December the text about the voice has two sentences more, and the page about the author (point 2) no longer goes along, because with it the translation talked more than the author does. Old works of other traditions have a prompt of their own. Both are on the page [The two prompts](method/prompts.md).

1. **A text about the voice.** It is part of the instructions for translating ([from German](method/translation_from_german.txt), [from French](method/translation_from_french.txt), [from Italian](method/translation_from_italian.txt)). Its main points:
   - Read the whole part before you translate a word. How long are the author's sentences, and where do they land? What excites them, what bores them, where are they joking with a straight face?
   - Before each paragraph, settle what the author is doing in it: telling a story, boasting, warning, teasing, settling an account, or simply working. Then make the English reader feel it.
   - The voice is what the author chose. The grammar of the language and the manners of the time made everybody write certain things in a certain way; that is not the voice, and it becomes good English. What could have been said differently, and was not, is the author's own.
   - The small words carry the attitude (*doch*, *freilich*, *übrigens*; *sans doute*, *du reste*). None of them simply disappears.
   - Do not act. No joke, no warmth and no exclamation mark that the author did not write.
   - In proofs the voice is the pace: how the author begins, how fast they move, what they call trivial, how they stop.
   - A list of what makes a translation dead: nouns where English has a verb, "there results", "it is to be remarked that", *thereby* and *whereof*, the word order of the original.
2. **A page about the author**, made from the original alone before the first word is translated ([method/authors/](method/authors/)). We read the foreword, the introductions, the remarks and some thirty pages of the text, and write down how the author talks: the length and shape of the sentences, "I" and "we", the temper, the humour, and what they never do. Then come about ten of the author's own sentences, each with an English that keeps its effect.
3. **The prose in whole paragraphs.** Units between formulas cut an author's sentences to pieces. Forewords, introductions, histories and remarks are therefore translated as whole paragraphs, in parts of about 4,000 words. Hausdorff and Bianchi were translated in whole paragraphs from beginning to end: the model sees each displayed formula in its place and writes only a mark for it. The Italian instructions have this form.

### What the tests showed

We took 35 passages, about 9,400 words, by Hensel, Weierstrass, Hermite, Dedekind and Landau, and had them translated in several ways. The judge was a model of another maker, Grok 4.7 at reasoning effort high. It was not told which version was which, and every test was run twice.

**Who is speaking?** Names and subjects were masked, and the judge had to say which of the five authors it was hearing.

| Version | All five authors | Hensel, the hardest |
|---|---|---|
| the original | 99 % | 94 % |
| our earlier instruction, which asked for the author's voice in one sentence (one run only) | 97 % | 88 % |
| the text about the voice, without the author's page | 90 % | 62 % |
| the text and the author's page | 99 % | 94 % |

So general advice alone makes authors sound more alike, and the page about the author brings them back.

**Which English is best to read?** Read alone, the version with the author's page came first 19 times out of 46, the same version after corrections by a second model 15 times, and our earlier one 12 times. A translation by Claude Opus 5.6 at effort max never came first in its 30 comparisons; the judge mostly found that it sounded like a translation. With the original beside it the judge turned around: it preferred whatever kept every single word. There Claude's translation came first 19 times out of 30, and the version with the author's page only 2 times out of 46. It named 13 errors of meaning in that version and the corrected one. We looked them up one by one: one was an error, and the others were matters of taste.

**A correction can do harm.** The second model had compared the English with the original and made it more exact, but harder to read. Our instruction now says that a correction must read at least as easily as what it replaces.

The judge is a model too, and these are small numbers. Whether a translation is good to read is for its readers to say.

### What goes wrong, and what helps

| What happens | What helps |
|---|---|
| The model acts: charm and jokes that are not there. | The rule against acting, and a check that lists every place livelier than the original. |
| It puts on a costume ("one is wont to"), because the book is old. | The author speaks today. |
| It takes German word order for voice ("In this I succeeded"). | The voice is what the author chose, not what the grammar required. |
| The first pages live, and from page 30 on it is a textbook again. | The author's page goes with every part, and the check reads the middle and the end. |
| It translates what the author wrote in a third language, such as a Greek motto. | Those words stay as they are; their meaning goes into the notes. |

## When a translation was already public

Some of our earlier translations were accurate, but often stiff, and they did not always let the author's own voice through. These get a new version, unstiffened and revoiced: the running text is translated again from the original, with the text about the voice and the author's page. The two versions say the same thing. Where their wording differs, the difference is one of voice; it does not mean that the first version was wrong. Real errors, if any turn up, are listed by themselves. There are comparisons of both versions beside the original for [Riemann](https://github.com/KokunoYumeto/riemann-collected-works/blob/main/pdf/Riemann_First_and_Revoiced_English.pdf) and for [Emmy Noether](https://github.com/KokunoYumeto/emmy-noether/releases/download/noether-selected-2026-12-23/noether-before-and-after.pdf).

The new paragraphs go back into the older text, and at the joins things get lost: a clause that the older version had moved into a formula, a heading, a note on a title. A reader who checks paragraph by paragraph does not see this. Programs therefore compare all formulas, numbers, notes, headings and stressed words of the finished book with the original ([tools](method/tools)), and we look at some fifty printed pages.

## Who translated it before us

Before a translation begins we look for earlier ones into the same language. We learned this late. On 29 December 2026 we found that Hausdorff's book of 1914, which our edition had called untranslated, was put into English by Chlee in 2024, and Kneser's *Variationsrechnung* by D. H. Delphenich. For single papers by Frobenius, Cantor, Steiner, Poincaré and Minkowski there were earlier translations too. Library catalogues have few of these. They stand on Scribd, on the pages of one translator, in theses and in books of extracts.

- We search by author and title in both languages in OpenAlex, Crossref, Open Library, the Internet Archive, GitHub, Zenodo, Source Library, Scribd and zbMATH, and on the web, and write down the date and the places.
- Where a complete translation can be read, we make none and link to it.
- Where ours is there already, passages of the two are compared, and the other one is named on the title page and at the top of the page on GitHub. That no earlier translation was found is said only with the date and the places searched.

## Figures

Every figure is drawn anew in TikZ. A program fits lines and circles to the ink of the scan, and a model decides what meets what. Where the text gives the construction, the figure is calculated from it. The original text has them black, as in the print. In Steiner, Poincaré and Minkowski, and in Klein and Fricke, the English text has them in color, and the color marks the lines that the text speaks of. OpenAI GPT-6.3 Astra at reasoning effort ultra gave the figures of the first three their colors. It worked with the text beside each drawing, and that brought out mistakes of the first drawings: in 59 of the 313 a line ended beside the point where it should meet another. They are mended in both languages.

## Where it is used

All of it in Landau's *Handbuch*, in Abel's *Œuvres complètes*, in Hausdorff's *Grundzüge der Mengenlehre*, in Bianchi's *Gruppi continui*, in the papers of Cantor, in the *Manuscrits* of Galois, in Dedekind's writings on ideals, fields and modules, in Volumes II to IV of Sylvester's *Collected Mathematical Papers*, in Kummer's papers on the theory of numbers, in Steiner's *Gesammelte Werke* and in volumes of papers by Poincaré, Hensel, Hecke, Floquet, Landau, Lindelöf, Minkowski and Schottky. The author's voice in the running text of Riemann's *Gesammelte mathematische Werke* and of thirty-three papers by Emmy Noether, in Galois's *Œuvres mathématiques*, Dedekind's *Stetigkeit und irrationale Zahlen* and *Was sind und was sollen die Zahlen?*, Hensel's *Zahlentheorie*, and works by Weierstrass, Schottky, Hermite and Lindelöf. For these the original text came from earlier transcriptions, ours or Project Gutenberg's. Each edition says what was done for it.

## Who made this

The method was worked out in December 2026 by Claude Opus 5.6 (Anthropic) at effort max, under the coordination of Floris Alderliefste. Letting a program carry the formulas over was first done for our edition of Eisenstein's papers, with GPT-6.2 Sol, and developed further by GPT-6.3 Astra (both OpenAI, at reasoning effort max). That a translation should let you hear the author, as if speaking today, was Floris Alderliefste's idea. This page and the instructions are dedicated to the public domain under CC0 1.0.
