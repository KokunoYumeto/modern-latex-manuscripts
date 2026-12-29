# Latin: the words of our books side by side

The glossaries were made for one book each, before it was translated. They are one piece of work all the same: the same word ought to
have the same English in all books, or there ought to be a reason. This page has every Latin word that stands in the lists of two or more of
our books (64 rows, one for each meaning), with its English, the books that use it, the English books the word comes from, and why,
where the books differ. [`latin.tsv`](latin.tsv) beside it is the same table, from which every new translation starts.

On 29 December 2026 the lists were made to agree. 0 words had different English in different books for the same meaning; one word was
chosen for each, and those books change in their next versions: [`latin_changes.tsv`](latin_changes.tsv) lists them book by
book, with the number of places where the book's present English word stands in its reader (an upper bound where that word has other uses
as well). 12 words have different English because they mean different
things, or because an author used them in his own way; each keeps its own English, and the last column says why.

| Book | List |
|---|---|
| P. G. Lejeune Dirichlet, *Werke I* | [9 words](https://github.com/KokunoYumeto/dirichlet-collected-works/blob/main/volume-1/glossary.tsv) |
| Carl Friedrich Gauss, *Werke: the parts translated anew in December 2026* | [32 words](https://github.com/KokunoYumeto/gauss-collected-works/blob/main/reading-editions/new-english/glossary.tsv) |
| Paul Gordan, *dissertation, theta functions, Formensystem* | [21 words](https://github.com/KokunoYumeto/paul-gordan/blob/main/short-works/glossary.tsv) |
| Leopold Kronecker, *Grundzüge einer arithmetischen Theorie der algebraischen Grössen, De unitatibus complexis* | [5 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/kronecker/glossary.tsv) |
| Ernst Eduard Kummer, *Papers on the Theory of Numbers, 1837–1874, with his letters to Kronecker* | [19 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/kummer/glossary.tsv) |
| Bernhard Riemann, *Gesammelte mathematische Werke* | [6 words](https://github.com/KokunoYumeto/riemann-collected-works/blob/main/glossary.tsv) |
| al-Battānī, *Zīj* | [400 words](https://github.com/KokunoYumeto/al-battani/blob/main/EN/glossary.tsv) |
| al-Khwārizmī, *Algebra in the Latin of Gerard of Cremona* | [31 words](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/algebra_gerard/glossary.tsv) |
| al-Khwārizmī, *Algebra, Arithmetic, astronomical tables* | [103 words](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/book/glossary.tsv) |
| al-Khwārizmī, *Arithmetic (Dixit Algorizmi)* | [41 words](https://github.com/KokunoYumeto/al-khwarizmi-public/blob/main/arithmetic/EN/glossary.tsv) |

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

| Latin | meaning | English | books | source of the English | why |
|---|---|---|---|---|---|
| addere | jamʿ: to add | add | al-Khwārizmī, al-Khwārizmī, Arithmetic | Smith, pp. 88-89 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| addere | istadraka ʿalā: to correct an earlier observer | to correct (an earlier observer) | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| additus |  | added | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | zāʾid. an added term in a binomial or polynomial (*Algebra* pp. 15–19); of a term with the sign plus |  |
| altitudo |  | altitude | al-Khwārizmī, al-Battānī (Nallino) | irtifāʿ. elevation above the horizon (Thābit, *Tashīl*, p. 2; *Mafātīḥ*, p. 240). van Dalen, p. 557; al-irtifāʿ. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 14, p. 43; Thābit ibn Qurra, Tashīl al-Majisṭī, p. 2; al-K |  |
| anni collecti |  | collected years | al-Khwārizmī, al-Battānī (Nallino) | sinūn majmūʿa. grouped multi-year tabular intervals (30-year groups in the Arab calendar; al-Ḥajjāj, *Majisṭī*; al-sinūn al-majmūʿa / al-sinūn al-mabsūṭa. the two kinds of entry of the tables of mean motions (chapter 33).  |  |
| appretiatum | musaʿʿar | quantity rated; goods | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | Karpinski, p. 159 | to be decided; to be settled with session 9dec2224 |
| arcus |  | the arc | al-Khwārizmī, al-Battānī (Nallino) | qaws. curved arc of a circle, and on pp. 52–53 shorthand for the 2D bow-shaped circular segment (*taksīr al-qa; al-qaws. plural al-qisiyy. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 3, p. 17; Ikhwān al-Ṣafāʾ (10th c.), Rasāʾi |  |
| argumentum |  | argument | al-Khwārizmī, al-Battānī (Nallino) | khāṣṣa. angular anomaly on the epicycle or eccentric (*Mafātīḥ*, p. 244: *al-khāṣṣa wa-yusammā l-ḥiṣṣa*; Adela; ḥiṣṣa. as «argument»: the number with which a table is entered. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 3, p.  |  |
| articulus |  | article | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | ʿaqd, ʿuqūd. a finger-reckoning “knot” or round decimal order—tens, hundreds, thousands, ten being the first *; a number of tens, and so of hundreds and thousands |  |
| census |  | square; amount | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | māl. three distinct roles across the 335 occurrences in the *Algebra*: (1) the second power $x^2$ in equations; the Arabic *māl*. “Square” for the second power of the root; “amount” where it is the sum or quantity that a q |  |
| centrum |  | the center | al-Khwārizmī, al-Battānī (Nallino) | markaz. sphere center or angular distance from apogee (*Mafātīḥ*, p. 244). van Dalen, p. 557; al-markaz. the distance of the center of the epicycle from the farthest distance of the eccentric. al-Battānī  |  |
| circulus |  | circle | al-Khwārizmī, al-Khwārizmī, Arithmetic, al-Battānī (Nallino) | ṣifr. the sign for an empty decimal or sexagesimal place (*Mafātīḥ al-ʿulūm*, p. 219); the sign for an empty place, zero; also *circulus paruulus*, little circle; al-dawr. 360 degrees. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 2, p. 9; Ch. 33, pp. 106–107; al-Nayrīzī, Sharḥ ; al-dāʾira. plane or great |  |
| colligere | jamʿ | add; put together | al-Khwārizmī, al-Khwārizmī, Arithmetic | Smith, pp. 88-89 | to be decided; the Latin Arithmetic keeps the image, 'put together'; to be settled with session 9dec2224 |
| coniunctio |  | conjunction | al-Khwārizmī, al-Battānī (Nallino) | iqtirān, muqtarina. the three three-term compound quadratic equation types, as opposed to the three two-term s; ijtimāʿ. lunisolar conjunction (al-Ḥajjāj, *Majisṭī*, f. 66a; Thābit, *Tashīl*, p. 9). van Dalen, p. 555; al-muqārana. not counted among the configurations (chapter 54). al-Battānī (~900), |  |
| conventiones negotiationis | muʿāmalāt | mercantile transactions; merchants’ dealings | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | Karpinski, p. 160; Rosen | to be decided; to be settled with session 9dec2224 |
| differentia | marātib: the place of a figure | place | al-Khwārizmī, al-Khwārizmī, Arithmetic | Smith, pp. 69-72 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| differentia | al-faḍl: the excess | the excess | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| digitus | āḥād: the numbers one to nine | ones | al-Khwārizmī | Smith, pp. 12-14 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| digitus | iṣbaʿ: a twelfth of the gnomon | the digit | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| diminutus |  | taken away | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | nāqiṣ. a subtracted term introduced by *illā* or *ghayr* (*Algebra* pp. 15–19); of a term with the sign minus |  |
| directio |  | direction | al-Battānī (Nallino), Gauss | samt. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 11, p. 34; Thābit ibn Qurra, Tashīl al-Majisṭī, p. 2; al-Jawharī; al-tasyīr. the astrologers' timing of events by the arc through which a point of the horoscope is carried to a |  |
| domus |  | houses | al-Khwārizmī, al-Battānī (Nallino) | buyūt. the twelve mundane astrological houses (*Mafātīḥ*, p. 246; al-Battānī *Zīj* Ch. 35). van Dalen, p. 554; al-buyūt. al-Battānī (~900), al-Zīj al-Ṣābiʾ, ch. 35, pp. 109–110; al-Qabīṣī, al-Mudkhal ilā ṣināʿat aḥkām al- |  |
| dragma |  | dirham | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | dirham. the silver coin of Iraq, and the unit label for simple numbers in equations (*Algebra* pp. 5–47); the Arabic *dirham*: the unit of money, and the unit of a simple number |  |
| duplare |  | double | al-Khwārizmī, al-Khwārizmī, Arithmetic | taḍʿīf, iḍʿāf. multiplying by two (*Algebra* pp. 19–21: *wa-maʿnā iḍʿāfika iyyāhu an taḍribahu fī ithnayn*); the operation called duplation |  |
| eclipsis |  | eclipse | al-Khwārizmī, al-Battānī (Nallino) | kusūf. used for both solar and lunar eclipses (al-Ḥajjāj, *Majisṭī*, f. 92a; likewise throughout al-Battānī). ; al-kusūf. used for both luminaries. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 30, p. 83; al-Khalīl ibn Aḥmad, Ki |  |
| fractio |  | fraction | al-Khwārizmī, al-Khwārizmī, Arithmetic | kasr. a part below the unit (pl. *kusūr* in *Algebra* pp. 3, 50; *Mafātīḥ*, p. 220); *pars ex xiii.*, a part of thirteen, is one thirteenth |  |
| genus | jins: a kind; fractions of one denominator | kind | al-Khwārizmī, al-Khwārizmī, Arithmetic | Smith, p. 220 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| genus | of quadratic forms | genus | Gauss |  | different meanings |
| gradus |  | the degree | al-Khwārizmī, Arithmetic, al-Battānī (Nallino) | the place of the whole numbers in sexagesimal fractions; al-juzʾ. a 360th of the circle; al-Battānī says these parts are also called degrees. al-Battānī (~900), al-Zīj; al-daraja. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 2, p. 8; al-Ḥajjāj ibn Yūsuf ibn Maṭar (828), al-Majisṭī, I |  |
| latus |  | side | al-Khwārizmī, al-Battānī (Nallino) | ḍilʿ. the bounding side of a polygon, whose multiplication by one gives the root of a square (*Algebra* pp. 8–; al-ḍilʿ. side of a triangle or polygon (cf. al-Khwārizmī) |  |
| mansio |  | position | al-Khwārizmī, al-Khwārizmī, Arithmetic | marātib. the decimal place of a figure (units, tens, hundreds, thousands; *Mafātīḥ*, p. 218; cf. al-Battānī *Z; used beside *differentia* in the same sense |  |
| mediare, mediare (radices) |  | halve | al-Khwārizmī, al-Khwārizmī, Gerard's Latin, al-Khwārizmī, Arithmetic | tanṣīf. taking half, especially halving the roots in the three compound cases (*Algebra* pp. 5–8); to take half of the number of the roots; the operation called mediation |  |
| mensura curvaturae |  | measure of curvature | Gauss, Riemann |  |  |
| minuere | tafrīq | subtract | al-Khwārizmī, al-Khwārizmī, Arithmetic | Smith, pp. 96-97 | subtraction (the noun) and subtract (the verb) |
| minutum |  | minute | al-Khwārizmī, al-Khwārizmī, Arithmetic, al-Battānī (Nallino) | daqīqa, thāniya, thālitha. successive sixtieths (*Mafātīḥ*, p. 221; al-Battānī *Zīj* Ch. 2, p. 8); sixtieths, sixtieths of sixtieths, and so on; not only of a degree or an hour; al-daqīqa. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 2, p. 8; al-Ḥajjāj ibn Yūsuf ibn Maṭar (828), al-Majisṭī, I |  |
| modulus |  | modulus | Gauss, Kummer | Reid, p. 30; Smith, art. 45 (congruous) |  |
| multiplicare in |  | multiply by | al-Khwārizmī, al-Khwārizmī, Arithmetic | ḍarb. taking one number as many times as there are units in the other (*Algebra* p. 15); Smith. p. 102 |  |
| nota | ʿalāma: the weekday mark | weekday | al-Khwārizmī | van Dalen, p. 561 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| nota | the shapes of the numerals; the mark in the proof by nines | mark | al-Khwārizmī, Arithmetic | Smith, p. 33 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| nota | al-ishāra: the sighting line | the pointer | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| numerus complexus |  | complex number | Kronecker, Kummer | Smith. a sum of roots of unity, or of periods, with integers as coefficients; Smith, art. 41 |  |
| numerus simplex |  | simple number | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | ʿadad mufrad. a constant number without reference to a root or a square (*Algebra* p. 3; cf. al-Battānī *Zīj* ; a number without relation to a root or a square |  |
| observatio |  | observation | al-Battānī (Nallino), Gauss | al-raṣd. al-Battānī (~900), Kitāb al-Zīj, Ch. 1, p. 7; Ch. 4, pp. 17–18; al-Ḥajjāj ibn Yūsuf ibn Maṭar (828),  |  |
| opponere |  | balance | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | al-muqābala. three operational scopes in the *Algebra*: (1) cancelling opposite-signed terms inside a product ; the Arabic *qābala*: equal terms on the two sides are dropped against each other |  |
| oppositio |  | the opposition | al-Khwārizmī, al-Battānī (Nallino) | istiqbāl. lunisolar full-moon opposition (Thābit, *Tashīl*, p. 9). van Dalen, p. 562; al-istiqbāl. a synonym of al-muqābala. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 30, pp. 86–87; Ch. 42, pp. 138–; al-muqābala. the aspect of six signs, 180° (chapter 54) |  |
| oppositus |  | opposite | al-Khwārizmī, al-Battānī (Nallino) | mubāyin. disjoint or unlike in kind (Ibn Fāris I, 326): cross-pairs *musaʿʿar* with *thaman* and *siʿr* with *; al-muqābil. al-Battānī (~900), al-Zīj al-Ṣābiʾ, ch. 35, p. 111; Ikhwān al-Ṣafāʾ (10th c.), Rasāʾil, #L755; al- |  |
| pars |  | part | al-Khwārizmī, al-Khwārizmī, Arithmetic, al-Battānī (Nallino) | kasr. a part below the unit (pl. *kusūr* in *Algebra* pp. 3, 50; *Mafātīḥ*, p. 220); *pars ex xiii.*, a part of thirteen, is one thirteenth; al-juzʾ. a 360th of the circle; al-Battānī says these parts are also called degrees. al-Battānī (~900), al-Zīj |  |
| periodus |  | period | Gordan, short works, Kronecker, Kummer | Cayley, arts. 26, 27, p. 12; Smith; Smith, art. 43; Mathews, p. 194 |  |
| pretium | siʿr | rate; price | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | Karpinski, p. 163 | to be decided; to be settled with session 9dec2224 |
| quantitas |  | quantity | Gauss, Kummer | 5, p. 107 |  |
| radix |  | root | al-Khwārizmī, al-Khwārizmī, Gerard's Latin, al-Khwārizmī, Arithmetic, al-Battānī (Nallino) | jidhr. any quantity multiplied by itself, whether the algebraic unknown $x$ or a numerical square root (al-Kha; the unknown, as the root of the square; *unum est radix uniuersi numeri*, one is the root of every number; al-jidhr. the square root. al-Battānī (~900), al-Zīj al-Ṣābiʾ, Ch. 2, pp. 10–11;  |  |
| radix primitiva |  | primitive root | Gauss, Kronecker, Kummer | Smith, Mathews, Reid; Smith, art. 13; Mathews, p. 18 |  |
| regula | qiyās: a rule, a working model | rule; example | al-Khwārizmī |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| regula | al-misṭara: the ruler of an instrument | the ruler | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| reintegrare | ikmāl, takmīl | complete; make whole | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | Karpinski, p. 162 | to be decided; the Arabic list has 'complete', Gerard's Latin the image 'make whole'; to be settled with session 9dec2224 |
| res |  | thing | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | shayʾ. the posited unknown $x$ during equation setup and multiplication, explicitly equated with *jidhr* on p.; the Arabic *shayʾ*: the unknown |  |
| restaurare |  | restore | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | al-jabr. restoring a subtracted (*nāqiṣ*) term on one side by adding its equal to both sides (*Algebra* pp. 24; the Arabic *jabara*: a term taken away on one side is added on both |  |
| secundum |  | second | al-Khwārizmī, al-Khwārizmī, Arithmetic | daqīqa, thāniya, thālitha. successive sixtieths (*Mafātīḥ*, p. 221; al-Battānī *Zīj* Ch. 2, p. 8); sixtieths, sixtieths of sixtieths, and so on; not only of a degree or an hour |  |
| superficies | saṭḥ: a plane figure | surface | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | Karpinski, p. 164 | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| superficies | taksīr: the area | the area | al-Battānī (Nallino) |  | different meanings; the meaning follows the Arabic word it renders (see the Arabic list) |
| surda, surda (radix) |  | mute; surd | al-Khwārizmī, al-Khwārizmī, Gerard's Latin | aṣamm. an incommensurable root, or a prime fraction without a single Arabic name (*Algebra* pp. 19–20; *Mafātī; a root that is not a rational number |  |
| tercium |  | third | al-Khwārizmī, al-Khwārizmī, Arithmetic | daqīqa, thāniya, thālitha. successive sixtieths (*Mafātīḥ*, p. 221; al-Battānī *Zīj* Ch. 2, p. 8); sixtieths, sixtieths of sixtieths, and so on; not only of a degree or an hour |  |
| triangulum |  | triangle | al-Battānī (Nallino), Gauss | al-muthallatha. geometric triangle (e.g., shadow triangle ch. 10, eclipse triangle ch. 43) |  |
| unitas complexa |  | complex unit | Kronecker, Kummer | Smith; Smith, art. 42 |  |
