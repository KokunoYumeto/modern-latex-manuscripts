# -*- coding: utf-8 -*-
"""
verify_pre_translation_glossaries.py
Programmatic gate verifier for the Three-Plane Pre-Translation Master Glossaries,
verbatim witness tables, and work-specific pre-translation bundles across
Sanskrit, Classical Arabic, Classical Chinese, and Classical Ge'ez.

Checks:
  1. Schema integrity (11 master columns, 9 witness columns, 0 empty fields).
  2. Unique IDs and 100% foreign-key referential integrity (witness.term_id -> master.term_id).
  3. Transliteration hygiene (0 unromanized Devanagari, Arabic, Ethiopic, or CJK characters in transliteration).
  4. Witness verification status (100% verified_exact or scan_checked; 0 unverified).
  5. Authority vs. Attribution guardrail (no uncritiqued missionary/colonial dictionaries in Plane 3).
  6. Lexical standard guardrails (0 occurrences of banned word 'indigenous').
  7. Public-payload hygiene (LF line endings and 0 private host paths across public files).

Usage:
  python -I -B -X utf8 verify_pre_translation_glossaries.py
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MASTER_COLS = [
    "term_id",
    "category",
    "headword_script",
    "transliteration",
    "syntactic_or_domain_frame",
    "english_standard",
    "plane1_corpus_usage",
    "plane2_source_tradition",
    "plane3_modern_scholarship",
    "colonial_or_prior_contrast",
    "works_covered",
]

WITNESS_COLS = [
    "witness_id",
    "term_id",
    "headword",
    "author_or_lexicon",
    "locus",
    "source_file_or_scan",
    "verbatim_quote",
    "plain_english_translation",
    "verification_status",
]

NON_LATIN_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u0900-\u097F\u1200-\u137F\u3400-\u9FFF]")
COLONIAL_UNCITED_RE = re.compile(r"\b(Monier-Williams|Burgess\s*&\s*Whitney|Legge\s+18|Giles\s+1892|Giles\s+1912|Rosen\s+1831)\b")
COLONIAL_CRITIQUE_RE = re.compile(r"(?i)(critique|vs\.|refut|reject|historical|calque|coined)")
INDIGENOUS_RE = re.compile(r"\bindig" + r"enous\b", re.I)
PRIVATE_RE = re.compile("gh" + "p_[A-Za-z0-9]{20}|github_" + "pat_|C:[/\\\\]+Users|" + "App" + "Data")

PUBLIC_FILES = [
    "README.md",
    "SCHEMA_AND_METHOD.md",
    "sanskrit_master_glossary.tsv",
    "sanskrit_witnesses.tsv",
    "arabic_master_glossary.tsv",
    "arabic_witnesses.tsv",
    "chinese_master_glossary.tsv",
    "chinese_witnesses.tsv",
    "geez_master_glossary.tsv",
    "geez_witnesses.tsv",
    "pre_translation_glossary_specimen.tex",
    "verify_pre_translation_glossaries.py",
    "build_translator_glossary.py",
    "compact_book_glossary.py",
]


def check_language(lang: str):
    m_path = HERE / f"{lang}_master_glossary.tsv"
    w_path = HERE / f"{lang}_witnesses.tsv"
    assert m_path.exists(), f"Missing {m_path.name}"
    assert w_path.exists(), f"Missing {w_path.name}"

    with open(m_path, encoding="utf-8", newline="") as f:
        m_rows = list(csv.reader(f, delimiter="\t"))
    assert m_rows[0] == MASTER_COLS, f"{m_path.name} header mismatch: {m_rows[0]}"

    tids = set()
    for idx, r in enumerate(m_rows[1:], start=2):
        assert len(r) == 11, f"{m_path.name} L{idx}: expected 11 cols, got {len(r)}"
        for col_name, cell in zip(MASTER_COLS, r):
            assert cell.strip(), f"{m_path.name} L{idx}: empty {col_name}"
            assert not INDIGENOUS_RE.search(cell), f"{m_path.name} L{idx} ({r[0]}): forbidden word in {col_name}"
        tid = r[0]
        assert tid not in tids, f"{m_path.name} L{idx}: duplicate term_id {tid}"
        tids.add(tid)
        assert not NON_LATIN_RE.search(r[3]), f"{m_path.name} L{idx} ({tid}): non-Latin script in transliteration: {r[3]}"
        m_col = COLONIAL_UNCITED_RE.search(r[8])
        if m_col:
            assert COLONIAL_CRITIQUE_RE.search(r[8]), (
                f"{m_path.name} L{idx} ({tid}): colonial dictionary {m_col[0]} in Plane 3 without explicit critique marker: {r[8]}"
            )

    with open(w_path, encoding="utf-8", newline="") as f:
        w_rows = list(csv.reader(f, delimiter="\t"))
    assert w_rows[0] == WITNESS_COLS, f"{w_path.name} header mismatch: {w_rows[0]}"

    wids = set()
    exact_n = 0
    scan_n = 0
    for idx, r in enumerate(w_rows[1:], start=2):
        assert len(r) == 9, f"{w_path.name} L{idx}: expected 9 cols, got {len(r)}"
        for col_name, cell in zip(WITNESS_COLS, r):
            assert cell.strip(), f"{w_path.name} L{idx}: empty {col_name}"
            assert not INDIGENOUS_RE.search(cell), f"{w_path.name} L{idx} ({r[0]}): forbidden word in {col_name}"
        wid, tid, status = r[0], r[1], r[8]
        assert wid not in wids, f"{w_path.name} L{idx}: duplicate witness_id {wid}"
        wids.add(wid)
        assert tid in tids, f"{w_path.name} L{idx}: unknown term_id {tid}"
        assert status in ("verified_exact", "scan_checked"), f"{w_path.name} L{idx}: invalid verification_status {status}"
        if status == "verified_exact":
            exact_n += 1
        else:
            scan_n += 1

    return len(m_rows) - 1, len(w_rows) - 1, exact_n, scan_n


def main():
    tot_m = tot_w = tot_exact = tot_scan = 0
    for lang in ("sanskrit", "arabic", "chinese", "geez"):
        nm, nw, ne, ns = check_language(lang)
        tot_m += nm
        tot_w += nw
        tot_exact += ne
        tot_scan += ns
        print(f"  [PASS] {lang:8s}: {nm:3d} master entries | {nw:3d} primary witnesses ({ne:3d} verified_exact, {ns:2d} scan_checked, 0 unverified)")

    bundle_dir = HERE / "bundles"
    b_files = sorted(bundle_dir.glob("*.tsv")) if bundle_dir.exists() else []
    for bf in b_files:
        with open(bf, encoding="utf-8", newline="") as f:
            b_rows = list(csv.reader(f, delimiter="\t"))
        assert b_rows and b_rows[0][:11] == MASTER_COLS, f"Bundle header mismatch in {bf.name}"
        for idx, r in enumerate(b_rows[1:], start=2):
            assert len(r) == len(b_rows[0]), f"{bf.name} L{idx}: column count mismatch"
            assert all(c.strip() for c in r[:11]), f"{bf.name} L{idx}: empty core cell"
            assert not any(INDIGENOUS_RE.search(c) for c in r), f"{bf.name} L{idx}: forbidden word found"
        print(f"  [PASS] bundle   {bf.name}: {len(b_rows) - 1} entries")

    checked_pub = 0
    for rel in PUBLIC_FILES:
        fp = HERE / rel
        if not fp.exists():
            continue
        raw = fp.read_bytes()
        assert b"\r\n" not in raw, f"CRLF line endings found in {fp.name}"
        txt = raw.decode("utf-8")
        if fp.name != "verify_pre_translation_glossaries.py":
            hit = PRIVATE_RE.search(txt)
            assert not hit, f"Private path/token in {fp.name}: {hit[0]}"
            assert not INDIGENOUS_RE.search(txt), f"Forbidden word in {fp.name}"
        checked_pub += 1

    if bundle_dir.exists():
        for fp in sorted(bundle_dir.glob("*")):
            if fp.is_file() and fp.suffix in (".tsv", ".txt", ".tex", ".md"):
                raw = fp.read_bytes()
                assert b"\r\n" not in raw, f"CRLF line endings found in bundles/{fp.name}"
                txt = raw.decode("utf-8")
                hit = PRIVATE_RE.search(txt)
                assert not hit, f"Private path/token in bundles/{fp.name}: {hit[0]}"
                assert not INDIGENOUS_RE.search(txt), f"Forbidden word in bundles/{fp.name}"
                checked_pub += 1

    print(
        f"ALL GATES PASSED: {tot_m} Three-Plane master entries, {tot_w} primary witnesses "
        f"({tot_exact} verified_exact, {tot_scan} scan_checked, 0 unverified), {checked_pub} public files LF & path-clean."
    )


if __name__ == "__main__":
    main()
