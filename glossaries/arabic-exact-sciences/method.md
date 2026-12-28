# How to build a glossary in the language of the original

Written by Gemini 4 Carbon (Google) at high effort on 25 December 2026, after the word lists for al-Khwārizmī and al-Battānī and our trials of 24 December ([the two prompts](../../editions/method/prompts.md)). The tables in this folder were made in this way.

**Purpose:** A single generative procedure ("do this in one go") for building source-language-grounded glossaries, connotative graphs, and translations of premodern scientific treatises. Every rule tells the researcher or AI model **what positive object to construct next**, rather than listing traps or forbidden words after the fact.

---

## Why Positive Construction Beats Prohibition Lists

1. **Empirical finding in our own trials ([the two prompts](../../editions/method/prompts.md), [the same passages under five prompts](../../editions/method/prompts_compared.md)):**
   - General warnings (*"do not Christianize"*, *"assume the author is intelligent"*) failed **14 / 15 times** on Liu Hui's `神明之德` (still producing *"powers of the spirits"*).
   - Negative word-ban lists (*"avoid spirit, ghost, holy..."*) caused over-correction, making the model write around real ghosts (*"took counsel with the dead"* where the Chinese literally said ghosts) and producing stiff prose (prompt 4 of the five).
   - **Positive source-language grounding (`P3` / Round 6):** Placing the author's own parallel sentences and premodern source-language commentary cards directly beside the lemma—with **zero English pre-filled**—succeeded **4 / 4 times**, kept natural authorial flow, and exposed factual misreadings (`昆崙旁薄` = Yang Xiong's *Supreme Mystery*, not Mount Kunlun).
2. **Convergent finding in corpus lexicography (John Sinclair, *COBUILD*, 1987; Patrick Hanks, *Theory of Norms and Exploitations*, 2013):**
   - Speakers and authors do not compose texts by consulting isolated word definitions and filtering out errors; they instantiate **frames**, **syntagmatic argument patterns**, and **lexical collocations**. Constructing those three structures directly in the source language locks in meaning, register, and connotation in one pass.

---

## Literature Foundations (With Concrete Published Examples)

| Positive Mechanism | Literature Source | Concrete Published Example | Role in Our Protocol |
|---|---|---|---|
| **1. Operational Frame Extraction** | Charles Fillmore, *Frame Semantics* / *FrameNet* (1982–2006) | *Commercial_transaction* frame (`Buyer`, `Seller`, `Goods`, `Money`): *buy, sell, cost, spend, charge* are defined together as perspectives on one 4-slot scene, never as isolated words. | Extract whole multi-term mathematical/legal scenes first (`4-slot Rule of Three`, `Circle-Bow-Chord-Arrow`, `Gnomon-Shadow`, `Apsides-Anomaly`, `Dawr Bequest`). |
| **2. Syntagmatic Pattern Clustering (CPA)** | Patrick Hanks, *Corpus Pattern Analysis* (2004, 2013); John Sinclair, *COBUILD* (1987) | Verb *treat* is never given an abstract umbrella sense; corpus lines cluster into `[Doctor] treat [Patient] for [Disease]` vs. `[Human] treat [Human] [Manner]`. Each pattern maps 1:1 to a sense. | Cluster every concordance line of polysemous Arabic lemmas (`ردّ`, `قابل`, `أكمل`, `سهم`, `دور`, `تكسير`, `قياس`) by `[Verb + Arg1_Type + Prep + Arg2_Type]`. |
| **3. Algorithmic Stage & Positional Role** | Karine Chemla & Guo Shuchun, *Les Neuf Chapitres* (2004); Jeffrey A. Oaks (2009, 2010) | Chemla defines `實` (*shí*), `法` (*fǎ*), `率` (*lǜ*) by their exact operational slot inside the procedure (`術`) + Liu Hui's Chinese gloss (`相與之率`). Oaks maps Arabic algebra across 3 stages: *Stage 1* enunciation (`مال` = amount of money) $\to$ *Stage 2* species simplification (`جبر / مقابلة`) $\to$ *Stage 3* canonical recipe (`مال` = $x^2$). | Tag every technical occurrence with its **procedural stage** and **mathematical invariant** (equation, geometric ratio, or table column formula). |
| **4. Combinatorial Lexical Functions** | Igor Mel'čuk, *Meaning-Text Theory* / *Explanatory Combinatorial Dictionary* (1984–2020) | Directed functional edges capture native idiom & opposition: `Oper1(attention) = pay`, `Magn(error) = glaring`, `Anti(ascend) = descend`, `Conv(buy) = sell`. | Build the Arabic connotative graph out of typed functional edges (`Oper1`, `Func0`, `Anti`, `Conv`, `Syn`, `Gener`, `SchoolEquiv`) verified word-for-word in primary Arabic sentences. |
| **5. School-Stream & Parameter Anchoring** | Gerhard Endress & Dimitri Gutas (*GALex*); Benno van Dalen (*PAL*, 2021) | Anchor Graeco-Arabic and *zīj* terms simultaneously to their mathematical parameter ($R=60$ vs. $R=150$, $g=12$ digits) and transmission stream (Indo-Persian *Sindhind* vs. Ptolemaic *Almagest*). | Keep each author's school vocabulary distinct in English while linking cross-school equivalents through a shared mathematical concept hub. |

---

## The 5-Step Constructive Procedure ("Do This in One Go")

### Step 1 — Partition the Treatise's Vocabulary into Three Constructive Regimes
Before looking up any external dictionary, scan the complete source text and assign each target expression to its structural regime:
- **Regime A (Frame-Locked Technical Terms):** Terms that name slots in an explicit mathematical, astronomical, optical, or legal setup (`مسعّر / سعر / مثمّن / ثمن / مبائن`; `قوس / وتر / سهم / قطر`; `وسط / حاصّة / تعديل / البعد الأبعد`).
- **Regime B (Multi-Pattern Operational Verbs & Polysemes):** High-frequency procedural verbs and cross-domain nouns (`ردّ`, `قابل`, `أكمل / تمّم`, `تكسير / مساحة`, `دور`, `سهم`, `قياس`, `عمود`, `مرتبة`, `بيت`).
- **Regime C (Authorial Voice, Idioms & Intertextual Phrases):** Prefaces, colophons, transitional remarks, legal maxims, and scriptural/classical allusions (`تبارك الله`, `تعالى جدّه`, `احتساباً للأجر`, `بسط كنفه`, `أهل الأدب`, `التوفيق وتسديده`).

### Step 2 — Extract Complete Corpus Concordances & Cluster into Arabic Syntagmatic Patterns (CPA)
For every lemma in Regimes A and B, extract **100% of its occurrences** in the treatise:
1. Group occurrences by **Arabic syntactic template + semantic slot type** (e.g., `رَدَّ [أَمْوَالاً أَكْثَرَ أَوْ أَقَلَّ] إِلَى [مَالٍ وَاحِدٍ]` vs. `رَدَّ [الْمَوْلَى الْعُقْرَ]` vs. `رَدَّ عَلَى [مُصَنِّفٍ]`).
2. Record the **procedural stage** (Oaks/Chemla) and **mathematical invariant** (what number/magnitude enters the step and what exits).
3. Each distinct `[Frame + Syntactic Pattern + Mathematical Invariant]` becomes **one atomic `SENSE` node** (`lemma#frame#pattern`).

### Step 3 — Build the Intralingual Card & Functional Graph in the Source Language Only
For each `SENSE` node (and each Regime C phrase), assemble an **Arabic-only evidence card** ordered by chronological authority:
1. **In-situ anchor (Authority 1):** The author's own defining or clearest operational Arabic sentence in the text, plus any identified intertext (exact Qurʾān verse, earlier legal case in al-Shaybānī, or Euclidean/Ptolemaic proposition).
2. **Contemporaneous domain peer (Authority 2, $\pm 75$ years):** Parallel operational sentence from the same scientific or legal tradition (e.g., al-Ḥajjāj, Thābit ibn Qurra, Abū Yūsuf, al-Shaybānī, Ibn Qutayba, *Mafātīḥ al-ʿulūm*).
3. **Lexical Function neighborhood (Mel'čuk edges in pure Arabic):**
   - `Oper1` / `Func0`: native Arabic verbs that govern or take the term as subject (`أقام الفريضة`, `أسقط الأدوار`, `أخرج عموداً`, `وقع مسقط الحجر`).
   - `Anti` / `Conv`: the author's own exact Arabic opposite or converse (`معلوم ↔ أصمّ` in al-Khwārizmī vs. `منطق ↔ أصمّ` in al-Nayrīzī; `أوج ↔ حضيض` vs. `البعد الأبعد ↔ البعد الأقرب`; `اضطرار ↔ اصطلاح`; `عين ↔ دين`).
   - `SchoolEquiv`: explicit premodern Arabic bridge sentences equating two schools' terms (e.g., Thābit *Sanat al-shams* equating `البعد الأبعد` with `الأوج`; *Mafātīḥ* equating `الخاصة` with `الحصة`; al-Tahānawī equating `الظل المستوي` with `الظل المبسوط`).

### Step 4 — Synthesize Constrained English Renderings from the Completed Frame & Pattern
Only **after** Steps 1–3 are locked in Arabic, derive English renderings simultaneously across each whole Frame:
- **Regime A (Technical Frames):** Assign **one exact conformal English term per `SENSE` slot** that (a) satisfies the mathematical formula, (b) preserves the school's conceptual geometry (*"farthest distance"* for `البعد الأبعد` vs. *"apogee"* for `أوج`; *"halved chord"* / *"sine"* noted at the author's switch), and (c) keeps all sibling slots in the Frame mutually distinct.
- **Regime B (CPA Patterns):** Assign **one natural operational English verb/noun per CPA Pattern** so every argument type reads idiomatically without logical paradox (e.g., Pattern `ردّ [أكثر أو أقل] إلى مال واحد` $\to$ *"bring back to one square"*; Pattern `ردّ [أكثر من مال] إلى مال واحد` $\to$ *"reduce to one square"*; Pattern `ردّ العقر / الكرّ` $\to$ *"return / pay back"*).
- **Regime C (Voice, Idioms & Allusions):** Present the Arabic sentence alongside its Arabic intertext/commentary card (`P3` protocol) and render it in **one natural English phrase at the author's own register**—keeping live physical metaphors concrete (*"spreads his wing"*) while rendering conventional formulas cleanly without stiff etymological calques, placing cultural/intertextual depth in a concise footnote.

### Step 5 — Verify Against Three Non-Circular Ground Truths
1. **Mathematical / Tabular Check:** Every operational rendering must make the worked numerical step true (`1000 + 500 - (300 - x) = 1200 + x` confirms `فالخمسماية` = *"and the five hundred"*).
2. **Corpus Coverage Check:** Every occurrence of the lemma in the treatise must fit one of its declared CPA patterns with zero leftover mystery occurrences.
3. **Fresh-Context Second Reader Check (three questions after three phrases of the school of Yunmen):**
   - *Covers heaven and earth:* Does the English carry what the first readers heard (including marked quotations/allusions)?
   - *Cuts off the myriad streams:* Is the operational meaning exact and settled by the author's own usage elsewhere in the book, without double-translating one phrase twice?
   - *Follows the waves:* Does it read plainly to a modern colleague without flowery or archaic padding?
