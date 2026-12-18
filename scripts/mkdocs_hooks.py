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
and it appends the same build line to /llms.txt and /llms-core*.txt.

In the copies, relative links are rewritten to absolute raw URLs (an assistant
can open only an address it has seen written out), and every chapter except the
home page gets the standard note "The rule, exactly" taken from
overrides/main.html, so the note has one source.

Registered in mkdocs.yml under `hooks:`. Standard library only.
"""
import datetime
import os
import posixpath
import re
import subprocess
from pathlib import Path

SITE = "https://docs.ab-exit.com/"
LINK = re.compile(r"(\]\()<?([^)\s>]+)>?((?:\s+\"[^\"]*\")?\))")
STAMPED = ("llms.txt", "llms-core.txt", "llms-core-ru.txt")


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

    (raw / "files.txt").write_text(
        "# AB-EXIT: every chapter as plain text. URL <tab> title. Russian first, English under raw/en/.\n"
        "# Build %s, commit %s\n" % (stamp_date, commit) + "\n".join(sorted(listing)) + "\n",
        encoding="utf-8", newline="\n")
    build_line = "Build: %s · commit %s · chapters: %d ru, %d en" % (stamp_date, commit, count["ru"], count["en"])
    (raw / "BUILD.txt").write_text(build_line + "\n", encoding="utf-8", newline="\n")
    for name in STAMPED:
        f = site / name
        if f.is_file():
            text = f.read_text(encoding="utf-8").rstrip("\n")
            if "raw/BUILD.txt" in text[-400:]:
                continue
            f.write_text(text + "\n\n---\n" + build_line + " · " + SITE + "raw/BUILD.txt\n", encoding="utf-8", newline="\n")
    print("mkdocs_hooks: raw tree written - %d ru, %d en, commit %s" % (count["ru"], count["en"], commit))
