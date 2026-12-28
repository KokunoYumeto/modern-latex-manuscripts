# -*- coding: utf-8 -*-
'''Looks up every quotation of quotations.tsv and relations.tsv in the text that it names.

    python check.py FOLDER

FOLDER holds the files of the OpenITI corpus that texts.tsv names (https://github.com/OpenITI/RELEASE), and as
ro-ar.tex, zij-ar.tex and zijtab-ar.tex the Arabic text of al-Khwarizmi's Algebra and of al-Battani's Zij from our
repositories al-khwarizmi-public and al-battani. Vowel signs, the forms of alif and hamza, page marks and everything
that is not an Arabic letter are left out of the comparison. Where words are left out of a quotation (……), each piece is
looked up by itself.
Gemini 4 Carbon (Google) at high effort, December 2026; paths and messages by Claude Opus 5.6 at effort max. CC0 1.0.'''
import csv, pathlib, re, sys

def norm(s):
    s = re.sub(r"PageV\d+P\d+|ms\d+", " ", s)
    s = re.sub(r"[\u064B-\u065F\u0670\u0640\u06DF-\u06ED]", "", s)
    s = re.sub(r"[أإآٱ]", "ا", s).replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي").replace("ة", "ه")
    return re.sub(r"\s+", " ", re.sub(r"[^\u0621-\u064A\s]", " ", s)).strip()

here, texts, cache = pathlib.Path(__file__).resolve().parent, pathlib.Path(sys.argv[1]), {}
def text(name):
    if name not in cache:
        t = (texts / name).read_text("utf-8", errors="replace"); i = t.find("#META#Header#End#")
        t = t[i + 17:] if i >= 0 else t
        if name == "ro-ar.tex": t = re.sub(r"\{([^}]*)\}", r"\1", re.sub(r"^@\d+|FIG\d+|[<>¶۞]", " ", t, flags=re.M))
        elif name.endswith(".tex"):   # three readings of the LaTeX: commands with their first argument taken out, commands alone, notes on the print
            t = re.sub(r"\\[A-Za-z]+\*?(\{[^}]*\})?|[{}]", " ", t) + " ١٠١٠١ " + re.sub(r"\\[A-Za-z]+\*?|[{}]", " ", t) + " ١٠١٠١ " + re.sub(r"\\[A-Za-z]+\*?|[{}]", " ", re.sub(r"\\PrNote\{[^{}]*\}\{[^{}]*\}\{(?:[^{}]|\{[^{}]*\})*\}", " ", t))
        else: t = t + " ١٠١٠١ " + re.sub(r"<[^<>]*>", " ", t)   # words that an editor supplied
        cache[name] = norm(t)
    return cache[name]

missing = n = 0
for table, number, words in (("quotations.tsv", "quote_id", "verbatim_arabic_quotation"), ("relations.tsv", "edge_id", "verbatim_arabic_evidence")):
    for r in csv.DictReader(open(here / table, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        n += 1
        if not all(p in text(r["primary_file"]) for p in map(norm, re.split(r"…+|\.{3,}", r[words]))): missing += 1; print("not found:", r[number], r["primary_file"], r[words][:60])
print(n, "sentences looked up in", len(cache), "texts;", missing, "not found")
sys.exit(bool(missing))
