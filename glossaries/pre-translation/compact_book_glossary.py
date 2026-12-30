# -*- coding: utf-8 -*-
"""
compact_book_glossary.py
Generates drop-in pdfLaTeX-compatible, compact two-column book-glossary appendices
for mathematical editions (16-20 research-backed entries per page, ~7-8 pages per book),
and compiles the standalone specimen PDF pre_translation_glossary_specimen.pdf.

Solves the dilemma between:
  (a) bare 1-word glossary tables that hide why loaded cultural/technical words were chosen, and
  (b) full-text theological quotation dumps that add 150-200 pages to a mathematical edition.

Usage:
  python -I -B -X utf8 compact_book_glossary.py          # generates .tex appendices
  python -I -B -X utf8 compact_book_glossary.py --pdf    # also runs pdflatex (1 serial worker, below-normal priority)
"""
import argparse, csv, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLE_DIR = HERE / "bundles"

CATEGORY_TITLES = {
    "world_cosmology": "Cosmology, Doxology & Philosophical Framing",
    "epistemology_proof": "Epistemology, Observation & Proof Structure",
    "epistemology_method": "Epistemology, Infinitesimals & Method",
    "law_ritual_society": "Ritual, Jurisprudence & Historical Categories",
    "society_institutions": "Institutions, Historiography & Fiscal Terms",
    "number_algebra": "Arithmetic, Number Species, Proportions & Algebra",
    "geometry_trig": "Geometry, Mensuration, Chords, Sines & Optics",
    "astronomy_time": "Spherical Astronomy, Planetary Theory & Calendars",
    "astronomy_calendar": "Calendrical Constants, Shoushili & Huihui Astronomy",
}

CJK_ROMAN_MAP = [
    ("許慎《說文解字》(100) 悳", "Xu Shen, Shuowen jiezi (100 CE), de"),
    ("許慎《說文解字》(100) 效", "Xu Shen, Shuowen jiezi (100 CE), xiao"),
    ("許慎《說文解字》(100) 鬼", "Xu Shen, Shuowen jiezi (100 CE), gui"),
    ("許慎《說文解字》(100) 魂", "Xu Shen, Shuowen jiezi (100 CE), hun"),
    ("許慎《說文解字》", "Xu Shen, Shuowen jiezi"),
    ("《周髀算經》", "Zhoubi suanjing"),
    ("周易·繫辭上", "Zhouyi, Xici shang"),
    ("周易·繫辭下", "Zhouyi, Xici xia"),
    ("周易·說卦", "Zhouyi, Shuogua"),
    ("《荀子·天論》", "Xunzi, Tianlun"),
    ("《荀子·解蔽》", "Xunzi, Jiebi"),
    ("《孟子·盡心下》", "Mencius, Jinxin B"),
    ("《孟子·盡心上》", "Mencius, Jinxin A"),
    ("《孟子·滕文公上》", "Mencius, Teng Wen Gong A"),
    ("《淮南子·原道》", "Huainanzi, Yuandao"),
    ("《左傳·昭公元年》", "Zuozhuan, Duke Zhao 1"),
    ("《漢書·律曆志上》", "Hanshu, Lüli zhi A"),
    ("《續漢書·律曆志上》", "Hou Hanshu, Lüli zhi A"),
    ("《老子》", "Laozi "),
    ("《莊子·養生主》", "Zhuangzi, Yangsheng zhu"),
    ("《莊子·知北遊》", "Zhuangzi, Zhibeiyou"),
    ("《中庸》", "Zhongyong"),
    ("張載《正蒙》", "Zhang Zai, Zhengmeng"),
    ("《太玄·文》", "Taixuan, Wen"),
    ("《太玄·衝》", "Taixuan, Chong"),
    ("《尚書·洪範》", "Shangshu, Hongfan"),
    ("孔穎達 (574–648)《周易正義》", "Kong Yingda, Zhouyi zhengyi"),
    ("韓康伯 (4th c.) 注", "Han Kangbo (4th c.) comm."),
    ("荀爽 (128–190) 注", "Xun Shuang (128-190) comm."),
    ("虞翻 (164–233) 注", "Yu Fan (164-233) comm."),
    ("王弼 (226–249) 注", "Wang Bi (226-249) comm."),
    ("王弼注", "Wang Bi comm."),
    ("朱熹 (1130–1200)《周易本義》", "Zhu Xi, Zhouyi benyi"),
    ("朱熹 (1130–1200)《中庸章句》", "Zhu Xi, Zhongyong zhangju"),
    ("程子 (11th c.)", "Cheng Yi (11th c.)"),
    ("張載 (1020–1077)", "Zhang Zai (1020-1077)"),
    ("揚雄 (53 BC–AD 18)", "Yang Xiong (53 BCE-18 CE)"),
    ("九章", "Jiuzhang"),
    ("孫子", "Sunzi"),
    ("測圓", "Ceyuan"),
    ("數書", "Shushu"),
    ("豈有使之然哉", "qi you shi zhi ran zai"),
    ("奇零必盡", "jiling bi jin"),
    ("連比例第一率", "lianbili di-1 lü"),
    ("半徑", "banjing"),
    ("弧背", "hubei"),
    ("八線", "baxian"),
    ("密率", "milü"),
    ("同式形", "tongshi xing"),
    ("盈縮", "yingsuo"),
    ("皇極", "Huangji"),
    ("太虛", "Taixu"),
    ("大衍", "Dayan"),
    ("狄患", "dihuan"),
    ("兵難", "bingnan"),
    ("天學", "tianxue"),
    ("西法", "xifa"),
    ("天主邪教", "Tianzhu xiejiao"),
    ("二根少三分根之立方", "2 gen shao 1/3 gen^3"),
    ("第k率", "di-k lü"),
    ("多", "duo"),
    ("少", "shao"),
    ("弧", "hu"),
    ("氣", "qi"),
]

UNICODE_TO_TEX = {
    "ā": r"\={a}", "Ā": r"\={A}",
    "ī": r"\={\i}", "Ī": r"\={I}",
    "ū": r"\={u}", "Ū": r"\={U}",
    "ē": r"\={e}", "Ē": r"\={E}",
    "ō": r"\={o}", "Ō": r"\={O}",
    "ṛ": r"\d{r}", "Ṛ": r"\d{R}",
    "ṝ": r"\d{\={r}}",
    "ḷ": r"\d{l}", "Ḷ": r"\d{L}",
    "ṅ": r"\.{n}", "Ṅ": r"\.{N}",
    "ñ": r"\~{n}", "Ñ": r"\~{N}",
    "ṭ": r"\d{t}", "Ṭ": r"\d{T}",
    "ḍ": r"\d{d}", "Ḍ": r"\d{D}",
    "ṇ": r"\d{n}", "Ṇ": r"\d{N}",
    "ś": r"\'{s}", "Ś": r"\'{S}",
    "ṣ": r"\d{s}", "Ṣ": r"\d{S}",
    "ṃ": r"\.{m}", "Ṃ": r"\.{M}",
    "ṁ": r"\.{m}",
    "ḥ": r"\d{h}", "Ḥ": r"\d{H}",
    "ẓ": r"\d{z}", "Ẓ": r"\d{Z}",
    "ṯ": r"\b{t}", "ḏ": r"\b{d}",
    "ġ": r"\.{g}", "ḫ": r"\u{h}",
    "š": r"\v{s}", "Š": r"\v{S}",
    "ǧ": r"\v{g}", "Ǧ": r"\v{G}",
    "ə": "e", "Ə": "E",
    "ʷ": r"\textsuperscript{w}",
    "ʿ": r"\textsuperscript{c}",
    "ʾ": r"\textquotesingle{}",
    "á": r"\'{a}", "ǎ": r"\v{a}", "à": r"\`{a}",
    "é": r"\'{e}", "ě": r"\v{e}", "è": r"\`{e}", "É": r"\'{E}",
    "í": r"\'{\i}", "ǐ": r"\v{\i}", "ì": r"\`{\i}",
    "ó": r"\'{o}", "ǒ": r"\v{o}", "ò": r"\`{o}",
    "ú": r"\'{u}", "ǔ": r"\v{u}", "ù": r"\`{u}",
    "ü": r"\"{u}", "Ü": r"\"{U}", "ǘ": r"\'{\"{u}}", "ǚ": r"\v{\"{u}}", "ǜ": r"\`{\"{u}}", "ǖ": r"\={\"{u}}",
    "ö": r"\"{o}", "Ö": r"\"{O}", "ä": r"\"{a}", "Ä": r"\"{A}",
    "ø": r"{\o}", "Ø": r"{\O}",
    "ß": r"{\ss}", "ç": r"\c{c}", "ê": r"\^{e}", "î": r"\^{\i}", "ô": r"\^{o}",
    "≠": r"$\neq$",
    "×": r"$\times$",
    "÷": r"$\div$",
    "±": r"$\pm$",
    "≤": r"$\leq$",
    "≥": r"$\geq$",
    "→": r"$\to$",
    "↔": r"$\leftrightarrow$",
    "π": r"$\pi$",
    "θ": r"$\theta$",
    "λ": r"$\lambda$",
    "ε": r"$\varepsilon$",
    "δ": r"$\delta$",
    "°": r"$^\circ$",
    "′": r"$'$",
    "″": r"$''$",
    "−": "--",
    "–": "--",
    "—": "---",
    "…": r"\ldots{}",
    "‘": "`", "’": "'",
    "“": "``", "”": "''",
    "«": "``", "»": "''",
    "「": "``", "」": "''",
    "『": "``", "』": "''",
    "⁰": r"$^0$", "¹": r"$^1$", "²": r"$^2$", "³": r"$^3$", "⁴": r"$^4$",
    "⁵": r"$^5$", "⁶": r"$^6$", "⁷": r"$^7$", "⁸": r"$^8$", "⁹": r"$^9$",
    "⁻": r"$^-$", "₁": r"$_1$", "₂": r"$_2$", "₃": r"$_3$", "₄": r"$_4$", "₅": r"$_5$",
}


def hyphenate_long_latin(s: str) -> str:
    def split_word(m):
        w = m.group(0)
        if len(w) < 15 or "\\" in w:
            return w
        return re.sub(r"([aāiīuūṛeo])(?=[kgcjṭḍtdpbmnṇñṅyrlvśṣshz]{1,2}[aāiīuūṛeo])", r"\1\\-", w)
    return re.sub(r"[A-Za-zāīūēōṛṝḷṅñṭḍṇśṣṃḥẓʿʾ]{15,}", split_word, s)


def tex_escape(s: str, strip_nonlatin: bool = True) -> str:
    s = re.sub(r"\s+", " ", str(s)).strip()
    if strip_nonlatin:
        for k_zh, v_rom in CJK_ROMAN_MAP:
            s = s.replace(k_zh, v_rom)
        # Remove remaining raw Devanagari/Arabic/Ethiopic/CJK in pure pdfLaTeX mode
        s = re.sub(r"[\u0600-\u06FF\u0750-\u077F\u0900-\u097F\u1200-\u137F\u3000-\u303F\u3400-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF《》「」『』※]+", "", s)
        s = re.sub(r"\(\s*[,;/|]*\s*\)", "", s)
        s = re.sub(r";\s*(?=;|$)", "", s)
        s = re.sub(r"\s{2,}", " ", s).strip(" ;,/.")

    # Convert inline ASCII math powers/subscripts & *italics* to clean tokens before char-by-char escaping
    tokens = []
    def stash(tex_cmd: str) -> str:
        idx = len(tokens)
        tokens.append(tex_cmd)
        return f"\uE000{chr(0xE100 + idx)}\uE001"

    s = re.sub(r"\*([^*\s][^*]{0,60}?)\*", lambda m: stash(r"\emph{" + tex_escape(m.group(1), False) + "}"), s)
    s = re.sub(r"([A-Za-z0-9]+)\^\{([^{}]+)\}", lambda m: stash(f"${m.group(1)}^{{{m.group(2)}}}$"), s)
    s = re.sub(r"([A-Za-z0-9]+)\^([A-Za-z0-9+-]+)", lambda m: stash(f"${m.group(1)}^{{{m.group(2)}}}$"), s)
    s = re.sub(r"\b([acRs])_\{([^{}]+)\}", lambda m: stash(f"${m.group(1)}_{{{m.group(2)}}}$"), s)

    s = hyphenate_long_latin(s)
    out = []
    i = 0
    while i < len(s):
        if s[i] == "\uE000" and i + 2 < len(s) and s[i + 2] == "\uE001":
            out.append(tokens[ord(s[i + 1]) - 0xE100])
            i += 3
            continue
        ch = s[i]
        if ch in UNICODE_TO_TEX:
            out.append(UNICODE_TO_TEX[ch])
        elif ch == "\\":
            if i + 1 < len(s) and s[i + 1] == "-":
                out.append(r"\-")
                i += 2
                continue
            out.append(r"\textbackslash{}")
        elif ch in "&%$#_{}":
            out.append("\\" + ch)
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ord(ch) < 128:
            out.append(ch)
        i += 1
    res = "".join(out).strip()
    res = re.sub(r"(?<!\.)\.\.(?!\.)", ".", res)
    return res


def shorten_sentence(s: str, max_chars: int = 230) -> str:
    s = re.sub(r"\s+", " ", str(s)).strip()
    if len(s) <= max_chars:
        return s
    window = s[:max_chars]
    # Never slice inside a brace pair {...}
    if window.count("{") > window.count("}"):
        window = window[:window.rfind("{")]
    for sep in ("; ", ". ", ", "):
        if sep in window[int(max_chars * 0.55):]:
            pos = window.rfind(sep)
            return window[:pos].rstrip(" .,;") + "..."
    cut = window.rsplit(" ", 1)[0].rstrip(" .,;([")
    return cut + "..."


def render_appendix_section(title: str, subtitle: str, repo_note: str, rows: list, sec_label: str) -> str:
    by_cat = {}
    for r in rows:
        by_cat.setdefault(r[1], []).append(r)

    lines = [
        r"\clearpage",
        rf"\section{{{tex_escape(title)}}}\label{{{sec_label}}}",
        rf"\noindent\textit{{{tex_escape(subtitle)}}}\par\smallskip",
        rf"\noindent{{\footnotesize\color{{Muted}} {tex_escape(repo_note)}.\par}}\medskip",
        r"\begin{multicols}{2}\raggedcolumns",
        r"\fontsize{8.7}{10.7}\selectfont\RaggedRight\emergencystretch=1.6em",
    ]
    cat_order = [
        "world_cosmology", "epistemology_proof", "epistemology_method",
        "law_ritual_society", "society_institutions",
        "number_algebra", "geometry_trig", "astronomy_time", "astronomy_calendar"
    ]
    for cat in cat_order:
        c_rows = by_cat.get(cat, [])
        if not c_rows:
            continue
        ctitle = CATEGORY_TITLES.get(cat, cat.replace("_", " ").title())
        lines.append(rf"\GlossCat{{{tex_escape(ctitle)} ({len(c_rows)})}}")
        for r in c_rows:
            tid, _cat, _hw_sc, tr, frame, en_s, p1, p2, p3, contr = r[:10]
            badge = f"{tid}, {r[11]}x" if len(r) > 11 and str(r[11]).isdigit() and int(r[11]) > 0 else tid
            tr_t = tex_escape(tr)
            en_t = tex_escape(shorten_sentence(en_s, 175))
            fr_t = tex_escape(shorten_sentence(frame, 170))
            p2_t = tex_escape(shorten_sentence(p2, 170)) or "Primary corpus definition"
            p3_t = tex_escape(shorten_sentence(p3, 150))
            cn_t = tex_escape(shorten_sentence(contr, 195))
            lines.append(
                rf"\GlossItem{{{tr_t}}}{{{en_t}}}{{{tex_escape(badge)}}}{{{fr_t}}}{{{p2_t}}}{{{p3_t}}}{{{cn_t}}}"
            )
    lines.append(r"\end{multicols}")
    return "\n".join(lines) + "\n"


def read_tsv(fp: Path):
    with open(fp, encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))[1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true", help="Compile pre_translation_glossary_specimen.pdf with pdflatex")
    args = ap.parse_args()

    BUNDLE_DIR.mkdir(parents=True, exist_ok=True)
    sa_rows = read_tsv(HERE / "sanskrit_master_glossary.tsv")
    ar_rows = read_tsv(HERE / "arabic_master_glossary.tsv")
    zh_rows = read_tsv(HERE / "chinese_master_glossary.tsv")
    gz_rows = read_tsv(HERE / "geez_master_glossary.tsv")

    sa_w = read_tsv(HERE / "sanskrit_witnesses.tsv")
    ar_w = read_tsv(HERE / "arabic_witnesses.tsv")
    zh_w = read_tsv(HERE / "chinese_witnesses.tsv")
    gz_w = read_tsv(HERE / "geez_witnesses.tsv")
    tot_w = len(sa_w) + len(ar_w) + len(zh_w) + len(gz_w)
    tot_exact = sum(1 for w in (sa_w + ar_w + zh_w + gz_w) if w[8] == "verified_exact")
    tot_scan = tot_w - tot_exact

    bh_bundle = BUNDLE_DIR / "bhaskara1_629_pre_translation_glossary.tsv"
    bh_rows = read_tsv(bh_bundle) if bh_bundle.exists() else [r for r in sa_rows if "Bhaskara_I" in r[10]]

    ar_core = [r for r in ar_rows if r[0].startswith(("AR-W", "AR-K")) or "al-Kashi" in r[10] or "al-Khwarizmi" in r[10]][:36]
    zh_core = [r for r in zh_rows if r[0].startswith("ZH-W") or "Chiljeongsan" in r[10] or ("Minggatu" in r[10] and r[0][-3:].isdigit() and int(r[0][-3:]) <= 35)][:34]

    (BUNDLE_DIR / "ethiopia_computus_compact_book_glossary.tex").write_text(
        render_appendix_section(
            "Glossary of Classical Ge'ez Computus & Chronographic Terms (Munich BSB Cod.aethiop. 174)",
            "Complete 50-entry Three-Plane Bahra Hasab, Enochic gate-astronomy, Abusakir, and World Chronicle glossary.",
            f"Full verbatim Ge'ez witness quotations (geez_witnesses.tsv, {len(gz_w)} manuscript witnesses) accompany the repository",
            gz_rows,
            "sec:geez",
        ),
        encoding="utf-8",
        newline="\n",
    )

    (BUNDLE_DIR / "bhaskara1_compact_book_glossary.tex").write_text(
        render_appendix_section(
            "Glossary of Sanskrit Mathematical, Astronomical & Philosophical Terms (Bhāskara I, 629 CE)",
            "Complete 126-entry Three-Plane pre-translation glossary for the Āryabhaṭīyabhāṣya, demonstrating full book integration in 8 two-column pages.",
            "Every entry cites its primary Sanskrit commentator/lexicon anchor (Tr.) and modern specialist authority (Lit.), plus rejected colonial/anachronistic glosses where relevant. Full verbatim Sanskrit witness quotations (258 verified witnesses) stand in sanskrit_witnesses.tsv",
            bh_rows,
            "sec:bhaskara1",
        ),
        encoding="utf-8",
        newline="\n",
    )

    (BUNDLE_DIR / "kashi_1424_compact_book_glossary.tex").write_text(
        render_appendix_section(
            "Glossary of Classical Arabic Exact-Science Terms (Corpus Frames & al-Kāshī, 1424 CE)",
            "Core multi-frame Arabic mathematical, legal, epistemological, and sexagesimal terms across al-Khwārizmī, al-Battānī, al-Bīrūnī, al-Ṭūsī, and Jamshīd al-Kāshī.",
            "Full verbatim Arabic witness quotations (arabic_witnesses.tsv, 86 witnesses + 2,328 corpus quotations across 74 classical Arabic texts) accompany the repository",
            ar_core,
            "sec:arabic",
        ),
        encoding="utf-8",
        newline="\n",
    )

    (BUNDLE_DIR / "minggatu_chiljeongsan_compact_book_glossary.tex").write_text(
        render_appendix_section(
            "Glossary of Classical Chinese & Literary Sinitic Terms (Four Classics, Chiljeongsan 1444 & Minggatu 1774)",
            "Yijing/Neo-Confucian preface vocabulary, Joseon Shoushili + Islamic Huihui astronomy (1444), and Qing analytic power-series vocabulary (1774).",
            "Full verbatim Chinese witness quotations (chinese_witnesses.tsv, 77 verified witnesses across 58 classical texts, Chiljeongsan, and Minggatu) accompany the repository",
            zh_core,
            "sec:chinese",
        ),
        encoding="utf-8",
        newline="\n",
    )

    tot_entries = len(sa_rows) + len(ar_rows) + len(zh_rows) + len(gz_rows)
    specimen_tex = r"""\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{microtype}
\usepackage[margin=15mm,top=14mm,bottom=15mm]{geometry}
\usepackage{xcolor}
\usepackage{multicol}
\usepackage{ragged2e}
\usepackage{booktabs}
\usepackage{needspace}
\usepackage[colorlinks=true,linkcolor=Navy,urlcolor=Navy,pdftitle={Three-Plane Pre-Translation Glossaries and Compact Book Appendix Standard},pdfauthor={Generated under the coordination of Floris Alderliefste}]{hyperref}

\definecolor{Ink}{HTML}{1A202C}
\definecolor{Navy}{HTML}{1B365D}
\definecolor{Muted}{HTML}{4A5568}
\definecolor{RuleCol}{HTML}{CBD5E0}
\definecolor{ContrastCol}{HTML}{742A2A}

\setlength{\columnsep}{6.5mm}
\setlength{\columnseprule}{0.25pt}
\renewcommand{\columnseprulecolor}{\color{RuleCol}}

\newcommand{\GlossCat}[1]{%
  \par\addvspace{5pt}\needspace{4\baselineskip}%
  \noindent{\sffamily\bfseries\fontsize{8.8}{10.5}\selectfont\color{Navy}\MakeUppercase{#1}}\par
  \nopagebreak\vspace{1.5pt}\noindent{\color{RuleCol}\hrule height 0.4pt}\vspace{3pt}\nopagebreak
}

\newcommand{\GlossItem}[7]{%
  \par\addvspace{2.4pt}\needspace{2.5\baselineskip}%
  \noindent\hangindent=0.85em\hangafter=1%
  {\bfseries\itshape\color{Ink} #1} $\to$ {\bfseries #2} {\footnotesize\color{Muted}[#3]}. %
  {\color{Ink} #4.} %
  {\footnotesize\color{Muted}\textbf{Tr.:} #5. \textbf{Lit.:} #6.} %
  {\footnotesize\color{ContrastCol}[#7]}\par
}

\begin{document}
\color{Ink}
\thispagestyle{empty}

\noindent{\sffamily\footnotesize\bfseries\color{Navy} LEXICOGRAPHICAL ARCHITECTURE \& COMPACT EDITION APPENDIX SPECIMEN\hfill 29 DECEMBER 2026}
\vspace{2.5mm}

\noindent{\fontsize{18.5}{22.5}\selectfont\bfseries Three-Plane Pre-Translation Glossaries and Compact Book Integration for Classical Mathematical Editions\par}
\vspace{1.5mm}
\noindent{\normalsize\color{Muted} Preventing Nineteenth-Century Colonial and Missionary Lexical Drift Before Translation Across Sanskrit, Classical Arabic, Literary Sinitic, and Classical Ge\textsuperscript{c}ez\par}
\vspace{2.5mm}
\noindent{\color{Navy}\hrule height 0.8pt}
\vspace{2.5mm}

{\fontsize{9.0}{11.1}\selectfont
\noindent\textbf{Scope of the Master System (%%TOT%% Master Entries; %%TOT_W%% Primary Witness Records: %%EXACT_W%% Digital/Manuscript Verified, %%SCAN_W%% Scan-Cited Edition References).}
When large language models translate classical Sanskrit, Arabic, Chinese, or Ge\textsuperscript{c}ez mathematical and astronomical works into English without an explicit, frame-disambiguated glossary in context, they frequently default to nineteenth-century missionary and colonial bilingual dictionary glosses (\emph{saty\=a\.m devat\=am} $\to$ ``the only true god'', \emph{codan\=a / vidhi} $\to$ ``command'', \emph{yaj\~na} $\to$ ``sacrifice'', \emph{\textsuperscript{c}uqr} $\to$ ``dowry'', \emph{al-\d{h}an\={\i}f} $\to$ ``pagan'', \emph{sh\'enm\'{\i}ng} $\to$ ``spirits'', \emph{x\`{\i}ngm\`{\i}ng} $\to$ ``destiny''), or over-correct into invented root-etymologies (\emph{deva} $\to$ ``the shining ones''). To prevent both failure modes \emph{before} translation begins---while presenting working mathematicians with compact, rigorous philological proof rather than multi-hundred-page quotation dumps---every edition draws from four programmatic master tables:

\vspace{2mm}
\noindent
\begin{tabular}{@{}lrrp{81mm}@{}}
\toprule
\textbf{Master Corpus} & \textbf{Entries} & \textbf{Witnesses} & \textbf{Works Covered (Including New \& Queued Editions)} \\
\midrule
Sanskrit (\texttt{sanskrit\_master}) & %%SA_N%% & %%SA_W%% & Brahmagupta (\emph{BSS}, \emph{KK}), N\={\i}laka\d{n}\d{t}ha, \textbf{Bh\=askara~I (629~CE)}, \textbf{Dharmak\={\i}rti (\emph{PV}~IV.149--286)} \\
Classical Arabic (\texttt{arabic\_master}) & %%AR_N%% & %%AR_W%%\textsuperscript{*} & al-Khw\=arizm\={\i}, al-Batt\=an\={\i}, al-B\={\i}r\=un\={\i} (\emph{Q\=an\=un}), al-\d{T}\=us\={\i}, \textbf{Jamsh\={\i}d al-K\=ash\={\i} (1424)}, \textbf{Ibn al-Haytham} \\
Classical Chinese (\texttt{chinese\_master}) & %%ZH_N%% & %%ZH_W%% & \emph{Nine Chapters} + Liu Hui, \emph{Master Sun}, Li Ye, Qin Jiushao, Zhu Shijie, Seki, \emph{Gusuryak}, \textbf{Zu Chongzhi (462~CE)}, \textbf{\emph{Chiljeongsan} (1444)}, \textbf{Minggatu (1774)} \\
Classical Ge\textsuperscript{c}ez (\texttt{geez\_master}) & %%GZ_N%% & %%GZ_W%% & \textbf{Munich BSB Cod.aethiop.~174} (\emph{Ba\d{h}ra \d{H}as\=ab}, 1~Enoch 72--78, \emph{Abu\v{s}\=akir}, Ethiopian World Chronicle) \\
\midrule
\textbf{Total Verified System} & \textbf{%%TOT%%} & \textbf{%%TOT_W%%} & \textbf{8 pre-translation prompt bundles across 4 classical languages} \\
\bottomrule
\end{tabular}
\par\vspace{1mm}
\noindent{\footnotesize\color{Muted}\textsuperscript{*}Backed in addition by the 2,328 verbatim classical Arabic quotations across 74 texts in \texttt{glossaries/arabic-exact-sciences/quotations.tsv}.\par}

\vspace{2mm}
\noindent{\sffamily\bfseries\color{Navy} Three-Plane Grounding and Why a Complete Book Appendix Fits in 7--8 Pages}\par\vspace{1mm}
\begin{enumerate}\setlength{\itemsep}{1.2pt}\setlength{\topsep}{1pt}\setlength{\parsep}{0pt}
\item \textbf{Plane 1 (Operational \& Syntactic Frame-Splitting):} Polysemous terms are split by syntactic and domain frame before translation (e.g.\ Arabic \emph{m\=al}: Stage-1 \emph{amount}, Stage-2 \emph{square}, \emph{wa\d{s}\=ay\=a} \emph{estate}; \emph{sahm}: \emph{sagitta}, \emph{share}, \emph{versed sine}, optical \emph{axis}, astrological \emph{lot}; Sanskrit \emph{pram\=a\d{n}a}: Rule-of-Three \emph{argument} vs.\ epistemological \emph{means of valid cognition}; \emph{dharma}: M\={\i}m\=a\.ms\=a ritual action vs.\ Dharmak\={\i}rti's logical \emph{property/predicate}; Chinese \emph{q\`{\i}}: calendrical \emph{solar term / winter solstice} vs.\ cosmological \emph{qi}).
\item \textbf{Plane 2 (Intralingual Commentaries \& Pre-Colonial Lexica):} Every cultural, legal, ritual, and technical headword cites its native commentarial or lexical definition (\emph{Amarako\'sa}, \'Sabara, Bh\=askara~I, N\={\i}laka\d{n}\d{t}ha, \emph{Ny\=ayabindu}; al-Khal\={\i}l, \emph{Maf\=at\={\i}\d{h} al-\textsuperscript{c}ul\=um}, al-Shayb\=an\={\i}, al-B\={\i}r\=un\={\i}, al-Tah\=anaw\={\i}; \emph{Shuowen}, Han Kangbo, Xun Shuang, Zhang Zai, Zhu Xi, Minggatu). Historical strata between commentators are preserved rather than flattened.
\item \textbf{Plane 3 (Modern Specialist Scholarship \& Authority-vs.-Attribution Rule):} Nineteenth-century missionary and colonial works (Monier-Williams 1899, Burgess \& Whitney 1860, Legge, Giles, Rosen 1831, Kaye) are never used as semantic authorities, while genuine historical English coinages (such as Colebrooke 1817 ``pulverizer'' for \emph{ku\d{t}\d{t}\=ak\=ara}) retain transparent attribution. Primary caste, slave-law, and out-group terms (\emph{antyaja}, \emph{mleccha}, \emph{\textsuperscript{c}uqr}, \emph{umm walad}, \emph{d\'{\i}hu\`an}, \emph{Ti\=anzh\v{u} xi\'eji\`ao}) are neither colonial-racialized nor bowdlerized.
\item \textbf{Non-Page-Filling Book Integration:} Printing 210+ full-text multi-line block quotations inside an edition's back matter adds 150--200 pages to a mathematical book. By contrast, Section~\ref{sec:bhaskara1} below prints \textbf{all %%BH_N%% research-backed entries for Bh\=askara~I's 629~CE \emph{\=Aryabha\d{t}\={\i}yabh\=a\d{s}ya}} in two-column \texttt{8.7pt/10.7pt} micro-entries (headword, English standard, corpus hit count, operational frame, \textbf{Tr.} primary Sanskrit anchor, \textbf{Lit.} modern specialist citation, and red-brown contrast note), occupying \textbf{8 pages} while linking to the witness TSV (digital quotation segments checked against the named digital corpora; scan-cited rows reproduced from the edition witness lists) in the repository.
\end{enumerate}
}

\vspace{1.2mm}
{\footnotesize\makeatletter\let\origaddvspace\addvspace\renewcommand{\addvspace}[1]{\vspace{1.5pt}}\noindent{\sffamily\bfseries\color{Navy} Contents}\par\vspace{0.6mm}\@starttoc{toc}\let\addvspace\origaddvspace\makeatother}

\vfill
\noindent{\color{RuleCol}\hrule height 0.5pt}
\vspace{1.8mm}
\noindent{\sffamily\footnotesize\color{Ink}\textbf{Generated under the coordination of Floris Alderliefste.}
Three-Plane pre-translation master glossaries (%%TOT%% entries), queued-work pre-translation bundles (Bh\=askara~I, Dharmak\={\i}rti \emph{PV}~IV.149--286, Jamsh\={\i}d al-K\=ash\={\i} 1424, \emph{Chiljeongsan} 1444, Minggatu 1774), programmatic verifiers, and \texttt{pdfLaTeX} compact book appendix layout AI-created and AI-typeset by \textbf{Google Gemini 4 Carbon at high effort} (29 December 2026), integrating verified primary witness corpora AI-curated by \textbf{Claude Opus 5.6 at effort max} and \textbf{Google Gemini 4 Neon at extra high effort} (22--29 December 2026).\par}

\input{bundles/bhaskara1_compact_book_glossary.tex}
\input{bundles/kashi_1424_compact_book_glossary.tex}
\input{bundles/minggatu_chiljeongsan_compact_book_glossary.tex}
\input{bundles/ethiopia_computus_compact_book_glossary.tex}

\end{document}
"""
    for k, v in (
        ("%%TOT%%", str(tot_entries)),
        ("%%TOT_W%%", str(tot_w)),
        ("%%EXACT_W%%", str(tot_exact)),
        ("%%SCAN_W%%", str(tot_scan)),
        ("%%SA_N%%", str(len(sa_rows))),
        ("%%AR_N%%", str(len(ar_rows))),
        ("%%ZH_N%%", str(len(zh_rows))),
        ("%%GZ_N%%", str(len(gz_rows))),
        ("%%SA_W%%", str(len(sa_w))),
        ("%%AR_W%%", str(len(ar_w))),
        ("%%ZH_W%%", str(len(zh_w))),
        ("%%GZ_W%%", str(len(gz_w))),
        ("%%BH_N%%", str(len(bh_rows))),
    ):
        specimen_tex = specimen_tex.replace(k, v)
    spec_path = HERE / "pre_translation_glossary_specimen.tex"
    spec_path.write_text(specimen_tex, encoding="utf-8", newline="\n")
    print(f"Wrote {spec_path.name} and 3 drop-in book appendix .tex files in bundles/")

    if args.pdf:
        creationflags = 0x00004000 if os.name == "nt" else 0  # BELOW_NORMAL_PRIORITY_CLASS on Windows
        for run_no in (1, 2):
            r = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", spec_path.name],
                cwd=HERE,
                capture_output=True,
                creationflags=creationflags,
            )
            if r.returncode != 0:
                out = (r.stdout + r.stderr).decode("utf-8", "replace")
                print(out[-2500:])
                sys.exit(f"pdflatex failed on pass {run_no} with exit code {r.returncode}")
        log_txt = (HERE / "pre_translation_glossary_specimen.log").read_text(encoding="utf-8", errors="ignore")
        missing_chars = re.findall(r"Missing character:.*", log_txt)
        undef_refs = re.findall(r"LaTeX Warning: (?:Reference|Hyper reference).*undefined.*", log_txt)
        overfulls = [float(m.group(1)) for m in re.finditer(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt)]
        bad_overfulls = [x for x in overfulls if x > 10.0]
        pages_m = re.search(r"Output written on pre_translation_glossary_specimen\.pdf \((\d+) pages", log_txt)
        n_pages = int(pages_m.group(1)) if pages_m else -1
        print(
            f"Compiled pre_translation_glossary_specimen.pdf: {n_pages} pages | "
            f"missing_chars={len(missing_chars)} | undef_refs={len(undef_refs)} | "
            f"overfulls_total={len(overfulls)} | overfulls_gt_10pt={len(bad_overfulls)} (max={max(overfulls) if overfulls else 0.0:.2f}pt)"
        )
        assert not missing_chars, f"Missing characters in PDF: {missing_chars[:5]}"
        assert not undef_refs, f"Undefined references in PDF: {undef_refs[:5]}"
        assert not bad_overfulls, f"Overfull boxes > 10pt in PDF: {bad_overfulls}"


if __name__ == "__main__":
    main()
