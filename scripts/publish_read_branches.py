#!/usr/bin/env python3
"""Publish the current text as two branches for reading: read-ru and read-en.

Why. An assistant that imports a GitHub repository (Gemini: "Import code") takes
the whole tree. The main branch carries both languages, an archive of superseded
files (en/, ru/, v6.53*) and service files, so a reader mixes old and new. Each
reading branch holds only the chapters in force in one language, plus a README
with the core. An import of the branch URL always gets the latest text:

    https://github.com/Denis-Kliavlin/ab-exit/tree/read-ru
    https://github.com/Denis-Kliavlin/ab-exit/tree/read-en

Source: site/raw/ written by scripts/mkdocs_hooks.py, so run a site build first.
Each branch is one commit, force-pushed (history is not kept: the history is in main).
The commit message starts with [CF-Pages-Skip] so that Cloudflare Pages does not
try to build these branches.

Run by .github/workflows/read-branches.yml on every push to main; can be run by hand:
    python scripts/publish_read_branches.py           # build the trees and push
    python scripts/publish_read_branches.py --dry-run # build the trees only
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.parent
RAW = ROOT / "site" / "raw"
DOCS = ROOT / "docs"
SITE = "https://docs.ab-exit.com/"
NOWIN = {"creationflags": 0x08000000} if os.name == "nt" else {}

README = {
    "ru": ("llms-core-ru.txt", """# AB-EXIT — текущий текст репозитория (ветка для чтения)

Эта ветка собирается автоматически из ветки `main` при каждом изменении и содержит только
действующий текст: все главы по-русски, без архива старых версий и без служебных файлов.
Править её не нужно: правки делаются в `main`, сайт — {site}

{build}

Как читать. Сначала ядро (ниже). Авторитетные страницы: `01-introduction/001d-exact-answers.md`
и `08-implementation/048m-charter.md`; если глава с ними расходится, верны они. Указатель
возражений: `01-introduction/001g-objections-index.md`. Оглавление: `index.md`.

---

"""),
    "en": ("llms-core.txt", """# AB-EXIT — the current text of the repository (a branch for reading)

This branch is built automatically from `main` on every change and holds only the text in
force: every chapter in English, with no archive of superseded versions and no service files.
Do not edit it: changes are made in `main`; the site is {site}en/

{build}

How to read. The core first (below). The authoritative pages are
`01-introduction/001d-exact-answers.md` and `08-implementation/048m-charter.md`; where a
chapter disagrees with them, they are correct. Index of objections:
`01-introduction/001g-objections-index.md`. Table of contents: `index.md`.

---

"""),
}


def git(args, cwd, capture=False):
    r = subprocess.run(["git"] + args, cwd=cwd, check=True, capture_output=capture, text=True, **NOWIN)
    return r.stdout.strip() if capture else ""


def remote():
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if token and repo:
        return "https://x-access-token:%s@github.com/%s.git" % (token, repo)
    return git(["remote", "get-url", "origin"], ROOT, capture=True)


def identity():
    if os.environ.get("GITHUB_ACTIONS"):
        return "github-actions[bot]", "41898282+github-actions[bot]@users.noreply.github.com"
    return git(["config", "user.name"], ROOT, capture=True), git(["config", "user.email"], ROOT, capture=True)


def build_tree(lang, dst):
    src = RAW / "en" if lang == "en" else RAW
    prefix = SITE + ("raw/en/" if lang == "en" else "raw/")
    n = 0
    for p in sorted(src.rglob("*.md")):
        rel = p.relative_to(src)
        if lang == "ru" and rel.parts[0] == "en":
            continue
        text = p.read_text(encoding="utf-8").replace("](" + prefix, "](/")
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
        n += 1
    build = (RAW / "BUILD.txt").read_text(encoding="utf-8").strip()
    core_name, head = README[lang]
    core = (DOCS / core_name).read_text(encoding="utf-8")
    (dst / "README.md").write_text(head.format(site=SITE, build=build) + core, encoding="utf-8", newline="\n")
    return n, build


def main():
    dry = "--dry-run" in sys.argv
    if not (RAW / "BUILD.txt").is_file():
        raise SystemExit("site/raw/ not found: build the site first")
    url = None if dry else remote()
    name, email = ("x", "x") if dry else identity()
    for lang in ("ru", "en"):
        branch = "read-" + lang
        tmp = Path(tempfile.mkdtemp(prefix="abx-read-"))
        try:
            n, build = build_tree(lang, tmp)
            print("%s: %d chapters" % (branch, n))
            if dry:
                continue
            git(["init", "-q", "-b", branch], tmp)
            git(["add", "-A"], tmp)
            git(["-c", "user.name=" + name, "-c", "user.email=" + email, "-c", "core.autocrlf=false",
                 "commit", "-q", "-m", "[CF-Pages-Skip] Current text for reading. " + build], tmp)
            git(["push", "-q", "-f", url, "HEAD:refs/heads/" + branch], tmp)
            print("%s: pushed" % branch)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
