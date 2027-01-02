# Translation Production-Line Register: What to Look For, Effort Routing, and Cheapest Catching Steps

Compiled on 2 January 2027 by `Google Gemini 4 Carbon at high effort` (with `Google Gemini Helium at high effort` corpus farmers and `Google Gemini Helium at extra high effort` blind/second-reader audits), integrating `Claude Opus 5.6 at effort max` (Fork 2)'s 2,079-repair analysis of the Ukrainian and Punjabi *Open Logic Text* drafts (`newlang/error_types.py`, `LESSONS.md`, `logicwords.py`, `termcheck.py`), the 5-model blind reader benchmark (`newlang/cheap_20270102/`), all 23 *Open Logic* language dossiers (`WHAT_WE_HAVE/olp_languages/*.md` and `carry/w31/`), the 40-course Indonesian & 5-volume Simplified Chinese textbook audits (`Documents_bulk/indonesian_quality_20261223/`, `CONFLICT_DECISIONS_479.tsv`, `pilot_helium_20270102/`, `id_helium_retranslations_20270102/`), and historical/non-Western mathematical edition audits (*Emmy Noether* `id`/`vi`/`tr`, `VOICE.md`, `checks_20261224/reader_effort/`, `NOTES_FOR_AN_EDITION.md`, `decolonize_20261229/STANDARD.md`).

- **Machine-readable master table (`176` concrete, non-redundant failure modes):** `WHAT_WE_HAVE/TRANSLATION_WHAT_TO_LOOK_FOR.tsv` (`OLP-01`–`OLP-72`, `TB-01`–`TB-52`, `HV-01`–`HV-52`).
- **Public GitHub copies (host-path-scrubbed):** `KokunoYumeto/modern-latex-manuscripts` (`editions/method/what-to-look-for.md`, `editions/method/what_to_look_for.tsv`) and `KokunoYumeto/program-matematika-indonesia` (`docs/data/translation-qa-v1/README.md`, `docs/data/translation-qa-v1/what_to_look_for.tsv`).

---

## 1. Empirical Error Distribution & Why Each Production Step Exists

Under strict instructions (`VOICE.md` + formula extraction), **models almost never rewrite or omit whole ideas (~1%); they swap single words — and single logic words or polysemous nouns silently invert theorems.**

### A. Token-Level Share of All 2,079 Recorded Repairs Across Full Ukrainian & Punjabi *Open Logic* Drafts (`error_types.py`, `Claude Opus 5.6 at effort max`, 2 Jan 2027)

Both drafts already had ~1,500 glossary terms, fixed phrases, notation rules, and script-preserved formulas (`GPT-6.2 Sol at reasoning effort max`), yet one full reading beside the English still found ~`180` meaning changes in Ukrainian (~`25` wrong/invertible logic statements) and ~`600` in Punjabi (~`150` wrong/invertible logic statements):

| Error Class in First Translation | Share of 2,079 Repairs | Why Glossary Alone Misses It |
|---|---:|---|
| **Small logic words** (`every`/`some`, `only`/`if`/`iff`, `not`, `at least`/`at most`, `can`/`must`, what `"it"` points to) | **33%** | Scope, attachment, and polarity (`"not necessarily"` -> `"necessarily not"`, `"at least one"` -> `"at most one"`, `"must be verified"` -> `"can be justified"`). |
| **Grammar, inflection, agreement & spelling** | **32%** | Morphological interaction around macros/tokens (`!![obl]{...}`, gender of `\olref`, direct vs. oblique before postposition, bound case suffixes after `$x$`). |
| **Non-glossary word used where a glossary entry existed** (or ordinary math noun missing from glossary) | **15%** | High-frequency ordinary nouns (*bracket, clause, occurrence, entails*) omitted when building a glossary from "hard" words only, or contrasting pairs collapsing when only one member appears in a chunk. |
| **Fluent wrong lexeme changing the concept** | **13%** | Context-sensitive swaps (`"set"` for `"function"`, `"sentence"` for `"term"`, `"extends Q"` -> `"larger than Q"`, `"has a normal form"` for `"is in normal form"`, `"ausgeschlossen"` -> `"tertutup"`). |
| **Small degree, frequency & hedge words** (`quite`, `perhaps`, `probably`, `usually`, `somewhat`, `arbitrarily`) | **6%** | Silently dropped (`"probably"`, `"somewhat more general"`) or hardened (`"arbitrarily short"` -> `"sekecil mungkin"` = minimum). |
| **Clause or step added or omitted** | **1%** | Rare under explicit fidelity rules; occurs mainly at display-math seams or short transition sentences. |

### B. Distinct Defect-Class Distribution Across All `176` Harvested Failure Modes

| Production-Line Step | Cost per Book | OLP (`72`) | Textbooks (`52`) | Historical & Voice (`52`) | Total (`176`) | Share |
|---|---|---:|---:|---:|---:|---:|
| **`0_groundwork_glossary`** (pre-translation glossary, connotation check, uncovered nouns, token config) | Paid once per language | 8 | 13 | 9 | **30** | **17.0%** |
| **`1_prompt_instruction`** (`VOICE.md` + target-language exactness rules) | `$0` marginal | 5 | 4 | 12 | **21** | **11.9%** |
| **`2_free_script`** (deterministic Python/AST/regex/parity checkers) | **`$0` (0 tokens)** | 40 | 22 | 14 | **76** | **43.2%** |
| **`3_fresh_reader`** (1 short-context reader pass + logic-word checklist) | Affordable compute pool | 13 | 11 | 16 | **40** | **22.7%** |
| **`4_visual_pdf_gate`** (compiled PDF geometry, bidi, engine, `@alt`-vs-bitmap) | Minutes per release | 6 | 2 | 1 | **9** | **5.1%** |

---

## 2. Empirical Model & Effort Calibration (Translation + Reader Benchmarks, 2 Jan 2027)

### A. Blind 5-Model Reader Benchmark (`newlang/cheap_20270102/`, Scored by `Claude Opus 5.6 at effort max`)

Eight first-draft portions (`uk` 1–4 and `pa` 1–4, known ground-truth errors from December whole readings) were read by fresh isolated single-portion sub-agents (`~54–78 KB` per portion):

| Reader Model & Effort (with `CHECKLIST_BRIEF.md`) | Ukrainian (`uk`): Found / Serious | Punjabi (`pa`): Found / Serious | Median Time / Portion |
|---|---|---|---|
| **`Google Gemini Helium at extra high effort`** (`gemini-helium-xhigh`) | **16 of 30 / 13 of 14** | **27 of 55 / 11 of 14** | ~129 s |
| **`Google Gemini Helium at high effort`** (`gemini-helium-high`) | **16 of 30 / 13 of 14** | **22 of 55 / 10 of 14** | ~91 s |
| `Claude Sonnet 5.6 at effort medium` | 14 of 30 / 11 of 14 | 21 of 55 / 11 of 14 | ~60–110 s |
| `Claude Opus 5.6 at effort low` | not tested | 18 of 55 / 11 of 14 | ~71 s (plain: `13/57`, `11/14`) |
| `Claude Haiku 5.5 at effort medium` | 8 of 30 / 7 of 14 | 9 of 55 / 8 of 14 | <60 s (plain `uk`: `6/30`, `pa`: `4/57`) |

*(Without the checklist, plain reading `Sonnet medium` scored `12/30` on `uk` and `13/57` [`9/14` serious] on `pa`.)*

### B. Effort-Selection Rule by Language Training-Data Abundance & Structural Distance

1. **Checklist > Plain Reading, and Fresh Short Context > Resumed Long Context:**
   - Forcing the reader to write down the target counterpart of every extracted English logic word (`CHECKLIST_BRIEF.md`) lifts recall sharply on non-Western languages (`Sonnet pa`: `13` -> `21`; `Helium XHigh pa`: **`27 / 55`**) and even caught real translation errors that `Claude Opus 5.6 at effort max` missed during the expensive December full reading (e.g., `"must be verified"` weakened to `"можна було обґрунтувати"` / `"could be justified"`).
   - Every portion (`40–75 KB`) gets a **fresh sub-agent** (`1` read, `1` write) so context never accumulates quadratically.
2. **Where `High` Suffices vs. Where `Extra High` Pays Off (`Google Gemini Helium`):**
   - **High-abundance Western / SVO academic pairs** (e.g. EN/DE -> Ukrainian, Indonesian, Spanish, French, Dutch): **`Google Gemini Helium at high effort`** ties `extra high effort` (`16/30` & `13/14` serious on `uk` checklist; `0/465` math-segment diffs and Grade-`A` prose on EN/DE -> `id` pilot).
   - **Lower-abundance, non-Western, SOV/postpositional, dense CJK, or newly standardized mathematical registers** (e.g. Punjabi Gurmukhi/Shahmukhi, Swahili, Pashto, Urdu, Indic languages, dense Chinese -> Indonesian `Li Wenwei` algebra, 1920s German `Noether`): **`Google Gemini Helium at extra high effort`** provides a measurable jump (`27/55` vs `22/55` on Punjabi; zero antecedent/register stiffness on dense Chinese/1921 German) for only ~35% more output tokens (~`129s` vs ~`91s` per portion).
   - **Never use `Medium` effort (`gemini-helium-medium` or `Haiku medium`) for dense formula translation or sole reading:** `gemini-helium-medium` swapped `6` adjacent formula pairs (`12` sequence diffs) on `239`-formula Chinese algebra while keeping the formula multiset identical, and `Haiku medium` missed half of all serious errors even in Ukrainian (`7/14`).
3. **Open Caveat — Cross-Family vs. Self-Check (`OLP-72`):**
   - The `uk` and `pa` drafts were generated by `GPT-6.2 Sol`, so `Helium` was checking another model family. When `Helium` also generates the draft (starting with the Swahili trial, followed by Japanese/Korean/Polish/Russian), calibrate with planted errors read by both `Helium (XHigh)` and `Claude Sonnet 5.6` to verify `Helium` catches its own lexical habits.

---

## 3. Stage-by-Stage Production Checklist ("What to Look For")

### Stage 0 — Pre-Translation Groundwork & Glossary (`0_groundwork_glossary`)
1. **Prior-translation search first (`HV-52`):** Run `python -B -X utf8 claude_tools/earlier_work.py` + target-language web search and write `EARLIER_WORK.tsv` before sending the first translation request.
2. **Real textbook/dictionary attestation + Unprimed-reader connotation column (`OLP-70`):**
   - Never populate glossary terms from a model's unverified memory (e.g., guessing Swahili *halali* for logical *valid*). Attest every key term against published school/university textbooks, official terminologies, or dictionaries.
   - For newly standardized or non-Western mathematical registers, add a mandatory column: **"What does this word suggest to a speaker who hasn't seen the English?"** If it suggests religious law, the mosque/church, colonial hierarchy, or a distracting everyday physical object, either replace it with an attested neutral term or pair it with a clear explanation at first defining use.
3. **Uncovered ordinary math nouns (`OLP-01`):** Run `newlang/uncovered.py` over the source corpus so frequent structural nouns (*bracket, expression, clause, occurrence, entails, minimal element, strong induction, arbitrary, unique, single*) are pinned in `TERMS.tsv` before Wave 1.
4. **Domain-split polysemy & contrasting pairs (`TB-01`–`TB-05`, `TB-13`–`TB-16`, `HV-10`, `HV-16`, `HV-17`, `OLP-08`):**
   - Pin contrasting pairs together so chunks with only one member never collapse them: `field` (algebra `lapangan` vs. vector/scalar `medan` vs. geometry `bidang` — including `"algebraically closed field" -> "lapangan tertutup secara aljabar"`), `sheaf` (`berkas`) vs. `bundle` (`bundel`), `teilerfremd` (`koprima`) vs. `relativprim` (`relatif prima`), `order` (group/ODE `orde` vs. partial order `urutan` vs. ring order `tatanan`/`trật tự`/`düzen`), `range` (function `daerah hasil` vs. statistics `jangkauan`), `Ableitung` (`penurunan` derivation vs. `turunan` derivative), `center of mass / gravity / centroid` (`质心 / 重心 / 形心`), and OLP `proof` vs. `derivation` in `*-config.sty`.
5. **Inflected forms & mass nouns (`OLP-07`, `OLP-37`):** Populate all 4 forms (`dir/obl x sg/pl`) for counted nouns in inflected/postpositional languages (`pa, hi, ur, gu, mr, uk, ar, fa`) and mark mass nouns so models do not invent bogus plurals (`ਵਰਤੋਂਆਂ` for `"occurrences"`).
6. **Safe glossary explanation header (`OLP-03`):** Head explanation columns `"how it can be said where the source defines the word; never added where it does not"` so definitions never leak into non-defining prose.
7. **Colonial/ecclesiastical & non-Western primary-quote audit (`OLP-06`, `HV-45`–`HV-50`):** Strip missionary/colonial defaults (*gods and demons, Heaven, saint, dowry, paganus, barbarians*) via primary-language witness quotes (`oldwords.py`, `decolonize_20261229/STANDARD.md`) while preserving valid technical terms (*pulverizer, declination, parallax*).
8. **Everyday-language register contract (`OLP-35`, `OLP-36`):** Everyday editions (`nl-gewoon`, `hi-bolchal`, `ur`) teach academic terms along the way in familiar spoken language; they are **never** shorter, simplified, or plain-language abridgments (`claude_tools/everyday_words.py`).

### Stage 1 — Prompt & Chunking Rules (`1_prompt_instruction`)
1. **24 Dec `VOICE.md` prompt without sample sentences (`HV-32`, `HV-33`, `HV-38`, `TB-35`):** Never ask for `"scholarly"` prose, never include sample translated sentences in the prompt, and translate prefaces/introductions/remarks as whole paragraphs without micro-unit cuts.
2. **Exactness block (`"EXACT IN EVERY SENTENCE"`, `OLP-15`, `OLP-19`, `OLP-20`, `OLP-22`, `TB-25`, `HV-07`):**
   - `"not all / not every / not both"` != `"all ... not"` (which means `"none / neither"`).
   - `"not necessarily"` != `"necessarily not"`; `"not absolutely necessary"` != `"absolutely not necessary"`.
   - `"if any of these fails"` != `"if none of these holds"`.
   - `"arbitrarily small / short"` = `"as small as desired"` (`sekecil yang dikehendaki`), NEVER `"as small as possible"` (`sekecil mungkin` = minimum).
   - `"is in normal form"` != `"has a normal form"`; deductive `"must"` != `"can be justified"` or `"ought"`; mathematical `"in general"` = `"in all cases"`, NEVER `"roughly"`.
   - Comparatives (`"more complicated"`, `"more general"`, `"lehrreicher"`) keep their comparative marker.
3. **Source-preservation honesty (`OLP-55`, `TB-49`, `HV-24`–`HV-26`):** Translate upstream mathematical/bibliographic typos faithfully in diplomatic/base layers and report them separately in `SLIPS.tsv` / `ERRATA_CANDIDATES.jsonl`; preserve third-language mottos and cited paper titles verbatim.

### Stage 2 — Zero-Token Automated Post-Scripts (`2_free_script`)
Run deterministic scripts automatically on every draft **before** launching Stage 3 readers:

| Check | Existing Script(s) | Mandatory Extensions |
|---|---|---|
| **Strict sequence-ordered formula parity** | `verify_id.py` (`math_segments` + `split_notes`), `reg/pipe.py join`, `carry/w31/check31.py`, `core_builder.py` | **Never rely on multiset formula counts** (`Medium` swapped 6 formula pairs on `S7_li_d70.tex` with `0` multiset diff). Include footnote-nested math (`TB-23`, `TB-24`). |
| **Untranslated prose inside inline math & attributes** | `newlang/answer.py`, `verify_id.py` (`GERMAN_IN_TEXTBOX`), `core_builder.py` | Scan `\text{...}`, `\mbox{...}`, `\emph{...}`, `<m:mtext>`, `@alt`, `@summary`, `@aria-label`, and `{.source-locator}` (`OLP-44`, `TB-37`, `TB-41`, `HV-30`). |
| **Paragraph-aligned small logic-word counter** | `newlang/logicwords.py` (`iff`, `most`, `least`, `exactly`) | Add **`only`** and **affixal negations** (`non-`, `un-`, `in-`, `less`) — `4 / 5` missed planted errors in Urdu were a dropped `"only"` (`OLP-18`). |
| **Glossary stem share & competing-term scan** | `newlang/termcheck.py`, `fork2/termscan.py`, `terms_compete.py`, `unify.py` | Add source-anchored contrasting-pair checks (`teilerfremd` -> `koprima`, `HV-16`) and reject UUID/placeholder/domain-contradicting glossary rows (`TB-01`, `TB-11`). |
| **Swallowed spaces, `%` seams, `U+2424`, & curly-quote primes** | `fork2/percent.py`, `fork2/typo_scan.py`, `fork2/quotes.py` | Regex for `\\[A-Za-z]+` followed by non-ASCII letters (`OLP-45`), `␤` `U+2424` (`OLP-49`), translator meta-leaks (`"source writes"`, `OLP-26`), and `“` replacing double prime `''` in math (`HV-28`). |
| **Token/postposition/gender/plural agreement** | `fork2/agreecodes.py`, `agreemod.py`, `agreeverb.py`, `plurals.py`, `oblique.py`, `plainoblique.py`, `mr_oblique.py` | Add `NOCODES` `\usetoken`/`\printtoken`/`\article` check (`OLP-46`), human plural `para` before `$x$` (`HV-15`), bound case-suffix attachment (`te`, `tr`, `mr`, `OLP-43`), and Romance/Arabic elision (`OLP-41`). |
| **Duplicate / clipped sentence & length-ratio outliers** | `fork2/twice.py`, `addedtwice.py`, `neartwice.py`, `ratio4.py`, `plain/lost_20270102.py`, `answer.py` | Flag `<0.80x` or `>1.25x` median length ratio and excess `(English term)` parenthetical glosses (`OLP-27`, `OLP-52`). |
| **Protected-range AST terminology & calque linter** | `apply_id_term_repairs.py` (`LaTeX`, `Markdown`, `CNXML`), `evaluate_helium_pilot.py` (`CALQUES_RE`) | Mask code blocks, `\inlinecode`, labels/refs/URLs, Pandoc `{#...}` anchors, Lean 4 code tokens, and cited titles; flag calques (`di mana` non-locative, `karena ... maka ...`, `baik ... maupun ... keduanya`, `VOICE.md` dead words) (`TB-31`–`TB-36`, `HV-35`). |
| **Metadata, author-name, config, & MIME/push hygiene** | `fork2/check_min4.py`, `linkcheck.py`, `everyday_words.py`, `merge_and_push_id_repos.py` | Verify `\setOLPauthor` stays untransliterated (`OLP-54`), `*-config.sty` keeps all textbook token overrides (`OLP-09`), Markdown path matches YAML `language:` (`TB-38`), CNXML `@mime-type` matches `.png`/`.jpg` (`TB-48`), whole-block tuple TM seeding (never isolated 1–4-word fragment seeding across `<m:math>` boundaries, `TB-53`), and `0` BOM/CRLF/host-path/Zenodo leaks (`TB-52`). |

### Stage 3 — Single Fresh-Context `Helium` Checklist Reader (`3_fresh_reader`)
Each 40–75 KB chunk goes to a fresh `Google Gemini Helium` instance (`high` for abundant SVO European/Latin-script languages; `extra high` for SOV/postpositional, non-Western, CJK, or low-resource languages) using `CHECKLIST_BRIEF.md` **plus the new attachment-target rule (`OLP-71`)**:
1. **Counterpart + Attachment-Target Check (`CHECKLIST_BRIEF.md` + `OLP-71`):**
   - Map every small logic word (`not`, `every`, `any`, `some`, `at least`, `at most`, `only`, `if`, `only if`, `iff`, `can`, `must`, `would`, `in general`, `uniquely`, `single`) to its target-language word, **AND verify what exact noun, predicate, or clause that small word modifies** (closing the 3 serious Punjabi attachment errors that every model missed when checking word presence alone!).
2. **Known Planted-Error Blind Spots (`TB-19`, `TB-20`, `HV-42`, `HV-43`):**
   - Quantifiers inside questions (`"are every two draws independent?"` weakened to generic `"is a draw independent?"`, `#54`).
   - `and`/`or` swaps inside loose narrative lists (`#76`).
   - Polarity flips inside embedded Latin/third-language phrases (`numero terminorum infinitarum` -> `"finitely many terms"`, Dirichlet II `P0862`).
   - Two-object pronoun antecedents (`it`, `the former/latter`, `celles-ci`, `di dalamnya` right after `$K := \mathrm{Frac}(R)$`).
3. **Concept-Swapping Nouns & False Friends (`OLP-30`, `OLP-31`, `HV-01`–`HV-14`):**
   - `term` != `formula` != `sentence`; `set` != `function` != `sequence`; `derivable` != `entailed`; `extends Q` != `larger than Q`; `uniquely determined` != `in the same way` (`ਇੱਕੋ ਤਰ੍ਹਾਂ`); `means` != `defines`; `Proof of Lemma X` != `proof by Lemma X`.
   - Historical European false friends: DE `ausgeschlossen` (excluded != closed), `n-reihig` ($n \times n$ order $n$ != $n$-row), `fest lassen` (leave fixed != define), `Aufl.` (edition != printing), `Unterordnung` (subsumption != merging), `Nullen` (zero coefficients != roots), `Paragraph` (section), `Erklärung` (definition), distributive `bzw.`; IT `conviene` (must/should), `quasi` (as it were).
4. **RTL Inline Equivalence Directions (`OLP-66`):** Swap `"left to right"` / `"right to left"` for inline RTL `$A \leftrightarrow B$` equivalences (first formula sits on the right), keeping displayed equivalences unswapped.
5. **Examples, Jokes, & Accessibility Strings (`OLP-28`, `TB-46`):** Inspect transliterated everyday nouns (`"pug"` -> `ਪੱਗ` `"turban"`) and check CNXML `@aria-label` against copy-pasted adjacent equations.

### Stage 4 — Compiled PDF, Bidi/Engine, & Bitmap Visual Gate (`4_visual_pdf_gate`)
1. **Off-page & RTL Bidi Traces (`OLP-63`, `OLP-64`, `OLP-67`):** `fork2/offpage_words.py` (catches zero-width sideways figures and RTL cover spines drawn off-page with `0` TeX warnings), `fork2/lamalef.py` (`T$\Box$` LTR-touching-math paragraph flip), and `fork2/rtlcond.py` (`\text{...}` mirroring inside RTL display math).
2. **Silent Macro Drops, Logs, & Engine Choice (`OLP-60`, `OLP-61`, `OLP-68`, `OLP-69`):** `fork2/logchk.py` (`0` errors, `0` missing chars, inspect every `>10pt` overfull), `fork2/endmarks.py` (QED count/collision), chapter-summary + glossary-entry + bookmark count parity against upstream, and verified engine (`pdfLaTeX` for 8-bit Palatino `jv/es/id/tr`; `XeLaTeX` where `LuaLaTeX+HarfBuzz` drops Indic copy-text or crashes on colored hyphenation).
3. **Script-Matching Paratext, PDF Document Properties, & Raster Labels (`HV-51`, `TB-47`, `TB-50`, `TB-54`):** Native-script headers, footnotes, callouts, cover/copyright AI model & effort attribution (e.g. Chinese `在 Floris Alderliefste 统筹下生成`, `推理强度：低 / 中等 / 高 / 超高 / 最高 / 极高 (Ultra)`), `pikepdf`-stamped target-language PDF `/Info` + XMP + `/Lang` Document Properties, and numerals inside non-Latin PDF sections (with native-script keys for any reproduced legacy Latin apparatus), plus per-image `qa/{mod}_images.jsonl` tracking for English text baked inside textbook bitmaps.
