#!/usr/bin/env python3
"""Exporte un tome en un seul fichier HTML (lisible, imprimable en PDF) et en texte brut.

Usage :
    python3 scripts/export-tome.py            # tome 1 -> exports/la-rouille-tome1.html et .txt
    python3 scripts/export-tome.py --tome 2
Réutilise l'analyse des chapitres de build-epub.py (mêmes marqueurs : ####, >, >>).
"""
import argparse, importlib.util, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
spec = importlib.util.spec_from_file_location("be", os.path.join(ROOT, "scripts", "build-epub.py"))
be = importlib.util.module_from_spec(spec); spec.loader.exec_module(be)

CSS = """
:root { --ink:#1d1a17; --paper:#fbf8f2; --rust:#8a3f1d; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --ink:#e8dfd2; --paper:#15130f; --rust:#d9804f; } }
body { background: var(--paper); color: var(--ink); font: 1.12rem/1.65 Georgia, "Times New Roman", serif; margin: 0; padding: 0 16px; }
main { max-width: 36em; margin: 0 auto; padding: 3em 0 6em; }
.titre { text-align: center; padding: 6em 0 4em; page-break-after: always; }
.titre h1 { font-size: 2.6em; letter-spacing: .2em; text-transform: uppercase; font-weight: normal; margin: 0 0 .3em; }
.titre p { font-style: italic; margin: .3em 0; }
nav.toc { page-break-after: always; margin-bottom: 4em; }
nav.toc h2 { text-align: center; font-weight: normal; letter-spacing: .1em; }
nav.toc ol { list-style: none; padding: 0; }
nav.toc li { margin: .3em 0; }
nav.toc a { color: inherit; text-decoration: none; }
nav.toc .label { color: var(--rust); font-size: .85em; margin-right: .5em; }
section.chap { page-break-before: always; padding-top: 3em; }
section.chap h1 { text-align: center; font-weight: normal; font-size: 1.7em; margin: 0 0 .4em; }
section.chap h1 .label { display: block; font-size: .5em; letter-spacing: .25em; text-transform: uppercase; color: var(--rust); margin-bottom: .8em; }
h2 { text-align: center; font-weight: normal; color: var(--rust); font-size: 1.15em; margin: 2em 0 1em; }
p { margin: 0; text-indent: 1.4em; text-align: justify; hyphens: auto; }
p.first, h2 + p, p.sep + p, p.lieu + p { text-indent: 0; }
p.sep { text-align: center; text-indent: 0; margin: 1.6em 0; letter-spacing: .6em; color: var(--rust); }
p.lieu { text-align: center; text-indent: 0; font-style: italic; color: var(--rust); margin: 0 0 2.2em; }
p.ecrit { text-indent: 0; margin: .35em 1em .35em 2em; font-style: italic; text-align: left; }
p.archive { text-indent: 0; margin: .35em 1em .35em 2em; font-family: Helvetica, Arial, sans-serif; font-size: .88em; text-align: left; border-left: 1px solid var(--rust); padding-left: .7em; }
p.archive em { font-style: normal; }
@media print { body { background: #fff; color: #000; font-size: 11.5pt; } main { max-width: none; padding: 0; } }
"""


def html_body(c):
    out, first = [], True
    for kind, text in c["blocks"]:
        if kind == "hr":
            out.append('<p class="sep">· · ·</p>'); first = True
        elif kind == "h":
            out.append("<h2>%s</h2>" % be.esc(text)); first = True
        elif kind == "d":
            out.append('<p class="lieu">%s</p>' % be.inline(text)); first = True
        elif kind == "q":
            out.append('<p class="ecrit">%s</p>' % be.inline(text)); first = False
        elif kind == "a":
            out.append('<p class="archive">%s</p>' % be.inline(text)); first = False
        else:
            out.append("<p%s>%s</p>" % (' class="first"' if first else "", be.inline(text))); first = False
    return "\n".join(out)


def heading(c):
    if c["label"] and c["label"] != c["title"]:
        return '<h1><span class="label">%s</span>%s</h1>' % (be.esc(c["label"]), be.esc(c["title"]))
    return "<h1>%s</h1>" % be.esc(c["title"])


def plain(s):
    return re.sub(r"\*([^*]+)\*", r"\1", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tome", default="1")
    ap.add_argument("--author", default="Yann Vallet")
    ap.add_argument("--from", dest="start", type=int, help="commencer au chapitre N (numéro affiché)")
    a = ap.parse_args()
    if a.tome == "1":
        src, title, subtitle, slug = be.SRC, be.TITLE, "Tome 1", "la-rouille-tome1"
    else:
        t = be.TOMES[a.tome]
        src, title, subtitle, slug = t["src"], t["title"], "La Rouille, tome %s" % a.tome, "la-rouille-tome%s" % a.tome
    files = sorted(f for f in os.listdir(src) if f.endswith(".md"))
    chapters = [be.parse(os.path.join(src, f), i + 1) for i, f in enumerate(files)]
    if a.start:
        k = next(i for i, c in enumerate(chapters) if c["n"] == a.start)
        chapters = chapters[k:]
        slug += "-depuis-ch%d" % a.start
        subtitle += ", à partir du chapitre %d" % a.start

    toc = "".join('<li><a href="#%s"><span class="label">%s</span>%s</a></li>' % (
        c["id"], be.esc(c["label"]) if c["label"] != c["title"] else "", be.esc(c["title"])) for c in chapters)
    secs = "\n".join('<section class="chap" id="%s">%s\n%s</section>' % (c["id"], heading(c), html_body(c)) for c in chapters)
    doc = ('<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>%s</title><style>%s</style></head><body><main>'
           '<div class="titre"><h1>%s</h1><p>%s</p><p>%s</p></div>'
           '<nav class="toc"><h2>Sommaire</h2><ol>%s</ol></nav>%s</main></body></html>\n') % (
        be.esc(title), CSS, be.esc(title), be.esc(subtitle), be.esc(a.author), toc, secs)

    lines = [title.upper(), subtitle, a.author, "", ""]
    for c in chapters:
        lines += ["", "=" * 60, (c["label"] + " — " + c["title"]) if c["label"] != c["title"] else c["title"], "=" * 60, ""]
        for kind, text in c["blocks"]:
            if kind == "hr":
                lines += ["                    * * *", ""]
            elif kind == "h":
                lines += ["", "— " + plain(text) + " —", ""]
            elif kind == "d":
                lines += ["(" + plain(text) + ")", ""]
            elif kind in ("q", "a"):
                lines += ["    " + plain(text), ""]
            else:
                lines += [plain(text), ""]

    os.makedirs(os.path.join(ROOT, "exports"), exist_ok=True)
    hp = os.path.join(ROOT, "exports", slug + ".html")
    tp = os.path.join(ROOT, "exports", slug + ".txt")
    open(hp, "w", encoding="utf-8").write(doc)
    open(tp, "w", encoding="utf-8").write("\n".join(lines))
    words = sum(len(t.split()) for c in chapters for k, t in c["blocks"] if t)
    print("Export : %s et %s — %d sections, ~%d mots" % (os.path.relpath(hp, ROOT), os.path.relpath(tp, ROOT), len(chapters), words))


if __name__ == "__main__":
    main()
