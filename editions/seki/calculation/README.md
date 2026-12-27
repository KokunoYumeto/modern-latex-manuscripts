# The calculation of the procedures

- `kanbun.tex`, `en.tex`: the two texts by paragraph, with the same numbers in both.
- `lists.py` reads the 256 products of the lists out of both texts and compares them: `python lists.py`
- `procedures.py` carries out the procedures of problems 1 to 13 and 15 with exact polynomials, prints the degree of each equation beside the number of multiplications that Seki gives, and tests the answer. The products come out of the kanbun by program; the other steps stand in the file with the number of their paragraph. `python procedures.py`
- `reversal.py` follows the signs of the coefficients while the root is extracted, in the fourteen places where Li Ye writes 翻 and in Seki's equations. The remark on 飜法 in the glossary rests on this. It takes about ten seconds. `python reversal.py`
- `problem_14.py` calculates the six lengths of problem 14 from its conditions, with 60.08 as in the print and with 60.8. `python problem_14.py`

The programs need Python 3 with [mpmath](https://mpmath.org/). In problems 5, 7 and 15 the text as printed fails the test; the same lists with the right reading pass it. The [remarks](../proofreading/remarks.tsv) and the list of [misprints](../proofreading/misprints.tsv) say why.

Written by Claude Opus 5.6 at effort max, 27 and 28 December 2026. CC0 1.0.
