#!/usr/bin/env python3
"""Build the interactive reading list explorer in docs/ from README.md.

The README is the only source of truth. This script reads the
"## Reading list" section (up to "## My notes"). Each subsection holds one
table with the columns Source (logo) | Resource | Type | Note, one row per entry:

    | <a href="URL"><img src="assets/reading-list/logos/<slug>.svg" alt="Name" title="Name" width="20" height="20"></a> | **[Title](URL)**<br>Also: [label](url), [label](url). | Type | Short note. |

The logo is the source or publisher, chosen from the URL host by
SOURCE_LOGOS. Entries with no recognisable source use a type icon from
assets/reading-list/icons/. The Type word comes from type_label(). Rows
are ordered free before paid, then by TYPE_GROUPS, keeping the original
order inside each group.

The script writes:

    docs/data.json  machine readable list (committed, served by GitHub Pages)
    docs/data.js    the same data as a script, so index.html also works
                    when opened straight from disk (file://)

Every parsed row is rebuilt from its parsed fields plus the logo, Type and
order rules, and compared with the README. If a single character differs,
the build fails, so the README cannot silently drift from the rules or lose
an entry, a URL, a note or an Also link.

Usage (from the repository root, Python 3.9+, standard library only):

    python3 scripts/build-reading-list-site.py
    python3 scripts/build-reading-list-site.py check   # verify only, write nothing
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DOCS = ROOT / "docs"

START_HEADING = "## Reading list"
END_HEADING = "## My notes"

TABLE_HEAD = "| Source | Resource | Type | Note |"
TABLE_RULE = "|:-:|:---|:---|:---|"
ROW_RE = re.compile(
    r'^\| <a href="(?P<href>[^"]+)"><img src="assets/reading-list/(?P<dir>logos|icons)/(?P<slug>[a-z]+)\.svg" '
    r'alt="(?P<alt>[^"]+)" title="(?P<alt2>[^"]+)" width="20" height="20"></a> '
    r"\| \*\*\[(?P<title>[^\]]+)\]\((?P<url>[^)\s]+)\)\*\*(?:<br>Also: (?P<also>.+?))? "
    r"\| (?P<label>[A-Za-z ]+) \| (?P<note>.+) \|$"
)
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

# Source logos (assets/reading-list/logos/<slug>.svg), matched on the URL host.
# Glyphs from Simple Icons (CC0); monograms where Simple Icons has no logo or
# its wordmark is unreadable at 20px. Brands belong to their owners.
SOURCE_LOGOS = [
    ("youtube", "YouTube", lambda h, p: h in ("youtube.com", "youtu.be")),
    ("arxiv", "arXiv", lambda h, p: h == "arxiv.org"),
    ("github", "GitHub", lambda h, p: h == "github.com"),
    ("huggingface", "Hugging Face", lambda h, p: h in ("huggingface.co", "hf.co")),
    ("nvidia", "NVIDIA", lambda h, p: h == "nvidia.com" or h.endswith(".nvidia.com")),
    ("deeplearningai", "DeepLearning.AI", lambda h, p: h == "deeplearning.ai"),
    ("stanford", "Stanford", lambda h, p: h == "stanford.edu" or h.endswith(".stanford.edu")),
    ("harvard", "Harvard", lambda h, p: h == "harvard.edu" or h.endswith(".harvard.edu")),
    ("anthropic", "Anthropic", lambda h, p: h == "anthropic.com"),
    ("pytorch", "PyTorch", lambda h, p: h == "pytorch.org" or h.endswith(".pytorch.org")),
    ("deepmind", "Google DeepMind", lambda h, p: h == "storage.googleapis.com" and p.startswith("/deepmind-media/")),
    ("vllm", "vLLM", lambda h, p: h == "vllm.ai" or h.endswith(".vllm.ai")),
    ("oreilly", "O'Reilly", lambda h, p: h == "oreilly.com"),
    ("manning", "Manning", lambda h, p: h == "manning.com"),
    ("springer", "Springer", lambda h, p: h == "link.springer.com"),
    ("packt", "Packt", lambda h, p: h == "packtpub.com"),
    ("substack", "Substack", lambda h, p: h.endswith(".substack.com")),
    ("zenodo", "Zenodo", lambda h, p: h == "zenodo.org"),
    ("meta", "Meta", lambda h, p: h in ("engineering.fb.com", "ai.meta.com")),
    ("lightning", "Lightning AI", lambda h, p: h == "lightning.ai"),
]
# Fallback type icons (assets/reading-list/icons/<slug>.svg) by explorer type.
FALLBACK_ICONS = {
    "course": ("course", "Course"), "paper": ("paper", "Paper"), "book": ("book", "Book"),
    "documentation": ("documentation", "Documentation"), "repository": ("repository", "Repository"),
    "channel": ("newsletter", "Newsletter"), "other": ("article", "Article"),
}

# Type column words and the order groups used inside each subsection.
TYPE_GROUPS = [
    ("Course", "Playlist"),
    ("Video", "Podcast", "Channel"),
    ("Paper",),
    ("Blog", "Research", "Guide", "Tutorial", "Leaderboard", "Shared task", "Project", "Newsletter"),
    ("Docs", "Dataset", "Model"),
    ("Repo",),
    ("Book",),
]
GROUP_OF = {label: i for i, group in enumerate(TYPE_GROUPS) for label in group}


def slugify(text):
    """GitHub style heading anchor, so #hash links match the README."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def host_path(url):
    p = urlparse(url)
    return p.netloc.lower().removeprefix("www."), p.path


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


LAB_SUBSECTION = "AI labs"


def infer_type(url, title, section, subsection=None):
    """Explorer type from the URL, the title and the README section only.

    Anything that cannot be supported from those is 'other'.
    """
    host = urlparse(url).netloc.lower()
    path = urlparse(url).path.lower()

    yt = youtube_info(url)
    if yt:
        return yt["kind"]
    if section == "Channels and Newsletters" and subsection != LAB_SUBSECTION:
        return "channel"
    if host == "github.com":
        return "repository"
    if host in ("arxiv.org", "openreview.net", "aclanthology.org"):
        return "paper"
    if host == "labs.scale.com" and path.startswith("/papers/"):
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
        return "documentation" if "/devlogs/" not in path else "other"
    if host == "inspect.aisi.org.uk" or (host == "www.deepspeed.ai" and path.startswith("/tutorials")):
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
    if host.endswith("eecs.berkeley.edu") or (host == "nvlabs.github.io" and path.startswith("/rl-for-real")):
        return "course"
    if host == "www.kaggle.com" and path.startswith("/competitions/") and "course" in path:
        return "course"
    if re.fullmatch(r"(cs|cme)\d+[a-z]?\.(stanford\.edu|seas\.harvard\.edu)", host):
        return "course"
    return "other"


def source_logo(url, entry_type):
    """(directory, slug, display name) of the one image shown for an entry."""
    host, path = host_path(url)
    for slug, name, match in SOURCE_LOGOS:
        if match(host, path):
            return "logos", slug, name
    slug, name = FALLBACK_ICONS[entry_type]
    return "icons", slug, name


def type_label(url, title, section, entry_type, note, subsection=None):
    """Short word for the Type column, from the URL, title, section and note."""
    host, path = host_path(url)
    if subsection == LAB_SUBSECTION:
        return "Blog" if "blog" in title.lower() else "Research"
    if entry_type == "channel":
        return "Channel" if "youtube.com" in host else "Newsletter"
    if entry_type == "paper" and section == "Books":
        return "Book"
    simple = {"video": "Video", "playlist": "Playlist", "course": "Course", "paper": "Paper",
              "book": "Book", "documentation": "Docs", "repository": "Repo"}
    if entry_type in simple:
        return simple[entry_type]
    if re.search(r"\b(Playbook|Handbook|Guidebook|Guide)\b", title):
        return "Guide"
    if "leaderboard" in note.lower() or ("leaderboard" in path.lower() and "/blog/" not in path):
        return "Leaderboard"
    if host == "zenodo.org" and "textbook" in note.lower():
        return "Book"
    if host == "www2.statmt.org":
        return "Shared task"
    if host == "huggingface.co" and path.startswith("/datasets/"):
        return "Dataset"
    if host == "huggingface.co" and (path.startswith("/collections/") or (path.count("/") == 2 and not path.startswith(
            ("/spaces/", "/blog/", "/docs/", "/learn/", "/papers/", "/datasets/")))):
        return "Model"
    if host == "reflection.ai" and "model-card" in path:
        return "Model"
    if host.endswith(".github.io"):
        return "Blog" if path.startswith("/posts/") or "/my-blog/" in path or re.match(r"/20\d\d/", path) else "Project"
    if host == "fast.ai":
        return "Tutorial"
    if host == "the-information-bottleneck.com":
        return "Podcast"
    return "Blog"


def sort_key(e):
    return (e["paid"], GROUP_OF[e["label"]], e["_pos"])


def render_row(e):
    d, slug, name = e["_logo"]
    img = (f'<a href="{e["url"]}"><img src="assets/reading-list/{d}/{slug}.svg" alt="{name}" title="{name}" '
           f'width="20" height="20"></a>')
    resource = f"**[{e['title']}]({e['url']})**"
    if e["also"]:
        items = [f"[{a['label']}]({a['url']})" + (" (paid)" if a["paid"] else "") for a in e["also"]]
        resource += "<br>Also: " + ", ".join(items) + "."
    return f"| {img} | {resource} | {e['label']} | {e['description']} |"


def parse_readme(text):
    lines = text.splitlines()
    try:
        start = lines.index(START_HEADING)
        end = lines.index(END_HEADING)
    except ValueError as exc:
        sys.exit(f"error: heading not found in README.md ({exc})")

    block = lines[start:end]
    first_h3 = next(i for i, l in enumerate(block) if l.startswith("### "))
    head, fenced = [], False
    for l in block[1:first_h3]:  # skip fenced code (the generated Mermaid topic map)
        if l.startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            head.append(l)
    intro = " ".join(l for l in head if l and not l.startswith(("<", "[", "**", "- ")))

    sections, entries, raw_rows = [], [], []
    section = subsection = None
    group = []

    def close_group():
        if group and [e["_pos"] for e in sorted(group, key=sort_key)] != [e["_pos"] for e in group]:
            where = section["name"] + (" / " + subsection["name"] if subsection else "")
            sys.exit(f"error: rows in {where} are not ordered free before paid, then by type group")
        group.clear()

    for line in block[first_h3:]:
        if line.startswith("### "):
            close_group()
            section = {"name": line[4:].strip(), "slug": slugify(line[4:]), "subsections": []}
            sections.append(section)
            subsection = None
            continue
        if line.startswith("#### "):
            close_group()
            subsection = {"name": line[5:].strip(), "slug": slugify(line[5:])}
            section["subsections"].append(subsection)
            continue
        if line in (TABLE_HEAD, TABLE_RULE):
            continue
        if not line.startswith("| "):
            if line.strip():
                sys.exit(f"error: unexpected line in reading list: {line!r}")
            continue

        raw_rows.append(line)
        m = ROW_RE.match(line)
        if not m:
            sys.exit(f"error: row does not match the logo | Resource | Type | Note format: {line!r}")
        title, url, note = m.group("title"), m.group("url"), m.group("note")
        also = [
            {"label": a.group("label"), "url": a.group("url"), "paid": bool(a.group("paid"))}
            for a in ALSO_ITEM_RE.finditer(m.group("also") or "")
        ]
        sub_name = subsection["name"] if subsection else None
        etype = infer_type(url, title, section["name"], sub_name)
        yt = youtube_info(url)
        entry = {
            "id": len(entries) + 1,
            "title": title,
            "url": url,
            "author": "",
            "description": note,
            "also": also,
            "paid": "(paid)" in title,
            "section": section["slug"],
            "subsection": subsection["slug"] if subsection else None,
            "type": etype,
            "label": type_label(url, title, section["name"], etype, note, sub_name),
            "youtubeId": yt["id"] if yt and yt["kind"] == "video" else None,
            "host": urlparse(url).netloc.lower().removeprefix("www."),
            "_pos": len(entries),
        }
        entry["_logo"] = source_logo(url, etype)
        d, slug, name = entry["_logo"]
        entry["logo"] = f"assets/reading-list/{d}/{slug}.svg"
        entry["source"] = name if d == "logos" else None
        entries.append(entry)
        group.append(entry)

        rebuilt = render_row(entry)
        if rebuilt != line:
            sys.exit(f"error: round trip failed\n  README: {line}\n  rebuilt: {rebuilt}")
    close_group()

    for e in entries:
        del e["_pos"], e["_logo"]
    return intro, sections, entries, raw_rows


def validate(entries, raw_rows):
    problems = []
    if len(entries) != len(raw_rows):
        problems.append(f"parsed {len(entries)} entries but found {len(raw_rows)} table rows")
    urls = [e["url"] for e in entries] + [a["url"] for e in entries for a in e["also"]]
    for u in urls:
        q = parse_qs(urlparse(u).query)
        if "t" in q or "start" in q or "index" in q or "#t=" in u:
            problems.append(f"timestamp or index in URL: {u}")
    for e in entries:
        if not e["description"]:
            problems.append(f"empty note: {e['title']}")
        if not (ROOT / e["logo"]).exists():
            problems.append(f"missing logo file for {e['title']}: {e['logo']}")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", nargs="?", choices=["build", "check"], default="build",
                    help="build (default) writes docs/data.json and docs/data.js; check only verifies")
    args = ap.parse_args()

    intro, sections, entries, raw_rows = parse_readme(README.read_text(encoding="utf-8"))
    problems = validate(entries, raw_rows)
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
    logos = {}
    for e in entries:
        logos[e["logo"].rsplit("/", 1)[1][:-4]] = logos.get(e["logo"].rsplit("/", 1)[1][:-4], 0) + 1
    print(f"entries: {len(entries)}")
    print(f"sections: {len(sections)}, subsections: {sum(len(s['subsections']) for s in sections)}")
    print(f"paid: {sum(e['paid'] for e in entries)}, also links: {sum(len(e['also']) for e in entries)}")
    print("types: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    print(f"source logos: {sum(1 for e in entries if e['source'])}, type icon fallbacks: {sum(1 for e in entries if not e['source'])}")

    graph_script = ROOT / "scripts" / "build-knowledge-graph.py"
    if args.mode == "check":
        print("check only, nothing written")
        if graph_script.exists():
            sys.stdout.flush()
            r = subprocess.run([sys.executable, str(graph_script), "check"])
            if r.returncode:
                sys.exit(r.returncode)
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
    # Rebuild the knowledge graph (graph-data.js, graph.json) and its README preview image from the new data.
    if graph_script.exists():
        sys.stdout.flush()
        r = subprocess.run([sys.executable, str(graph_script), "preview"])
        if r.returncode:
            sys.exit(r.returncode)


if __name__ == "__main__":
    main()
