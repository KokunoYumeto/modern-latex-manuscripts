# Three-Plane Pre-Translation Glossaries & Compact Book Integration

**1,064 Three-Plane master entries · 1,054 primary-language witness records (`953` digital-corpus / manuscript verified, `101` scan-cited edition references, `0` unverified) · 8 pre-translation prompt bundles across 4 classical languages**

When a model translates Sanskrit, Classical Arabic, Classical Chinese, or Classical Geʿez mathematical, astronomical, and logical texts into English without an explicit pre-translation glossary in context, it frequently defaults to nineteenth-century colonial and missionary dictionary glosses (*satyāṃ devatām* → `"the only true god"`, *codanā / vidhi* → `"command"`, *yajña* → `"sacrifice"`, *ʿuqr* → `"dowry"`, *al-ḥanīf* → `"pagan"`, *shénmíng* 神明 → `"spirits"`, *xìngmìng* 性命 → `"destiny"`), or over-corrects into invented root-etymologies (*deva* → `"the shining ones"`).

This directory provides the unified **pre-translation glossary pipeline** and **compact book-appendix formatter** so that:
1. **Translation starts from settled, frame-disambiguated terms** anchored in original-language definitions *before* any chapter request is sent to a model.
2. **Mathematical editions remain readable and compact:** instead of either bare one-word tables or 150–200-page theological block-quotation dumps, each book's glossary appendix uses a two-column micro-entry layout (`~6–8` pages for a `120–150`-term edition) showing the mathematician *why* each word was chosen, which primary commentator or lexicon defines it, which modern specialist scholarship backs it, and why rejected nineteenth-century glosses fail—while linking directly to the verbatim witness tables here.

See [`SCHEMA_AND_METHOD.md`](SCHEMA_AND_METHOD.md) for the complete Three-Plane specification, including the **Authority vs. Attribution** rule for nineteenth-century sources, the **authorial board-row noun** rule for Chinese root-extraction terms (`從方`, `廉法`, `隅法`), and the **non-sanitization** rule for primary historical, legal, caste, and confessional categories.

---

## 1. Master Glossaries and Verbatim Primary Witness Tables

| Language | Master Glossary | Entries | Verbatim Witness Table | Witnesses | Corpus Scope |
|---|---|---:|---|---:|---|
| **Sanskrit** | [`sanskrit_master_glossary.tsv`](sanskrit_master_glossary.tsv) | 208 | [`sanskrit_witnesses.tsv`](sanskrit_witnesses.tsv) | 359 | Brahmagupta (*Brāhmasphuṭasiddhānta*, *Khaṇḍakhādyaka*), Nīlakaṇṭha (*Āryabhaṭīyabhāṣya*), **Bhāskara I (629 CE + Someśvara)**, **Dharmakīrti (*Pramāṇavārttika* IV.149–286 + Manorathanandin *Vṛtti*)** |
| **Classical Arabic** | [`arabic_master_glossary.tsv`](arabic_master_glossary.tsv) | 283 | [`arabic_witnesses.tsv`](arabic_witnesses.tsv) | 175* | al-Khwārizmī, al-Battānī, al-Bīrūnī (*al-Qānūn al-Masʿūdī*), al-Ṭūsī (*Shakl al-qaṭṭāʿ*), **Jamshīd al-Kāshī (*al-Risāla al-muḥīṭiyya*, 1424)**, **Ibn al-Haytham (*Manāẓir* VI–VII)** |
| **Classical Chinese / Literary Sinitic** | [`chinese_master_glossary.tsv`](chinese_master_glossary.tsv) | 523 | [`chinese_witnesses.tsv`](chinese_witnesses.tsv) | 470 | *Nine Chapters* + Liu Hui + Li Chunfeng + Li Ji (*Yinyi*), *Xiahou Yang*, *Master Sun*, Li Ye (*Ceyuan haijing*), Qin Jiushao (*Shushu jiuzhang*), Zhu Shijie (*Suanxue qimeng*), Seki Takakazu, Choi Seok-jeong (*Gusuryak*), **Zu Chongzhi (*Daming li*, 462 CE)**, ***Chiljeongsan nae-oepyeon* (1444)**, **Minggatu (*Geyuan milü jiefa*, 1774)** |
| **Classical Geʿez** | [`geez_master_glossary.tsv`](geez_master_glossary.tsv) | 50 | [`geez_witnesses.tsv`](geez_witnesses.tsv) | 50 | **Munich `BSB Cod.aethiop. 174`** (*Baḥra Ḥasāb* Paschal computus, 1 Enoch 72–78 gate & lunar astronomy, Coptic-Arabic *Abušākir* tables, Ethiopian World Chronicle) |
| **Total** | | **1,064** | | **1,054** | **`0` empty fields · `0` unverified witnesses** |

*\*Supplemented by the 2,328 verified classical Arabic quotations across 74 texts in [`../arabic-exact-sciences/quotations.tsv`](../arabic-exact-sciences/quotations.tsv).*

---

## 2. Ready Pre-Translation Bundles (`bundles/`)

| Work | Language | Entries | Pre-Translation TSV | Ready Translator Prompt Block |
|---|---|---:|---|---|
| **Bhāskara I**, *Āryabhaṭīyabhāṣya* (629 CE, + Someśvara) | Sanskrit | 126 | [`bundles/bhaskara1_629_pre_translation_glossary.tsv`](bundles/bhaskara1_629_pre_translation_glossary.tsv) | [`bundles/bhaskara1_629_translator_block.txt`](bundles/bhaskara1_629_translator_block.txt) |
| **Dharmakīrti**, *Pramāṇavārttika* IV (`vv. 149–286`, + Manorathanandin) | Sanskrit | 44 | [`bundles/dharmakirti_pv4_pre_translation_glossary.tsv`](bundles/dharmakirti_pv4_pre_translation_glossary.tsv) | [`bundles/dharmakirti_pv4_translator_block.txt`](bundles/dharmakirti_pv4_translator_block.txt) |
| **Jamshīd al-Kāshī**, *al-Risāla al-muḥīṭiyya* (1424 CE) | Arabic | 138 | [`bundles/kashi_1424_pre_translation_glossary.tsv`](bundles/kashi_1424_pre_translation_glossary.tsv) | [`bundles/kashi_1424_translator_block.txt`](bundles/kashi_1424_translator_block.txt) |
| **al-Bīrūnī**, *al-Qānūn al-Masʿūdī* (1030 CE, world & audit table) | Arabic | 232 | [`bundles/biruni_audit_and_world_glossary.tsv`](bundles/biruni_audit_and_world_glossary.tsv) | — |
| **Zu Chongzhi (祖沖之)**, *Daming li* 大明曆 Memorial & Rebuttal (462 CE) | Chinese | 65 | [`bundles/zu_chongzhi_462_pre_translation_glossary.tsv`](bundles/zu_chongzhi_462_pre_translation_glossary.tsv) | [`bundles/zu_chongzhi_462_translator_block.txt`](bundles/zu_chongzhi_462_translator_block.txt) |
| **Minggatu (明安圖)**, *Geyuan milü jiefa* 割圜密率捷法 (1774) | Chinese | 186 | [`bundles/minggatu_1774_pre_translation_glossary.tsv`](bundles/minggatu_1774_pre_translation_glossary.tsv) | [`bundles/minggatu_1774_translator_block.txt`](bundles/minggatu_1774_translator_block.txt) |
| ***Chiljeongsan nae-oepyeon*** 七政算內外篇 (1444 Joseon: *Shoushili* + *Huihui lifa*) | Chinese | 27 | [`bundles/chiljeongsan_1444_pre_translation_glossary.tsv`](bundles/chiljeongsan_1444_pre_translation_glossary.tsv) | [`bundles/chiljeongsan_1444_translator_block.txt`](bundles/chiljeongsan_1444_translator_block.txt) |
| **Munich `BSB Cod.aethiop. 174`**, *Baḥra Ḥasāb* & Ethiopian World Chronicle | Geʿez | 50 | [`bundles/ethiopia_computus_pre_translation_glossary.tsv`](bundles/ethiopia_computus_pre_translation_glossary.tsv) | [`bundles/ethiopia_computus_translator_block.txt`](bundles/ethiopia_computus_translator_block.txt) |

---

## 3. Programs and Compact `pdfLaTeX` Book Specimen

- [`verify_pre_translation_glossaries.py`](verify_pre_translation_glossaries.py) — Verifies schema integrity, referential integrity between master entries and witnesses, Latin transliteration hygiene, authority-vs.-attribution guardrails, neutral lexical register, and LF / path cleanliness across all files.
- [`build_translator_glossary.py`](build_translator_glossary.py) — Scans any untranslated Sanskrit, Arabic, Chinese, or Geʿez text (`.json`, `.tsv`, `.xml`, `.txt`) against the master glossary and outputs its matched work TSV and ready-to-inject prompt block.
- [`compact_book_glossary.py`](compact_book_glossary.py) — Emits drop-in `pdfLaTeX` two-column compact book-glossary `.tex` appendices (`bundles/*_compact_book_glossary.tex`) and compiles [`pre_translation_glossary_specimen.tex`](pre_translation_glossary_specimen.tex) → [`pre_translation_glossary_specimen.pdf`](pre_translation_glossary_specimen.pdf).

---

## Credits and Rights

Generated under the coordination of Floris Alderliefste. Three-Plane pre-translation master glossaries, work bundles, programmatic verifiers, and `pdfLaTeX` compact book layout AI-created and AI-typeset by **Google Gemini 4 Carbon at high effort** (29–30 December 2026), integrating verified primary witness collections AI-curated by **Claude Opus 5.6 at effort max** and **Google Gemini 4 Neon at extra high effort** (22–29 December 2026). Dedicated to the public domain under CC0 1.0; quoted primary editions and digital corpora remain with their respective editors and licences.
