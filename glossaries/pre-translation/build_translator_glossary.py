# -*- coding: utf-8 -*-
"""
build_translator_glossary.py
Universal Pre-Translation Glossary Extractor for Sanskrit, Classical Arabic, and Classical Chinese.

Scans an untranslated primary text (.txt, .tsv, .xml, or units.json) against the language's
Three-Plane Master Glossary (<lang>_master_glossary.tsv + <lang>_witnesses.tsv) BEFORE
translation requests are generated, and emits:
  1. A work-specific machine-readable TSV with occurrence counts and sample locators.
  2. A ready-to-inject translator prompt block containing frame disambiguations,
     verbatim source-language definitions, and colonial/anachronism guardrails.

Usage:
  python -I -B -X utf8 build_translator_glossary.py \
      --lang {sanskrit,arabic,chinese} \
      --input PATH_TO_UNTRANSLATED_TEXT \
      --out-tsv WORK_PRE_TRANSLATION.tsv \
      --out-prompt TRANSLATOR_BLOCK.txt \
      [--title "WORK TITLE"]
"""
import argparse, csv, json, re, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

ZH_VAR = str.maketrans({
    "羣": "群", "爲": "為", "无": "無", "虚": "虛", "内": "內", "气": "氣",
    "于": "於", "崐": "崑", "崘": "崙", "扵": "於", "朞": "期", "恉": "旨",
    "旣": "既", "圜": "圓", "綫": "線", "亷": "廉", "㢘": "廉", "筭": "算",
    "宻": "密", "乗": "乘", "减": "減", "竒": "奇", "啚": "圖", "囘": "回",
})


def norm_text(lang: str, s: str) -> str:
    if lang == "arabic":
        s = re.sub(r"\\[A-Za-z@]+", " ", s)
        s = re.sub(r"[\u064b-\u0652\u0670\u0640﴿﴾«»\"'()\[\]{}]", "", s)
        s = re.sub(r"[إأآٱ]", "ا", s).replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي").replace("ة", "ه")
        s = re.sub(r"[^\u0621-\u064A\s]", " ", s)
        return re.sub(r"\s+", " ", s).strip()
    if lang == "chinese":
        s = unicodedata.normalize("NFKC", s)
        return re.sub(r"[^\u3400-\u9fff\U00020000-\U0003ffff]", "", s).translate(ZH_VAR)
    # sanskrit (IAST / Devanagari normalized whitespace)
    s = unicodedata.normalize("NFC", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def load_segments(lang: str, fp: Path):
    raw = fp.read_text(encoding="utf-8", errors="ignore")
    segs = []
    if fp.suffix.lower() == ".json":
        data = json.loads(raw)
        if isinstance(data, list):
            for idx, item in enumerate(data, start=1):
                if isinstance(item, dict):
                    uid = str(item.get("id") or item.get("u") or item.get("page") or f"U{idx:04d}")
                    if "items" in item and isinstance(item["items"], list):
                        for j, sub in enumerate(item["items"], start=1):
                            txt = sub.get("text") or sub.get("sa") or sub.get("src") or ""
                            segs.append((f"{uid}.{j}", norm_text(lang, str(txt))))
                    else:
                        txt = item.get("src") or item.get("sa") or item.get("ar") or item.get("zh") or item.get("text") or ""
                        if isinstance(txt, list):
                            txt = " ".join(str(x) for x in txt)
                        segs.append((uid, norm_text(lang, str(txt))))
        return segs
    if fp.suffix.lower() == ".tsv":
        for idx, line in enumerate(raw.splitlines(), start=1):
            cols = line.split("\t")
            loc = cols[0].strip() if len(cols) > 1 and len(cols[0]) < 24 else f"L{idx}"
            segs.append((loc, norm_text(lang, line)))
        return segs
    if fp.suffix.lower() == ".xml":
        clean = re.sub(r"<[^>]+>", "\n", raw)
        for idx, chunk in enumerate(re.split(r"\n+", clean), start=1):
            n = norm_text(lang, chunk)
            if n:
                segs.append((f"S{idx}", n))
        return segs
    for idx, line in enumerate(raw.splitlines(), start=1):
        n = norm_text(lang, line)
        if n:
            segs.append((f"L{idx}", n))
    return segs


def extract_probes(lang: str, hw_script: str, translit: str):
    probes = []
    if lang == "sanskrit":
        for src in (hw_script, translit):
            for tok in re.split(r"[;,/()]+", src):
                t = norm_text(lang, tok)
                if len(t) >= 3:
                    probes.append(t)
    elif lang == "arabic":
        for tok in re.split(r"[؛،/()]+", re.sub(r"\([^)]*\)", "", hw_script)):
            t = re.sub(r"^ال", "", norm_text(lang, tok)).strip()
            if len(t) >= 2:
                probes.append(t)
    else:
        for tok in re.split(r"[；，/：（）()]+", re.sub(r"（[^）]*）|\([^)]*\)", "", hw_script)):
            t = norm_text(lang, tok)
            if len(t) >= 1:
                probes.append(t)
    return list(dict.fromkeys(probes))


def main():
    ap = argparse.ArgumentParser(description="Extract pre-translation glossary & prompt block for an untranslated classical text.")
    ap.add_argument("--lang", required=True, choices=["sanskrit", "arabic", "chinese"])
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--out-tsv", required=True, type=Path)
    ap.add_argument("--out-prompt", required=True, type=Path)
    ap.add_argument("--title", default="")
    args = ap.parse_args()

    m_path = HERE / f"{args.lang}_master_glossary.tsv"
    w_path = HERE / f"{args.lang}_witnesses.tsv"
    with open(m_path, encoding="utf-8", newline="") as f:
        m_rows = list(csv.reader(f, delimiter="\t"))
    with open(w_path, encoding="utf-8", newline="") as f:
        w_rows = list(csv.reader(f, delimiter="\t"))

    header = m_rows[0]
    w_by_tid = {}
    for wr in w_rows[1:]:
        w_by_tid.setdefault(wr[1], []).append(wr)

    segs = load_segments(args.lang, args.input)
    matched = []
    for r in m_rows[1:]:
        probes = extract_probes(args.lang, r[2], r[3])
        locs = []
        hits = 0
        for loc, txt in segs:
            if not txt:
                continue
            hit_here = False
            for pr in probes:
                if args.lang == "chinese" and len(pr) == 1:
                    continue
                if pr in txt:
                    hit_here = True
                    hits += txt.count(pr)
            if hit_here and len(locs) < 6:
                locs.append(loc)
        if hits > 0:
            matched.append((r, hits, ", ".join(locs)))

    args.out_tsv.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out_tsv, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header + ["work_occurrences", "sample_locators"])
        for r, hits, locs in matched:
            w.writerow(r + [hits, locs])

    title = args.title or args.input.name
    lines = [
        f"# PRE-TRANSLATION THREE-PLANE GLOSSARY FOR: {title} ({args.lang.upper()})",
        "# Selected senses with source references from the Three-Plane Master Glossary.",
        "# Digital quotation segments were checked against the named digital texts; scan-cited rows record page references from edition witness lists.",
        "# Follow each frame-specific rendering below; read the primary source-language definition in context first.",
        "",
    ]
    for r, hits, locs in matched:
        lines.append(f"\n{r[2]} ({r[3]}) -> {r[5]}  [hits: {hits}; sample: {locs}]")
        lines.append(f"  Frame: {r[4]}")
        for wr in w_by_tid.get(r[0], [])[:2]:
            lines.append(f"  Primary definition: «{wr[6]}» ({wr[3]}, {wr[4]}) — {wr[7]}")
        lines.append(f"  Scholarship & Contrast: {r[8]} | {r[9]}")

    args.out_prompt.parent.mkdir(parents=True, exist_ok=True)
    args.out_prompt.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Extracted {len(matched)} occurring Three-Plane entries across {len(segs)} segments -> {args.out_tsv.name}, {args.out_prompt.name}")


if __name__ == "__main__":
    main()
