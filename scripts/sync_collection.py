"""Keep this collection's web page and its library folder in step with the front page and with the editions' own repositories.

page     README.md on main, rendered by GitHub, becomes index.html on the gh-pages branch.
library  every folder in library/ (a git submodule named in .gitmodules) moves to the newest commit of its repository.

Run by .github/workflows/sync.yml whenever README.md or .gitmodules changes, and by hand: python scripts/sync_collection.py page library
Needs the GitHub command line (gh), signed in or with GH_TOKEN. Nothing is written when nothing has changed; no history is rewritten.
Written by Claude Opus 5.6 at effort max, 22 December 2026."""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

OWNER = "KokunoYumeto"
REPO = "repos/%s/modern-latex-manuscripts" % OWNER
WEB = "https://github.com/%s/modern-latex-manuscripts" % OWNER
WHO = {"name": OWNER, "email": "208192274+KokunoYumeto@users.noreply.github.com"}


def api(path, method="GET", body=None, raw=False):
    cmd = ["gh", "api", "-X", method, path]
    if raw:
        cmd += ["-H", "Accept: application/vnd.github.raw"]
    if body is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=None if body is None else json.dumps(body).encode("utf-8"), capture_output=True)
    if r.returncode:
        raise RuntimeError("%s %s: %s" % (method, path, r.stderr.decode("utf-8", "replace")[:300]))
    return r.stdout.decode("utf-8") if raw else json.loads(r.stdout.decode("utf-8") or "null")


def commit(branch, entries, message):
    head = api("%s/git/ref/heads/%s" % (REPO, branch))["object"]["sha"]
    base = api("%s/git/commits/%s" % (REPO, head))["tree"]["sha"]
    tree = api(REPO + "/git/trees", "POST", {"base_tree": base, "tree": entries})["sha"]
    if tree == base:
        return None
    new = api(REPO + "/git/commits", "POST", {"message": message, "tree": tree, "parents": [head], "author": WHO, "committer": WHO})["sha"]
    api("%s/git/refs/heads/%s" % (REPO, branch), "PATCH", {"sha": new, "force": False})
    return new


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mathematical manuscripts in LaTeX</title>
<meta name="description" content="Classical mathematics, transcribed, translated and typeset in LaTeX with AI: Noether, Gauss, Weber, Dirichlet, Riemann, Eisenstein, Lie, Gordan, Steinitz, Kneser, Bianchi, Enriques, Galois, al-Battani, the Chinese classics, Grothendieck. PDF and sources.">
<link rel="stylesheet" href="/assets/ref.css"><link rel="stylesheet" href="/assets/main.css">
<style>body{max-width:64rem}table{font:15px/1.5 system-ui,sans-serif}td,th{vertical-align:top;text-align:left;padding:.4rem .6rem}summary{cursor:pointer}</style></head>
<body><header class="top"><a class="home" href="/">Mathematics, free to read</a>
<nav><a href="/search/">Search</a> <a href="/all/">All repositories</a> <a href="%s">GitHub</a></nav></header>
<main>
%s
</main>
<footer class="bottom">Also at this address: <a href="open-logic-interslavic/">Open Logic in Interslavic</a> and
<a href="interlanguage/allocating-ai-translation-compute/">a study on where AI translation helps the most readers</a>.
This page is made from the <a href="%s#readme">front page of the collection</a> at every change.</footer>
</body></html>
"""


def page():
    html = api("markdown", "POST", {"text": api(REPO + "/contents/README.md", raw=True), "mode": "markdown", "context": OWNER + "/modern-latex-manuscripts"}, raw=True)
    html = re.sub(r'<div class="markdown-heading"><(h\d) class="heading-element">(.*?)</\1><a id="user-content-([^"]+)".*?</a></div>', r'<\1 id="\3">\2</\1>', html, flags=re.S)
    html = re.sub(r"</?markdown-accessiblity-table[^>]*>", "", html).replace(' rel="nofollow"', "")

    def full(m):
        path, _, mark = m.group(2).partition("#")
        return '%s="%s/%s/main/%s%s"' % (m.group(1), WEB, "tree" if path.endswith("/") else "blob", path.strip("/"), "#" + mark if mark else "")
    html = re.sub(r'(href|src)="(?!https?:|#|mailto:|/)([^"]+)"', full, html)
    done = commit("gh-pages", [{"path": "index.html", "mode": "100644", "type": "blob", "content": PAGE % (WEB, html.strip(), WEB)}], "Web page: made from the front page of the collection")
    print("page:", done or "already current")
    if done:
        try:
            api(REPO + "/pages/builds", "POST")
        except RuntimeError as e:
            print("the page builds by itself; the request for a build was not taken:", str(e)[:160])


def library():
    names = re.findall(r"^\s*path = library/(\S+)", api(REPO + "/contents/.gitmodules", raw=True), re.M)
    have = {x["path"]: x["sha"] for x in api(REPO + "/git/trees/HEAD:library")["tree"] if x["type"] == "commit"}

    def newest(name):
        try:
            return name, api("repos/%s/%s/commits/HEAD" % (OWNER, name))["sha"]
        except RuntimeError as e:
            print("library: %s left as it is (%s)" % (name, str(e)[:120]))
            return name, have.get(name)
    with ThreadPoolExecutor(8) as pool:
        now = dict(pool.map(newest, names))
    moved = [n for n in names if now[n] and now[n] != have.get(n)]
    if not moved:
        return print("library: already current,", len(names), "repositories")
    done = commit("main", [{"path": "library/" + n, "mode": "160000", "type": "commit", "sha": now[n]} for n in moved], "Library: newest state of %d editions" % len(moved))
    print("library:", done, "|", len(moved), "of", len(names), "moved, new:", ", ".join(n for n in moved if n not in have) or "none")


if __name__ == "__main__":
    for step in sys.argv[1:] or ["page", "library"]:
        {"page": page, "library": library}[step]()
