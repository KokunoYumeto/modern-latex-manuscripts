# French: the words of our books side by side

The glossaries were made for one book each, before it was translated. They are one piece of work all the same: the same word ought to
have the same English in all books, or there ought to be a reason. This page has every French word that stands in the lists of two or more of
our books (134 rows, one for each meaning), with its English, the books that use it, the English books the word comes from, and why,
where the books differ. [`french.tsv`](french.tsv) beside it is the same table, from which every new translation starts.

On 29 December 2026 the lists were made to agree. 10 words had different English in different books for the same meaning; one word was
chosen for each, and those books change in their next versions: [`french_changes.tsv`](french_changes.tsv) lists them book by
book, with the number of places where the book's present English word stands in its reader (an upper bound where that word has other uses
as well). 14 words have different English because they mean different
things, or because an author used them in his own way; each keeps its own English, and the last column says why.

| Book | List |
|---|---|
| Niels Henrik Abel, *Œuvres complètes* | [67 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/abel/glossary.tsv) |
| Georg Cantor, *the papers* | [11 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/cantor/glossary.tsv) |
| Richard Dedekind, *Ideals, Fields and Modules* | [16 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/dedekind-ideals/glossary.tsv) |
| P. G. Lejeune Dirichlet, *Werke I* | [131 words](https://github.com/KokunoYumeto/dirichlet-collected-works/blob/main/volume-1/glossary.tsv) |
| P. G. Lejeune Dirichlet, *Werke II* | [28 words](https://github.com/KokunoYumeto/dirichlet-collected-works/blob/main/volume-2/glossary.tsv) |
| Gotthold Eisenstein, *the papers in Crelle’s journal* | [25 words](https://github.com/KokunoYumeto/eisenstein-mathematical-papers/blob/main/glossary.tsv) |
| Évariste Galois, *Œuvres mathématiques, Manuscrits* | [69 words](https://github.com/KokunoYumeto/evariste-galois-en/blob/main/reader_french_english/glossary.tsv) |
| Carl Friedrich Gauss, *Werke: the parts translated anew in December 2026* | [6 words](https://github.com/KokunoYumeto/gauss-collected-works/blob/main/reading-editions/new-english/glossary.tsv) |
| Charles Hermite, *Sur quelques applications des fonctions elliptiques* | [86 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/hermite/glossary.tsv) |
| Ernst Eduard Kummer, *Papers on the Theory of Numbers, 1837–1874, with his letters to Kronecker* | [49 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/kummer/glossary.tsv) |
| Ernst Lindelöf, *Le calcul des résidus* | [95 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/lindelof/glossary.tsv) |
| Émile Picard, *Traité d’analyse I* | [151 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/picard/glossary.tsv) |
| Henri Poincaré, *Œuvres I* | [97 words](https://github.com/KokunoYumeto/poincare-oeuvres-tome-1/blob/main/glossary.tsv) |
| Bernhard Riemann, *Gesammelte mathematische Werke* | [15 words](https://github.com/KokunoYumeto/riemann-collected-works/blob/main/glossary.tsv) |
| EGA and SGA, *the core vocabulary, French–English* | [116 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/ega-sga/en.tsv) |
| James Joseph Sylvester, *Collected Mathematical Papers II to IV, the French papers, 1854–1897* | [208 words](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/sylvester/glossary.tsv) |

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

| French | meaning | English | books | source of the English | why |
|---|---|---|---|---|---|
| affixe |  | affix | Hermite, Lindelöf | Harkness and Morley 1893; Goursat II | **made one**; the complex number that belongs to a point of the plane |
| analyse indéterminée |  | indeterminate analysis | Dirichlet I, Dirichlet II |  |  |
| Arithmétique transcendante, arithmétique transcendante |  | transcendental arithmetic | Dirichlet I, Dirichlet II, Eisenstein | Dickson III | **made one**; Gauss's name for the theory of numbers |
| caractère |  | character | Sylvester, Kummer | Smith, art. 98 |  |
| caractéristique |  | characteristic | Poincaré, Picard | usual. a curve that satisfies the differential equation; Eisenhart, Chlee. the curve in which a surface of the family touches the envelope |  |
| classe |  | class | Dirichlet II, Eisenstein, Kummer, Picard | Smith, art. 48; Reid, p. 433; Jessop, Salmon, Chlee. of a space curve: the degree of the surface of its tangents; the number of its osculati |  |
| coefficient différentiel |  | derivative | Dirichlet I, Dirichlet II |  |  |
| corps, corps (commutatif) |  | field | Dedekind, Ideals, EGA and SGA | Dickson, History, p. 86; Reid, p. 42 (realm); our English standard of 19 Nov (SGA unified glossary) |  |
| de troisième espèce |  | of the third kind | Hermite, Picard | Forsyth, Hancock; adding a period gives a constant factor (second kind) or an exponential factor (third kind);; Hancock, Whittaker–Watson, Greenhill; Harkness–Morley 1893, Goursat II, Chlee |  |
| descendantes |  | descending powers | Abel, Lindelöf | Goursat, p. 93; Harkness–Morley 1893, Whittaker–Watson |  |
| diviseur, diviseur (d’un groupe) |  | divisor | Cantor, Sylvester, Dirichlet II, Eisenstein, Galois | Hobson, p. 73; Dickson 1903, p. 17 (subgroup) |  |
| division du cercle |  | division of the circle, cyclotomy | Dedekind, Ideals, Kummer | Smith, p. 268; Mathews, p. 186; Mathews, p. 186; Smith, art. 60 (division of the circle) |  |
| décomposition |  | decomposition | Dirichlet II, Kummer | Smith, art. 38 (decomposition) |  |
| dérivée logarithmique |  | logarithmic derivative | Hermite, Lindelöf, Poincaré | Goursat I, Hancock, Baker; Baker, Goursat II; Goursat I, Hancock 1910 |  |
| déterminant |  | determinant | Sylvester, Dirichlet I, Dirichlet II, Eisenstein, Hermite, Kummer | Smith, art. 85 | of a quadratic form, Gauss's and Dirichlet's b² − ac; Hermite's of two solutions: today the Wronskian |
| déterminant fonctionnel |  | functional determinant | Hermite, Poincaré, Picard | Goursat I, Hancock; of two solutions of a linear equation: now “Wronskian”; Goursat I. the Jacobian; Goursat I, Chlee. the Jacobian |  |
| développement |  | expansion | Sylvester, Lindelöf | Whittaker–Watson, Goursat I |  |
| enveloppe |  | envelope | Lindelöf, Picard | Goursat I; Goursat I, Eisenhart, Jessop, Chlee |  |
| facteur (qui rend intégrable), facteur |  | factor | Abel, Sylvester | Boole, Equations, p. 201 (integrating factor) |  |
| facteur premier |  | prime factor | Dirichlet II, Eisenstein |  |  |
| fonction abélienne |  | Abelian function | Hermite, Poincaré | Forsyth, Harkness–Morley 1893, Baker; Harkness–Morley 1893, Klein, Forsyth 1893 |  |
| fonction doublement périodique |  | doubly periodic function | Hermite, Poincaré | Goursat II, Hancock, Harkness–Morley 1893; Goursat II, Harkness–Morley 1893, Hancock 1910 |  |
| fonction elliptique |  | elliptic function | Abel, Hermite | Cayley, p. 172; Hancock, Whittaker–Watson |  |
| fonction entière | rational: a polynomial | polynomial | Abel, Dirichlet I, Eisenstein, Galois, Riemann | Netto, p. 61 (rational integral function); Whittaker and Watson | **made one**; the English of the time said 'integral function' or 'rational integral function'; today 'integral function' reads as an entire function |
| fonction entière | holomorphic in the whole finite plane | entire function | Lindelöf | Goursat II; Whittaker and Watson | different meanings; older English books say 'integral function' |
| fonction génératrice |  | generating function | Abel, Sylvester | Boole, Differences, p. 15 |  |
| fonction holomorphe |  | holomorphic function | Lindelöf, Poincaré | Harkness–Morley 1893, Forsyth; Harkness–Morley 1893, Forsyth 1893, Forsyth IV |  |
| fonction intégrale | a function defined by an integral | function defined by an integral | Galois | ours | different meanings; the older English 'integral function' now means an entire function |
| fonction intégrale | a function whose derivative is given | primitive function | Lindelöf | Goursat I; Goursat II | different meanings |
| fonction rationnelle |  | rational function | Abel, Lindelöf | Smith, p. 264; Goursat II, Whittaker–Watson |  |
| fonction symétrique |  | symmetric function | Abel, Galois | Smith, p. 264; Burnside and Panton, p. 46 |  |
| fonction uniforme |  | single-valued function | Hermite, Lindelöf, Poincaré, Riemann | Goursat II, Hancock, Harkness–Morley 1893; never “uniform function” in this translation; Baker, Goursat II; uniforme said of a function; said of convergence it is uniform; Goursat II, Harkness–Morley 1893, Hancock 1910. never uniform function in this translation |  |
| forme réduite |  | reduced form | Dirichlet I, Dirichlet II |  |  |
| foyer |  | focus | Poincaré, Picard | Andronow–Chaikin, Minorsky, Ince. the characteristics wind around it like a logarithmic spiral; Chlee. of a generator in a congruence, of a plane in a linear complex; Jessop and Eisenhart: focal point |  |
| fraction continue |  | continued fraction | Abel, Sylvester, Hermite | Mathews, p. 81; in common use |  |
| fraction continue périodique |  | periodic continued fraction | Dirichlet I, Galois | Chrystal, p. 453 (recurring continued fraction) |  |
| fractions simples |  | partial fractions | Hermite, Picard | Goursat I, Whittaker–Watson, Greenhill; Greenhill, Goursat I, Goursat II |  |
| genre |  | genus | Dirichlet I, Eisenstein, Poincaré | Ford. of a surface: the number of its holes |  |
| groupe discontinu |  | discontinuous group | Poincaré, Picard | Forsyth 1893, Ford; Forsyth 1893, Ford, Chlee |  |
| groupe fondamental, groupe fondamental (étale) | Dirichlet's: a group of solutions of the associated indeterminate equation | fundamental group | Dirichlet I |  | the author's own word |
| groupe fondamental, groupe fondamental (étale) |  | étale fundamental group | EGA and SGA | SGA unified glossary | different meanings |
| groupe fuchsien |  | Fuchsian group | Poincaré, Picard | Forsyth 1893, Forsyth IV, Ford; Forsyth 1893, Ford, Chlee |  |
| groupe kleinéen |  | Kleinian group | Poincaré, Picard | Forsyth 1893, Ford; Forsyth 1893, Ford, Chlee |  |
| groupe partiel |  | part of the group | Dirichlet I |  | different meanings |
| groupe partiel | Galois's: one of the groups into which a group is divided | partial group | Galois | ours | the author's own word |
| la génératrice, génératrice | the straight line that describes a ruled surface | generator | Picard | Eisenhart; Jessop; Goursat I | different meanings; as Enriques's generatrice (di una rigata) |
| la génératrice, génératrice | short for fonction génératrice | generating function | Sylvester | Boole, Differences, p. 15 | different meanings |
| géomètre |  | mathematician | Abel, Hermite, Poincaré, Picard |  | **made one**; the ordinary French word of the time for a mathematician; 'geometer' would make him a geometer only |
| imaginaire, imaginaire (de la théorie des nombres) | the noun: an imaginary root | imaginary root | Sylvester |  | different meanings |
| imaginaire, imaginaire (de la théorie des nombres) | Galois's imaginaries in the theory of numbers | imaginary (in the theory of numbers) | Galois | Dickson 1901, p. 9 (mark of a field) | the author's own word; today elements of a finite field |
| imaginaire, imaginaire (de la théorie des nombres) |  | complex; nonreal | Poincaré |  | different meanings; complex where a real value is allowed, nonreal where it is not |
| incommensurable | of a ratio | incommensurable | Galois | Burnside and Panton, p. 198 | different meanings; in celestial mechanics, of mean motions, 'incommensurable' too |
| incommensurable | of a number | irrational | Poincaré |  | different meanings; Poincaré: 'incommensurable' where a ratio of mean motions is meant |
| indice |  | index | Sylvester, Poincaré | Andronow–Chaikin, Minorsky. of a cycle, of a singular point, of a closed surface; with the opposite of today's |  |
| intégrale abélienne |  | Abelian integral | Galois, Hermite, Picard | Harkness and Morley, p. 249; Forsyth, Harkness–Morley 1893, Baker; Harkness–Morley 1893, Baker 1897, Goursat I |  |
| intégrale complète |  | complete integral | Abel, Sylvester, Hermite | Boole, Equations, p. 94; Forsyth | the solution with all its arbitrary constants |
| intégrale définie |  | definite integral | Abel, Lindelöf, Picard | Goursat, p. 140; Goursat I, Goursat II; Goursat I, Chlee |  |
| intégrale finie |  | finite integral | Abel, Lindelöf | Boole, Differences, p. 62 (finite integration); the inverse of the difference $\Phi(x+1) - \Phi(x)$, p. 62 |  |
| intégrale générale |  | general integral | Hermite, Poincaré | Goursat I, Forsyth, Hancock; both mean the solution with all its arbitrary constants; Forsyth III, Ince |  |
| intégrale hyperelliptique |  | hyperelliptic integral | Hermite, Picard | Goursat II, Goursat I, Baker; Baker 1897, Goursat I, Chlee |  |
| intégration par parties |  | integration by parts | Dirichlet II, Lindelöf | Goursat I, Harkness–Morley 1893 |  |
| irréductible | Sylvester's, of forms | irreducible | Sylvester |  | the author's own word; he keeps fundamental, irreducible and elementary apart |
| irréductible | of a fraction | in lowest terms | Dirichlet II |  | different meanings; of an equation: irreducible |
| limite, limite (que l’on ne dépasse pas) | of a sequence or a function | limit | Dirichlet II, Kummer | Whittaker and Watson, p. 12 | different meanings |
| limite, limite (que l’on ne dépasse pas) | a value that is not exceeded | bound | Lindelöf | Whittaker and Watson | different meanings; 'limit' where a quantity tends to it |
| limite supérieure | of an integral | upper limit | Lindelöf, Picard | Goursat I; Whittaker and Watson | different meanings |
| limite supérieure | of a set of values: the supremum | least upper bound | Lindelöf, Picard | as in the German list | **made one**; 'upper bound' alone is any bound today; Lindelöf and Picard: where the supremum is meant |
| limite supérieure | Sylvester's, of the roots of an equation | superior limit | Sylvester | his own English | the author's own word; any bound above the roots |
| loi de réciprocité |  | law of reciprocity | Sylvester, Dirichlet I, Eisenstein, Kummer | Smith, Report, art. 54; Mathews, p. 38 | **made one**; as in the German list |
| membre (premier |  | left-hand side | Abel, Lindelöf | Goursat I | an entry split at a comma |
| module (d’une fonction elliptique), module (d’une quantité imaginaire), module, module (d’une congruence) | of elliptic functions | modulus | Abel, Galois, Hermite | Cayley, p. 168; Hancock; Greenhill | different meanings; the constant k |
| module (d’une fonction elliptique), module (d’une quantité imaginaire), module, module (d’une congruence) | of a congruence | modulus | Galois, Dirichlet I, Kummer | Mathews, p. 7; Smith | different meanings |
| module (d’une fonction elliptique), module (d’une quantité imaginaire), module, module (d’une congruence) | Dedekind's: a system of numbers closed under addition and subtraction | module | Dedekind, Ideals | Encyclopedia of Mathematics, "Module" | different meanings; as in the German list |
| module (d’une fonction elliptique), module (d’une quantité imaginaire), module, module (d’une congruence) | of a complex number | absolute value | Lindelöf, Picard | Whittaker and Watson, p. 8; Goursat II; Harkness and Morley 1893 | **made one**; as in the German list; 'modulus' would clash with the modulus of the elliptic functions in the same texts. Abel and Hermite: where a complex number is meant |
| module (d’une fonction elliptique), module (d’une quantité imaginaire), module, module (d’une congruence) |  | modulus | Sylvester |  | different meanings |
| multiplicateur |  | multiplier | Hermite, Kummer | Forsyth, Greenhill, Hancock; the factor that a function takes with a period; Smith, art. 48 |  |
| multiplicité, multiplicité (modulaire) |  | manifold | Picard, Poincaré | Birkhoff; Klein | different meanings; the word of the time |
| multiplicité, multiplicité (modulaire) | Grothendieck's multiplicité modulaire | multiplicity; modular multiplicity | EGA and SGA | GLOSSARY_LM.csv | the author's own word; today a stack or orbifold |
| nappe |  | sheet | Poincaré, Picard | Forsyth 1893, Harkness–Morley 1893; Eisenhart, Kellogg, Chlee |  |
| nombre complexe |  | complex number | Dirichlet I, Kummer | Smith, art. 41 |  |
| nombre entier complexe |  | complex integer | Dirichlet I, Kummer | A Gaussian integer; Smith, art. 41 |  |
| nombre primaire |  | primary number | Dirichlet I, Kummer | Smith, art. 52 |  |
| nombres de Bernoulli |  | Bernoulli numbers | Kummer, Lindelöf | Dickson I, p. 274. $B_1=\frac16$, $B_2=\frac1{30}$, $B_3=\frac1{42}$, $\ldots$, all positive: his $B_n$ is now; Hancock |  |
| non-résidu |  | nonresidue | Dirichlet I, Eisenstein |  |  |
| ordre, ordre (d’une substitution) |  | order | Sylvester, Eisenstein, Galois | Netto, p. 35 |  |
| partie réelle |  | real part | Dirichlet I, Hermite, Lindelöf | Goursat II, Whittaker–Watson; Whittaker–Watson, Forsyth |  |
| permutation |  | permutation | Abel, Galois | Smith, p. 280; Netto, p. 12 |  |
| le plus grand commun diviseur, plus grand commun diviseur |  | greatest common divisor | Cantor, Dedekind, Ideals, Sylvester | Hobson, p. 73; Reid, p. 36 |  |
| point singulier |  | singular point | Hermite, Lindelöf, Poincaré | Goursat II, Harkness–Morley 1898, Whittaker–Watson; the French phrase renders a name of Weierstrass; now “appa; Goursat II, Harkness–Morley 1893; Andronow–Chaikin, Ince, Goursat II. where $\mathrm{X}$ and $\mathrm{Y}$ vanish together, or a point of the equ |  |
| premier membre |  | left-hand side | Hermite, Poincaré, Picard | Goursat I; Whittaker and Watson | **made one** |
| premier à |  | prime to | Sylvester, Kummer | Dickson I, p. 52; Smith, art. 53 (prime to) |  |
| première |  | first | Abel, Dirichlet I | Hancock, p. 187; The kinds are distinguished by the greatest common divisor of a, 2b and c, with that of a, b and c taken to be |  |
| progression arithmétique |  | arithmetic progression | Dirichlet I |  | different meanings |
| progression arithmétique |  | arithmetical progression | Sylvester | his own English | the author's own word |
| période, période (d’une fraction continue), période (d’une intégrale) |  | period | Abel, Sylvester, Galois, Kummer | Hancock, p. 173 (doubly periodic); Chrystal, p. 457 (cycle); Baker, p. 16; Smith, art. 43; Mathews, p. 194 |  |
| périodique | of a function | periodic | Abel | Hancock, p. 173 | different meanings |
| périodique | of a continued fraction | purely periodic | Dirichlet II |  | different meanings |
| pôle |  | pole | Hermite, Lindelöf, Picard | Goursat II, Whittaker–Watson; Jessop, Chlee. in a linear complex |  |
| racine de l'unité |  | root of unity | Dedekind, Ideals, Sylvester, Kummer | Mathews, p. 185; Reid, p. 221; Smith, art. 41 (roots of unity); Mathews, p. 185 (roots of unity) |  |
| racine de l’unité |  | root of unity | Abel, Galois | Dickson, p. 43; Mathews, p. 184 |  |
| racine primitive |  | primitive root | Abel, Sylvester, Eisenstein, Galois, Kummer | Mathews, p. 19; Mathews, p. 20; Dickson 1901, p. 13; Smith, art. 13; Mathews, p. 18 |  |
| rayon de courbure |  | radius of curvature | Hermite, Picard | Goursat I; Goursat I, Eisenhart, Chlee |  |
| reste |  | remainder | Sylvester, Lindelöf | Goursat I, Whittaker–Watson |  |
| réduite | of a continued fraction | convergent | Sylvester, Dirichlet II, Hermite | Chrystal | different meanings; Sylvester also 'reduced generating fraction', his own |
| réduite | an equation obtained by reduction | reduced equation | Galois | Dickson 1903, p. 6 (resolvent) | different meanings |
| résidu |  | residue | Sylvester, Eisenstein, Hermite, Lindelöf | Of a congruence; Goursat II, Hancock, Whittaker–Watson; Whittaker–Watson, Goursat II |  |
| résidu quadratique |  | quadratic residue | Dirichlet I, Galois | Mathews, p. 32 |  |
| résoluble par radicaux |  | solvable by radicals | Abel, Galois | Dickson, p. 33; Dickson 1903, p. 31 |  |
| second membre |  | right-hand side | Hermite, Picard | Goursat I; Whittaker and Watson | **made one** |
| second) |  | right-hand side | Abel, Lindelöf | Goursat I | an entry split at a comma |
| sens direct | the sense of rotation from Ox to Oy; on a surface, from left to right for an observer standing on the normal | direct sense | Lindelöf, Picard | Harkness and Morley 1893, as cited in the glossary of Picard | **made one**; counterclockwise in the usual figure. Picard calls it, in the plane, his positive sense (sens positif), which stays 'positive sense': with one English word for both his sentence that joins them would say nothing; Goursat's English has 'positive sense' |
| simplement connexe |  | simply connected | Lindelöf, Poincaré | Harkness–Morley 1893, Forsyth; Forsyth 1893, Harkness–Morley 1893 |  |
| substitution |  | substitution | Galois, Hermite | Dickson 1903, p. 10; Goursat I, Baker |  |
| substitution linéaire |  | linear substitution | Galois, Picard | Netto, p. 153; Forsyth 1893, Forsyth IV, Chlee. now projective transformation, Möbius transformation |  |
| suite |  | sequence | Sylvester, Lindelöf | Goursat II, Whittaker–Watson |  |
| système de résidus |  | system of residues | Dirichlet I, Eisenstein |  |  |
| série |  | series | Sylvester, Kummer | Whittaker and Watson, p. 12 (limit) |  |
| terme général |  | general term | Sylvester, Dirichlet I |  |  |
| transcendante |  | transcendental function | Abel, Picard | Hancock, p. 373; Whittaker–Watson, Forsyth 1893, Goursat I. Picard uses the adjective as a noun |  |
| transformée |  | transformed equation | Galois | Burnside and Panton, p. 61 | different meanings |
| transformée |  | Laplace transform | Poincaré | Ince | different meanings |
| troisième espèce |  | third kind | Abel, Dirichlet I | Hancock, p. 187; The kinds are distinguished by the greatest common divisor of a, 2b and c, with that of a, b and c taken to be |  |
| unité |  | unit | Dedekind, Ideals, Kummer | Reid, p. 8; Smith, art. 42 |  |
| unité complexe |  | complex unit | Eisenstein, Kummer | Smith, art. 42 |  |
| voisinage |  | neighborhood | Lindelöf, EGA and SGA | Goursat II, Hancock; level 1 (canonical translation / his own text) |  |
| équation |  | equation | Eisenstein, Lindelöf | the author’s choice of word is kept |  |
| équation aux différences finies |  | equation in finite differences | Sylvester | his own English | the author's own word |
| équation aux différences finies |  | finite difference equation | Poincaré | Whittaker and Watson; Ince | different meanings; today: difference equation |
| équation aux différences partielles |  | partial differential equation | Dirichlet I, Hermite, Poincaré | Goursat I, Whittaker–Watson, Routh; the older French name; Goursat I, Forsyth II, Ince. he also writes aux dérivées partielles |  |
| équation auxiliaire |  | auxiliary equation | Abel, Galois | Netto, p. 272 |  |
| équation binôme |  | binomial equation | Dirichlet I, Galois | Dickson 1903, p. 31 |  |
| équation irréductible |  | irreducible equation | Abel, Galois | Dickson, p. 46; Netto, p. 177; Netto, p. 175 |  |
| équation modulaire |  | modular equation | Abel, Galois | Cayley, p. 167; Cayley, p. 172 |  |
| équivalence propre |  | proper equivalence | Dirichlet I, Dirichlet II | Smith; Mathews | properly equivalent |
