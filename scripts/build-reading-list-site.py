#!/usr/bin/env python3
"""Build the interactive reading list explorer in docs/ from README.md.

The README is the only source of truth. This script reads the
"## Reading list" section (up to "## My notes"), parses every primary entry
in the compact list form

    - <img src="assets/reading-list/icons/<icon>.svg" alt="<Alt>" height="20"> **[Title](url)**: Short note. Also: [label](url), [label](url).

The icon must match the entry type (YouTube for videos, playlists and YouTube
channels, a type icon otherwise).

and writes:

    docs/data.json  machine readable list (committed, served by GitHub Pages)
    docs/data.js    the same data as a script, so index.html also works
                    when opened straight from disk (file://)

Every parsed entry is rebuilt back into a markdown line and compared with the
original README line. If a single character differs, the build fails, so the
site cannot silently drop or change an entry, a URL, a note or an Also link.

Usage (from the repository root, Python 3.9+, standard library only):

    python3 scripts/build-reading-list-site.py
    python3 scripts/build-reading-list-site.py check   # verify only, write nothing
"""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DOCS = ROOT / "docs"

START_HEADING = "## Reading list"
END_HEADING = "## My notes"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
ENTRY_RE = re.compile(
    r'^- <img src="assets/reading-list/icons/(?P<icon>[a-z]+)\.svg" alt="(?P<alt>[^"]+)" height="20"> '
    r"\*\*\[(?P<title>[^\]]+)\]\((?P<url>[^)\s]+)\)\*\*: (?P<rest>.+)$"
)
ICON_ALT = {"youtube": "YouTube", "course": "Course", "paper": "Paper", "book": "Book",
            "documentation": "Documentation", "repository": "Repository", "newsletter": "Newsletter", "article": "Article"}
ALSO_SPLIT = " Also: "
ALSO_ITEM_RE = re.compile(r"\[(?P<label>[^\]]+)\]\((?P<url>[^)\s]+)\)(?P<paid> \(paid\))?")

TYPE_LABELS = {
    "video": "Video",
    "playlist": "Playlist",
    "course": "Course",
    "paper": "Paper",
    "book": "Book",
    "documentation": "Documentation",
    "repository": "Repository or tool",
    "channel": "Newsletter or channel",
    "other": "Other",
}


def slugify(text):
    """GitHub style heading anchor, so #hash links match the README."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def youtube_info(url):
    p = urlparse(url)
    if p.netloc not in ("www.youtube.com", "youtube.com", "m.youtube.com", "youtu.be"):
        return None
    if p.netloc == "youtu.be":
        return {"kind": "video", "id": p.path.strip("/")}
    if p.path == "/watch":
        vid = parse_qs(p.query).get("v", [None])[0]
        return {"kind": "video", "id": vid}
    if p.path == "/playlist":
        return {"kind": "playlist", "id": None}
    if p.path.startswith("/@") or p.path.startswith("/c/") or p.path.startswith("/channel/"):
        return {"kind": "channel", "id": None}
    return {"kind": "other", "id": None}


def infer_type(url, title, section):
    """Type from the URL, the title and the README section only.

    Anything that cannot be supported from those is 'other'.
    """
    host = urlparse(url).netloc.lower()
    path = urlparse(url).path.lower()

    yt = youtube_info(url)
    if yt:
        return yt["kind"]
    if section == "Channels and Newsletters":
        return "channel"
    if host == "github.com":
        return "repository"
    if host in ("arxiv.org", "openreview.net", "aclanthology.org"):
        return "paper"
    if path.endswith(".pdf") and "paper" in path:
        return "paper"
    if section == "Books":
        return "book"
    if host in ("www.oreilly.com",) and path.startswith("/library/view/"):
        return "book"
    if host == "www.manning.com" and path.startswith("/books/"):
        return "book"
    if host == "link.springer.com" and path.startswith("/book/"):
        return "book"
    if "/scaling-book/" in path:
        return "book"
    if host.startswith("docs.") or path.startswith("/docs/"):
        return "documentation"
    if host == "www.deeplearning.ai" and path.startswith("/courses/"):
        return "course"
    if host == "learn.nvidia.com" and path.startswith("/courses/"):
        return "course"
    if host == "maven.com":
        return "course"
    if host == "huggingface.co" and path.startswith("/learn/"):
        return "course"
    if host == "web.stanford.edu" and path.startswith("/class/"):
        return "course"
    if re.fullmatch(r"cs\d+[a-z]?\.(stanford\.edu|seas\.harvard\.edu)", host):
        return "course"
    return "other"


def icon_for(url, entry_type):
    """The README icon an entry must carry."""
    if entry_type in ("video", "playlist") or "youtube.com" in urlparse(url).netloc:
        return "youtube"
    return {"channel": "newsletter", "other": "article"}.get(entry_type, entry_type)


def parse_readme(text):
    lines = text.splitlines()
    try:
        start = lines.index(START_HEADING)
        end = lines.index(END_HEADING)
    except ValueError as exc:
        sys.exit(f"error: heading not found in README.md ({exc})")

    block = lines[start:end]
    first_h3 = next(i for i, l in enumerate(block) if l.startswith("### "))
    intro = " ".join(l for l in block[1:first_h3]
                     if l and not l.startswith(("<", "[", "**", "- ")))

    sections, entries, raw_lines = [], [], []
    section = subsection = None
    for line in block[first_h3:]:
        if line.startswith("### "):
            section = {"name": line[4:].strip(), "slug": slugify(line[4:]), "subsections": []}
            sections.append(section)
            subsection = None
            continue
        if line.startswith("#### "):
            subsection = {"name": line[5:].strip(), "slug": slugify(line[5:])}
            section["subsections"].append(subsection)
            continue
        if not line.startswith("- "):
            if line.strip():
                sys.exit(f"error: unexpected line in reading list: {line!r}")
            continue

        raw_lines.append(line)
        m = ENTRY_RE.match(line)
        if not m:
            sys.exit(f"error: entry does not match '- <img ...> **[Title](url)**: note': {line!r}")
        title, url, rest = m.group("title"), m.group("url"), m.group("rest")

        also = []
        body = rest
        if ALSO_SPLIT in rest:
            body, also_raw = rest.split(ALSO_SPLIT, 1)
            also = [
                {"label": a.group("label"), "url": a.group("url"), "paid": bool(a.group("paid"))}
                for a in ALSO_ITEM_RE.finditer(also_raw)
            ]
        yt = youtube_info(url)
        entry = {
            "id": len(entries) + 1,
            "title": title,
            "url": url,
            "author": "",
            "description": body,
            "also": also,
            "paid": "(paid)" in title,
            "section": section["slug"],
            "subsection": subsection["slug"] if subsection else None,
            "type": infer_type(url, title, section["name"]),
            "youtubeId": yt["id"] if yt and yt["kind"] == "video" else None,
            "host": urlparse(url).netloc.lower().removeprefix("www."),
        }
        entry["icon"] = icon_for(url, entry["type"])
        entries.append(entry)

        rebuilt = rebuild_line(entry, rest)
        if rebuilt != line:
            sys.exit(f"error: round trip failed\n  README: {line}\n  parsed: {rebuilt}")

    return intro, sections, entries, raw_lines


def rebuild_line(e, original_rest):
    """Rebuild the markdown line from parsed fields (used as a lossless check)."""
    rest = e["description"]
    if e["also"]:
        also_raw = original_rest.split(ALSO_SPLIT, 1)[1]
        items = [f"[{a['label']}]({a['url']})" + (" (paid)" if a["paid"] else "") for a in e["also"]]
        # The joining text between Also links must be exactly ', ' and a final '.'.
        if ", ".join(items) + "." != also_raw:
            return f"(also links not fully parsed: {also_raw})"
        rest += ALSO_SPLIT + also_raw
    img = f'<img src="assets/reading-list/icons/{e["icon"]}.svg" alt="{ICON_ALT[e["icon"]]}" height="20">'
    return f"- {img} **[{e['title']}]({e['url']})**: {rest}"


def validate(entries, raw_lines):
    problems = []
    if len(entries) != len(raw_lines):
        problems.append(f"parsed {len(entries)} entries but found {len(raw_lines)} '- ' lines")
    urls = [e["url"] for e in entries] + [a["url"] for e in entries for a in e["also"]]
    for u in urls:
        q = parse_qs(urlparse(u).query)
        if "t" in q or "start" in q or "#t=" in u:
            problems.append(f"timestamp in URL: {u}")
    for e in entries:
        if not e["description"]:
            problems.append(f"empty note: {e['title']}")
        if not (ROOT / "assets/reading-list/icons" / f"{e['icon']}.svg").exists():
            problems.append(f"missing icon file for {e['title']}: {e['icon']}.svg")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", nargs="?", choices=["build", "check"], default="build",
                    help="build (default) writes docs/data.json and docs/data.js; check only verifies")
    args = ap.parse_args()

    intro, sections, entries, raw_lines = parse_readme(README.read_text(encoding="utf-8"))
    problems = validate(entries, raw_lines)
    if problems:
        sys.exit("error:\n  " + "\n  ".join(problems))

    for s in sections:
        s["count"] = sum(1 for e in entries if e["section"] == s["slug"])
        for sub in s["subsections"]:
            sub["count"] = sum(1 for e in entries if e["section"] == s["slug"] and e["subsection"] == sub["slug"])

    data = {
        "source": "README.md, section 'Reading list'",
        "intro": intro,
        "types": TYPE_LABELS,
        "sections": sections,
        "entries": entries,
    }

    counts = {t: sum(1 for e in entries if e["type"] == t) for t in TYPE_LABELS}
    print(f"entries: {len(entries)}")
    print(f"sections: {len(sections)}, subsections: {sum(len(s['subsections']) for s in sections)}")
    print(f"paid: {sum(e['paid'] for e in entries)}, also links: {sum(len(e['also']) for e in entries)}")
    print("types: " + ", ".join(f"{k} {v}" for k, v in counts.items()))

    if args.mode == "check":
        print("check only, nothing written")
        return

    DOCS.mkdir(exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, indent=1)
    (DOCS / "data.json").write_text(payload + "\n", encoding="utf-8")
    (DOCS / "data.js").write_text(
        "// Generated by scripts/build-reading-list-site.py from README.md. Do not edit.\n"
        "window.READING_LIST = " + payload + ";\n",
        encoding="utf-8",
    )
    print("wrote docs/data.json and docs/data.js")


if __name__ == "__main__":
    main()
