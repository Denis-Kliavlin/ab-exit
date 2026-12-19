"""MkDocs hook: publish every Markdown source as plain text under /raw/.

Why. An HTML page of this site is about 170 KB, and the article starts at about
80 % of it: the book-style navigation comes first. A reader with a small fetch
budget (most AI assistants) is cut off before the text. The raw tree gives the
same chapter as plain text, with nothing in front of it.

What it writes into the built site (nothing in docs/ is touched):
  /raw/<path>.md       Russian source of every chapter
  /raw/en/<path>.md    English source (the Russian one where no translation exists)
  /raw/index.md, /raw/en/index.md   the table of contents with links to the raw files
  /raw/files.txt       every raw URL with its title, one per line
  /raw/BUILD.txt       build time and commit, to check that a reader fetched the live site
  /text/index.html     an ordinary HTML page listing every raw file (a crawler follows HTML links)
  /download/ab-exit-ru.zip, /download/ab-exit-en.zip   the whole current text as ten volumes in
                       one archive, for an assistant that reads attached files (and the volumes
                       themselves, /download/ab-exit-<lang>-NN.md)
and it appends the same build line to /llms.txt and /llms-core*.txt, and adds the raw files,
the llms files and /text/ to sitemap.xml: some assistants open only addresses that a search
index already knows.

In the copies, relative links are rewritten to absolute raw URLs (an assistant
can open only an address it has seen written out), and every chapter except the
home page gets the standard note "The rule, exactly" taken from
overrides/main.html, so the note has one source.

Registered in mkdocs.yml under `hooks:`. Standard library only.
"""
import datetime
import gzip
import html
import os
import posixpath
import re
import subprocess
import zipfile
from pathlib import Path

SITE = "https://docs.ab-exit.com/"
LINK = re.compile(r"(\]\()<?([^)\s>]+)>?((?:\s+\"[^\"]*\")?\))")
SITEMAP_MARK = "<!-- plain-text copies for readers without a browser -->"
ENTRY = [  # (file at the site root, Russian label, English label)
    ("llms.txt", "карта для ИИ-читателя", "the map for an AI reader"),
    ("llms-core-ru.txt", "ядро одним файлом, по-русски", "the core in one file, Russian"),
    ("llms-core.txt", "ядро одним файлом, по-английски", "the core in one file, English"),
    ("llms-core-ru-1.txt", "ядро частями по 5 КБ, по-русски (часть 1, дальше по ссылкам)", "the core in 5 KB parts, Russian (part 1, each links to the next)"),
    ("llms-core-1.txt", "ядро частями по 5 КБ, по-английски", "the core in 5 KB parts, English"),
    ("llms-full-ru.txt", "все действующие правила одним файлом, по-русски", "the complete current rules in one file, Russian"),
    ("llms-full.txt", "все действующие правила одним файлом, по-английски", "the complete current rules in one file, English"),
    ("raw/files.txt", "все адреса текстовых версий, по одному в строке", "every plain-text address, one per line"),
    ("download/ab-exit-ru.zip", "весь текущий текст по-русски: десять томов в одном архиве, чтобы прикрепить к чату ассистента", "the whole current text in Russian: ten volumes in one archive, to attach to an assistant's chat"),
    ("download/ab-exit-en.zip", "весь текущий текст по-английски: десять томов в одном архиве", "the whole current text in English: ten volumes in one archive"),
]
VOLUMES = 10
VOL = {
    "ru": ("# AB-EXIT — том %d из %d", "В этом томе", "ФАЙЛ", "Весь текущий текст AB-EXIT десятью томами; собирается из репозитория при каждом изменении."),
    "en": ("# AB-EXIT — volume %d of %d", "In this volume", "FILE", "The whole current text of AB-EXIT in ten volumes; rebuilt from the repository on every change."),
}


def _volumes(site, items, lang, build_line, notice):
    """The whole text as at most VOLUMES files plus one zip of them."""
    items = sorted(items, key=lambda it: (0 if it[0] == "index.md" else 1, it[0]))
    total = sum(len(it[2]) for it in items) or 1
    vols, done = [[] for _ in range(VOLUMES)], 0
    for it in items:
        vols[min(VOLUMES - 1, int(done * VOLUMES / total))].append(it)
        done += len(it[2])
    vols = [v for v in vols if v]
    title, inside, file_word, about = VOL[lang]
    out = site / "download"
    out.mkdir(parents=True, exist_ok=True)
    names = []
    bar = "=" * 72
    for k, vol in enumerate(vols, 1):
        head = [title % (k, len(vols)), "", "> " + about, "> " + build_line + " · " + SITE, ">", notice, "", inside + ":"]
        head += ["- %s — %s" % (rel, t) for rel, t, _ in vol]
        body = []
        for rel, t, text in vol:
            page = SITE + ("en/" if lang == "en" else "") + ("" if rel == "index.md" else rel[:-3] + "/")
            body += ["", bar, "%s: %s · %s" % (file_word, rel, page), bar, "", text.rstrip("\n")]
        name = "ab-exit-%s-%02d.md" % (lang, k)
        (out / name).write_text("\n".join(head + body) + "\n", encoding="utf-8", newline="\n")
        names.append(name)
    with zipfile.ZipFile(out / ("ab-exit-%s.zip" % lang), "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in names:
            z.write(out / name, name)
    return len(names)


def _text_page(site, pages, build_line):
    """An ordinary HTML page with a link to every raw file."""
    def items(rows):
        return "\n".join('<li><a href="%s">%s</a></li>' % (html.escape(u), html.escape(t)) for u, t in rows)
    entry_rows = [
        '<li><a href="%s%s">%s</a> — %s · %s</li>' % (SITE, f, f, html.escape(ru), html.escape(en))
        for f, ru, en in ENTRY if (site / f).is_file()
    ]
    for p in sorted(site.glob("llms-core-ru-[0-9]*.txt")) + sorted(site.glob("llms-core-[0-9]*.txt")):
        if p.name in ("llms-core-ru-1.txt", "llms-core-1.txt"):
            continue
        is_ru = p.name.startswith("llms-core-ru-")
        part_num = p.stem.rsplit("-", 1)[-1]
        label = ("ядро по-русски, часть %s" % part_num) if is_ru else ("the core in English, part %s" % part_num)
        entry_rows.append('<li><a href="%s%s">%s</a> — %s</li>' % (SITE, p.name, p.name, html.escape(label)))
    entry = "\n".join(entry_rows)
    page = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AB-EXIT — текстовые версии всех глав · plain-text versions of all chapters</title>
<meta name="description" content="Каждая глава AB-EXIT чистым текстом, без меню. Every chapter of AB-EXIT as plain text, with no navigation.">
<link rel="canonical" href="%(site)stext/">
<style>body{font:16px/1.55 system-ui,sans-serif;max-width:52rem;margin:2rem auto;padding:0 1rem;color:#1a1a1a;background:#fff}a{color:#0b57d0}li{margin:.25rem 0}h1{font-size:1.5rem}h2{margin-top:2rem}small{color:#666}@media(prefers-color-scheme:dark){body{background:#111;color:#e6e6e6}a{color:#8ab4f8}small{color:#999}}</style>
</head>
<body>
<h1>AB-EXIT — текстовые версии всех глав</h1>
<p>Каждая глава сайта <a href="%(site)s">docs.ab-exit.com</a> чистым текстом, без меню и оформления: для чтения с экрана, для печати и для ИИ-ассистентов, которые получают только начало страницы. Копии пересобираются из репозитория при каждом изменении.</p>
<p lang="en">Every chapter of <a href="%(site)sen/">docs.ab-exit.com</a> as plain text, with no navigation or styling: for screen readers, for printing and for AI assistants that receive only the beginning of a page. The copies are rebuilt from the repository on every change.</p>
<p><small>%(build)s</small></p>
<h2>С чего начать · Start here</h2>
<ul>
%(entry)s
</ul>
<h2 id="ru">Все главы по-русски</h2>
<ul>
%(ru)s
</ul>
<h2 id="en" lang="en">All chapters in English</h2>
<ul lang="en">
%(en)s
</ul>
</body>
</html>
""" % {"site": SITE, "build": html.escape(build_line), "entry": entry, "ru": items(pages["ru"]), "en": items(pages["en"])}
    out = site / "text" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8", newline="\n")


def _sitemap(site, urls, day):
    """Add the plain-text files to sitemap.xml (and its .gz)."""
    f = site / "sitemap.xml"
    if not f.is_file():
        return 0
    xml = f.read_text(encoding="utf-8")
    if SITEMAP_MARK in xml or "</urlset>" not in xml:
        return 0
    block = "    " + SITEMAP_MARK + "\n" + "".join(
        "    <url>\n        <loc>%s</loc>\n        <lastmod>%s</lastmod>\n    </url>\n" % (html.escape(u), day) for u in urls)
    xml = xml.replace("</urlset>", block + "</urlset>")
    f.write_text(xml, encoding="utf-8", newline="\n")
    with gzip.GzipFile(filename=str(site / "sitemap.xml.gz"), mode="wb", mtime=0) as g:
        g.write(xml.encode("utf-8"))
    return len(urls)


def _commit(root):
    sha = os.environ.get("CF_PAGES_COMMIT_SHA") or os.environ.get("GITHUB_SHA") or ""
    if not sha:
        try:
            kw = {"creationflags": 0x08000000} if os.name == "nt" else {}
            sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True,
                                 text=True, timeout=10, **kw).stdout.strip()
        except Exception:
            sha = ""
    return sha[:7] or "unknown"


def _to_raw(url, docs=None):
    """Site page URL -> raw URL; anything else unchanged."""
    if not url.startswith(SITE):
        return url
    path = url[len(SITE):]
    if not path.endswith("/") or path in ("", "en/"):
        return url
    path = path.rstrip("/")
    prefix = "raw/"
    if path.startswith("en/"):
        prefix, path = "raw/en/", path[3:]
    if docs is not None and not (docs / (path + ".md")).is_file() and (docs / path / "index.md").is_file():
        path += "/index"
    return SITE + prefix + path + ".md"


def _notices(root, docs):
    """The standard note from overrides/main.html as Markdown, per language."""
    html = (root / "overrides" / "main.html").read_text(encoding="utf-8")
    m = re.search(r'\{% if loc == "en" %\}(.*?)\{% else %\}(.*?)\{% endif %\}', html, flags=re.S)
    if not m:
        raise SystemExit("mkdocs_hooks: the standard note was not found in overrides/main.html")
    out = {}
    for lang, block in (("en", m.group(1)), ("ru", m.group(2))):
        paras = re.findall(r"<p>(.*?)</p>", block, flags=re.S)
        if len(paras) != 2:
            raise SystemExit("mkdocs_hooks: expected two paragraphs of the standard note, got %d" % len(paras))
        lines = []
        for p in paras:
            p = re.sub(r"<strong>(.*?)</strong>", r"**\1**", p)
            p = re.sub(r'<a href="([^"]+)">(.*?)</a>', lambda a: "[%s](%s)" % (a.group(2), _to_raw(a.group(1), docs)), p)
            p = re.sub(r"<[^>]+>", "", p)
            lines.append("> " + " ".join(p.split()))
        out[lang] = "\n>\n".join(lines)
    return out


def _rewrite_links(text, rel_ru, lang, docs):
    """Relative links -> absolute URLs (raw for chapters, site root for other files)."""
    base = posixpath.dirname(rel_ru)
    prefix = "raw/en/" if lang == "en" else "raw/"

    def fix(m):
        target = m.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:", "tel:")):
            return m.group(0)
        path, _, frag = target.partition("#")
        if not path:
            return m.group(0)
        res = posixpath.normpath(posixpath.join(base, path))
        if res.startswith(".."):
            return m.group(0)
        if res.endswith(".md"):
            res_ru = res[:-6] + ".md" if res.endswith(".en.md") else res
            if not (docs / res_ru).is_file():
                return m.group(0)
            url = SITE + prefix + res_ru
        elif (docs / res).is_file():
            url = SITE + res
        else:
            return m.group(0)
        return m.group(1) + url + ("#" + frag if frag else "") + m.group(3)

    return LINK.sub(fix, text)


def _title(text, fallback):
    m = re.search(r"^# (.+)$", text, flags=re.M)
    return m.group(1).strip() if m else fallback


def on_post_build(config, **kwargs):
    docs = Path(config["docs_dir"])
    site = Path(config["site_dir"])
    root = Path(config["config_file_path"]).parent
    raw = site / "raw"
    notices = _notices(root, docs)
    stamp_date = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    commit = _commit(root)
    head = {
        "en": "> Plain-text copy of {page} · build {date} · commit {commit} · all chapters: " + SITE + "raw/en/index.md",
        "ru": "> Текстовая копия страницы {page} · сборка {date} · коммит {commit} · все главы: " + SITE + "raw/index.md",
    }

    sources = sorted(p.relative_to(docs).as_posix() for p in docs.rglob("*.md"))
    ru_files = [s for s in sources if not s.endswith(".en.md")]
    en_files = {s[:-6] + ".md" for s in sources if s.endswith(".en.md")}
    listing = []
    pages = {"ru": [], "en": []}
    bundle = {"ru": [], "en": []}
    count = {"ru": 0, "en": 0}

    for rel_ru in ru_files:
        for lang in ("ru", "en"):
            src_rel = rel_ru
            if lang == "en" and rel_ru in en_files:
                src_rel = rel_ru[:-3] + ".en.md"
            text = (docs / src_rel).read_text(encoding="utf-8").replace("\r\n", "\n")
            text = _rewrite_links(text, rel_ru, lang, docs)
            page_path = rel_ru[:-3]
            is_home = page_path == "index"
            page_url = SITE + ("en/" if lang == "en" else "") + ("" if is_home else page_path + "/")
            note = head[lang].format(page=page_url, date=stamp_date, commit=commit)
            if not is_home:
                note += "\n>\n" + notices[lang]
            lines = text.split("\n")
            if lines and lines[0].startswith("# "):
                body = lines[0] + "\n\n" + note + "\n" + "\n".join(lines[1:])
            else:
                body = note + "\n\n" + text
            out_rel = ("en/" if lang == "en" else "") + rel_ru
            dst = raw / out_rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(body, encoding="utf-8", newline="\n")
            count[lang] += 1
            listing.append("%sraw/%s\t%s" % (SITE, out_rel, _title(text, page_path)))
            pages[lang].append((SITE + "raw/" + out_rel, _title(text, page_path)))
            bundle[lang].append((rel_ru, _title(text, page_path), text))

    (raw / "files.txt").write_text(
        "# AB-EXIT: every chapter as plain text. URL <tab> title. Russian first, English under raw/en/.\n"
        "# Build %s, commit %s\n" % (stamp_date, commit) + "\n".join(sorted(listing)) + "\n",
        encoding="utf-8", newline="\n")
    build_line = "Build: %s · commit %s · chapters: %d ru, %d en" % (stamp_date, commit, count["ru"], count["en"])
    (raw / "BUILD.txt").write_text(build_line + "\n", encoding="utf-8", newline="\n")
    stamped = [site / "llms.txt"] + sorted(site.glob("llms-core*.txt"))
    for f in stamped:
        if f.is_file():
            text = f.read_text(encoding="utf-8").rstrip("\n")
            if "raw/BUILD.txt" in text[-400:]:
                continue
            f.write_text(text + "\n\n---\n" + build_line + " · " + SITE + "raw/BUILD.txt\n", encoding="utf-8", newline="\n")
    for lang in ("ru", "en"):
        n = _volumes(site, bundle[lang], lang, build_line, notices[lang])
        print("mkdocs_hooks: %s - %d volumes and a zip in /download/" % (lang, n))
    _text_page(site, pages, build_line)
    in_map = [SITE + "text/"] + [SITE + f.name for f in stamped if f.is_file()]
    in_map += [SITE + n for n in ("llms-full.txt", "llms-full-ru.txt", "protocol-facts.json", "raw/files.txt") if (site / n).is_file()]
    in_map += [u for lang in ("ru", "en") for u, _ in pages[lang]]
    added = _sitemap(site, in_map, stamp_date[:10])
    if added:
        print("mkdocs_hooks: %d plain-text addresses added to sitemap.xml" % added)
    print("mkdocs_hooks: raw tree written - %d ru, %d en, commit %s" % (count["ru"], count["en"], commit))
