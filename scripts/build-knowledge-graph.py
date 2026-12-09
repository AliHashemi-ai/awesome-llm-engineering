#!/usr/bin/env python3
"""Build the reading list knowledge graph (docs/graph.html data) from docs/data.json.

Nodes: the topics and subsections of the Reading list, every resource (with its
exact URL), and shared concepts (methods, tools) and organizations that link
resources across topics. Every edge carries a reason that quotes the matched text.

Graphify (https://github.com/Graphify-Labs/graphify, PyPI package `graphifyy`)
computes the communities (Leiden when graspologic is installed, otherwise its
seeded Louvain; the page and data say which one ran) and the most connected
nodes. docs/graph.json is written in Graphify's graph.json schema, so Graphify's
query, explain and path commands can read it. Graphify is optional: without it
the graph still rebuilds and keeps the communities from the last Graphify run.

Writes:
    docs/graph-data.js                       data for docs/graph.html (file:// and GitHub Pages)
    docs/graph.json                          the same graph in Graphify's schema
    docs/graph-preview.json                  which graph data the preview image was rendered from
    README.md (topic map block only)         the Mermaid topic map between the topic-map markers
    assets/reading-list/knowledge-graph.png  README preview (preview mode only)

Usage (from the repository root, Python 3.9+, standard library only):

    python3 scripts/build-knowledge-graph.py            # rebuild graph data
    python3 scripts/build-knowledge-graph.py preview    # rebuild and render the README preview image
    python3 scripts/build-knowledge-graph.py check      # verify every generated file matches docs/data.json

build-reading-list-site.py runs the preview mode, so one command refreshes everything. Rendering
needs Chrome or Chromium (CHROME_PATH to point at it); set SKIP_GRAPH_PREVIEW=1 to skip the image.
To use Graphify from a separate environment, set GRAPHIFY_PYTHON to its interpreter.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = DOCS / "data.json"
OUT_JS = DOCS / "graph-data.js"
OUT_GRAPHIFY = DOCS / "graph.json"
PREVIEW = ROOT / "assets" / "reading-list" / "knowledge-graph.png"
PREVIEW_STAMP = DOCS / "graph-preview.json"  # sha256 of the graph-data.js the preview was rendered from

# Shared concepts. Each: (id, label, kind, explorer search term, regex). A resource links to a
# concept when its title, note or Also link labels match the regex (case-insensitive unless the pattern
# says otherwise, e.g. (?-i:ZeRO)). Concepts also link to topics and subsections whose names match.
CONCEPTS = [
    # Methods
    ("pretraining", "Pretraining", "method", "pretrain", r"\bpre-?train"),
    ("scaling-laws", "Scaling laws", "method", "scaling", r"scaling[- ]laws?|compute-optimal|chinchilla|scaling experiments"),
    ("data-curation", "Data curation", "method", "curat", r"\bcurat|\bde-?duplicat|data mix|pretraining data|fineweb"),
    ("synthetic-data", "Synthetic data", "method", "synthetic", r"synthetic"),
    ("tokenization", "Tokenization", "method", "tokeniz", r"tokeni[sz]"),
    ("attention", "Attention", "method", "attention", r"attention"),
    ("parallelism", "Parallelism and sharding", "method", "parallel", r"parallelism|\bfsdp\b|(?-i:\bZeRO\b)|data, tensor|tensor parallel|pipeline parallel|pipeline-parallel|sharding"),
    ("moe", "Mixture of Experts", "method", "moe", r"mixture of experts|\bmoe\b|expert[- ]parallel|balancing experts"),
    ("fine-tuning", "Fine-tuning and SFT", "method", "fine-tun", r"fine-?tun|\bsft\b"),
    ("lora", "LoRA", "method", "lora", r"\blora\b|qlora"),
    ("rlhf", "RLHF and preferences", "method", "rlhf", r"\brlhf\b|human feedback|human preferences|preference data|preference learning"),
    ("dpo", "DPO", "method", "dpo", r"\bdpo\b|direct preference"),
    ("grpo", "GRPO", "method", "grpo", r"\bgrpo\b|group relative policy"),
    ("ppo", "PPO", "method", "ppo", r"\bppo\b"),
    ("rl", "Reinforcement learning", "method", "reinforcement", r"reinforcement learning|\brl\b|\brlvr\b|reward"),
    ("reasoning", "Reasoning and test-time compute", "method", "reasoning", r"reasoning|test-time|inference-time|decoding-time"),
    ("distillation", "Distillation", "method", "distill", r"distill"),
    ("quantization", "Quantization", "method", "quantiz", r"quantiz|\bptq\b|\bqat\b|nvfp4|mxfp|\bfp8\b|\bfp4\b|4-bit|low[- ]precision|low-bit|float8"),
    ("pruning", "Pruning and compression", "method", "prun", r"prun|compress"),
    ("kv-cache", "KV cache and batching", "method", "kv cache", r"kv[- ]cache|pagedattention|continuous batching|batching"),
    ("speculative", "Speculative decoding", "method", "speculative", r"speculative"),
    ("serving", "Inference serving", "method", "serving", r"\bserving|\bserve\b|inference engine|disaggregated|prefill"),
    ("gpus", "GPUs and kernels", "method", "gpu", r"\bgpus?\b|kernel|accelerator|roofline|blackwell|mi300x|nvl72|hardware"),
    ("evaluation", "Evaluation and benchmarks", "method", "eval", r"\bevals?\b|evaluat|benchmark|leaderboard"),
    ("llm-judge", "LLM-as-a-judge", "method", "judge", r"judge"),
    ("agents", "Agents", "method", "agent", r"\bagents?\b|\bagentic\b"),
    ("tool-use", "Tool use and MCP", "method", "tool", r"tool[- ]?(use|using|calling)|function calling|\bmcp\b|model context protocol"),
    ("rag", "RAG", "method", "rag", r"\brag\b|retrieval"),
    ("harness", "Agent harnesses", "method", "harness", r"agent harness|harness engineering|harness²|evolve the harness|coding-agent harness"),
    ("small-models", "Small models", "method", "small", r"small language model|\bslms?\b|small models|tiny llms|small llms|smol"),
    ("multimodal", "Multimodal and vision", "method", "vision", r"multimodal|multi-modal|vision|image|\bvlms?\b|flow matching|video generation"),
    # Tools
    ("vllm", "vLLM", "tool", "vllm", r"\bvllm\b"),
    ("trl", "TRL", "tool", "trl", r"\btrl\b"),
    ("deepspeed", "DeepSpeed", "tool", "deepspeed", r"deepspeed"),
    ("megatron", "Megatron", "tool", "megatron", r"megatron"),
    ("nemo", "NeMo", "tool", "nemo", r"\bnemo\b"),
    ("pytorch", "PyTorch", "tool", "pytorch", r"pytorch|torch\.profiler"),
    ("tensorrt", "TensorRT-LLM", "tool", "tensorrt", r"tensorrt"),
    ("sglang", "SGLang", "tool", "sglang", r"sglang"),
    ("dynamo", "Dynamo", "tool", "dynamo", r"\bdynamo\b"),
    ("terminal-bench", "Terminal-Bench and Harbor", "tool", "terminal-bench", r"terminal-bench|\bharbor\b"),
    ("dspy", "DSPy", "tool", "dspy", r"\bdspy\b"),
    ("flux", "FLUX", "tool", "flux", r"\bflux\b"),
]

# Organizations and labs: matched on the URL host (or a GitHub org) or a name in the title or note.
ORGS = [
    ("nvidia", "NVIDIA", "nvidia", lambda h, p: h.endswith("nvidia.com") or (h == "github.com" and p.lower().startswith(("/nvidia/", "/nvidia-nemo/"))), r"\bnvidia\b"),
    ("hugging-face", "Hugging Face", "hugging", lambda h, p: h in ("huggingface.co", "hf.co"), r"hugging face"),
    ("stanford", "Stanford", "stanford", lambda h, p: h == "stanford.edu" or h.endswith(".stanford.edu"), r"\bstanford\b"),
    ("anthropic", "Anthropic", "anthropic", lambda h, p: h == "anthropic.com", r"\banthropic\b"),
    ("deeplearning-ai", "DeepLearning.AI", "deeplearning", lambda h, p: h == "deeplearning.ai", r"deeplearning\.ai"),
    ("google-deepmind", "Google DeepMind", "deepmind", lambda h, p: h == "storage.googleapis.com" and "deepmind" in p, r"deepmind"),
    ("mit", "MIT", "mit", lambda h, p: h.endswith("mit.edu"), r"\bmit\b"),
    ("thinking-machines", "Thinking Machines", "thinkingmachines", lambda h, p: h == "thinkingmachines.ai", r"thinking machines"),
    ("aleph-alpha", "Aleph Alpha", "aleph", lambda h, p: h == "aleph-alpha.com", r"aleph alpha"),
    ("sakana", "Sakana AI", "sakana", lambda h, p: h in ("sakana.ai", "pub.sakana.ai"), r"\bsakana\b"),
    ("bfl", "Black Forest Labs", "bfl", lambda h, p: h == "bfl.ai", r"black forest labs"),
    ("poolside", "Poolside", "poolside", lambda h, p: h == "poolside.ai", r"\bpoolside\b"),
    ("pytorch-org", "PyTorch Foundation", "pytorch.org", lambda h, p: h in ("pytorch.org", "docs.pytorch.org"), r"pytorch foundation"),
    ("reflection", "Reflection AI", "reflection", lambda h, p: h == "reflection.ai" or (h == "github.com" and p.lower().startswith("/reflection-oss/"))
     or (h == "huggingface.co" and p.lower().startswith("/collections/reflection/")), r"reflection ai|reflection['’]s"),
]

GITHUB_REPO = "https://github.com/AliHashemi-ai/awesome-llm-engineering"
JS_HEADER = "// Generated by scripts/build-knowledge-graph.py from docs/data.json. Do not edit.\n"


def explorer(**params):
    return "index.html#" + urllib.parse.urlencode(params)


def first_match(fields, rx):
    """(where, matched text) for the first field whose text matches rx, else None."""
    for where, text in fields:
        text = text or ""
        m = re.search(rx, text, re.I)
        if m:
            # Quote the whole word, not the stem the pattern matched ("curat" -> "curation").
            a, z = m.start(), m.end()
            while a > 0 and (text[a - 1].isalnum() or text[a - 1] == "_"):
                a -= 1
            while z < len(text) and (text[z].isalnum() or text[z] == "_"):
                z += 1
            return where, text[a:z]
    return None


def reason(where, word):
    return f'{where} mentions "{word}"'


def build(data):
    sections = data["sections"]
    topic_of = {s["slug"]: s for s in sections}
    nodes, edges = [], []

    def node(**kw):
        nodes.append(kw)

    def edge(s, t, kind, why):
        edges.append({"source": s, "target": t, "kind": kind, "reason": why})

    for i, s in enumerate(sections):
        node(id=f"topic:{s['slug']}", label=s["name"], kind="topic", topic=s["slug"], order=i,
             url=explorer(topic=s["slug"]), note=f"{s['count']} resources in this topic.")
        for sub in s["subsections"]:
            node(id=f"sub:{s['slug']}/{sub['slug']}", label=sub["name"], kind="subsection", topic=s["slug"],
                 url=explorer(topic=s["slug"], sub=sub["slug"]), note=f"{sub['count']} resources. Part of {s['name']}.")
            edge(f"topic:{s['slug']}", f"sub:{s['slug']}/{sub['slug']}", "contains", f"{sub['name']} is a subsection of {s['name']}")

    for e in data["entries"]:
        rid = f"res:{e['id']}"
        node(id=rid, label=e["title"], kind="resource", topic=e["section"], url=e["url"], type=e.get("label", ""),
             note=e["description"], paid=e["paid"], source=e.get("source"), sub=e.get("subsection"))
        if e.get("subsection"):
            sub = next(x for x in topic_of[e["section"]]["subsections"] if x["slug"] == e["subsection"])
            edge(f"sub:{e['section']}/{e['subsection']}", rid, "lists", f"Listed under {topic_of[e['section']]['name']} / {sub['name']}")
        else:
            edge(f"topic:{e['section']}", rid, "lists", f"Listed under {topic_of[e['section']]['name']}")

    def groups():
        for s in sections:
            yield f"topic:{s['slug']}", "Topic name", s["name"], s["slug"]
            for sub in s["subsections"]:
                yield f"sub:{s['slug']}/{sub['slug']}", "Subsection name", sub["name"], s["slug"]

    # Concepts: keep those that link at least two resources.
    for cid, label, kind, term, rx in CONCEPTS:
        links = []
        for e in data["entries"]:
            hit = first_match([("Title", e["title"]), ("Note", e["description"]),
                               ("An Also link", " ".join(a["label"] for a in e.get("also", [])))], rx)
            if hit:
                links.append((e, reason(*hit)))
        if len(links) < 2:
            continue
        topics = sorted({e["section"] for e, _ in links})
        node(id=f"concept:{cid}", label=label, kind=kind, topic=None, url=explorer(q=term),
             note=f"{'Tool' if kind == 'tool' else 'Method'} shared by {len(links)} resources across {len(topics)} topic{'s' if len(topics) != 1 else ''}.",
             spans=topics)
        for e, why in links:
            edge(f"concept:{cid}", f"res:{e['id']}", "mentions", why)
        for gid, where, name, _ in groups():
            hit = first_match([(where, name)], rx)
            if hit:
                edge(f"concept:{cid}", gid, "names", reason(*hit))

    # Organizations and labs: matched on the URL host, or a name in the title or note.
    for oid, label, term, host_rule, rx in ORGS:
        links = []
        for e in data["entries"]:
            parsed = urllib.parse.urlparse(e["url"])
            host = parsed.netloc.lower().removeprefix("www.")
            if host_rule(host, parsed.path):
                where = host
                if host == "github.com":
                    where += "/" + parsed.path.strip("/").split("/")[0]
                links.append((e, f"Published on {where}"))
            else:
                hit = first_match([("Title", e["title"]), ("Note", e["description"])], rx)
                if hit:
                    links.append((e, reason(*hit)))
        if len(links) < 2:
            continue
        topics = sorted({e["section"] for e, _ in links})
        node(id=f"org:{oid}", label=label, kind="org", topic=None, url=explorer(q=term),
             note=f"Organization behind or named in {len(links)} resources across {len(topics)} topic{'s' if len(topics) != 1 else ''}.",
             spans=topics)
        for e, why in links:
            edge(f"org:{oid}", f"res:{e['id']}", "by", why)
    return nodes, edges


def graphify_communities(nodes, edges):
    """Communities and hubs from Graphify, or None when Graphify cannot be imported."""
    try:
        from graphify.build import build_from_json
        from graphify.cluster import cluster
        from graphify.analyze import god_nodes
    except ImportError:
        return None
    try:
        import graspologic_native  # noqa: F401
        algorithm = "Leiden"
    except ImportError:
        try:
            from graspologic.partition import leiden  # noqa: F401
            algorithm = "Leiden"
        except ImportError:
            algorithm = "Louvain"
    extraction = {
        "nodes": [{"id": n["id"], "label": n["label"], "file_type": "document" if n["kind"] == "resource" else "concept",
                   "source_file": "README.md"} for n in nodes],
        "edges": [{"source": e["source"], "target": e["target"], "relation": e["kind"], "confidence": "EXTRACTED",
                   "source_file": "README.md", "context": e["reason"]} for e in edges],
    }
    G = build_from_json(extraction, dedup=False)
    with tempfile.TemporaryDirectory() as tmp:
        communities = cluster(G, cache_dir=tmp)
    import importlib.metadata as md
    return {"community": {nid: cid for cid, members in communities.items() for nid in members},
            "meta": {"version": md.version("graphifyy"), "algorithm": algorithm, "communities": len(communities),
                     "hubs": [h.get("id") or h.get("label") for h in god_nodes(G, top_n=12)]}}


def read_js(path):
    text = path.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


def generate(data, previous):
    """All generated content as strings: (graph-data.js, graph.json, summary)."""
    nodes, edges = build(data)
    analysis = previous.get("analysis")
    degree = {n["id"]: 0 for n in nodes}
    for e in edges:
        degree[e["source"]] += 1
        degree[e["target"]] += 1
    topic_index = {s["slug"]: i for i, s in enumerate(data["sections"])}
    old_comm = previous.get("community", {})
    for n in nodes:
        n["degree"] = degree[n["id"]]
        if analysis:
            n["community"] = analysis["community"].get(n["id"], -1)
        elif n["id"] in old_comm:
            n["community"] = old_comm[n["id"]]
        else:
            n["community"] = topic_index.get(n["topic"], -1) if n["topic"] else -1
    concepts = [n for n in nodes if n["kind"] in ("method", "tool", "org")]
    meta = {
        "generated_from": "docs/data.json",
        "repo": GITHUB_REPO,
        "topics": [{"slug": s["slug"], "name": s["name"], "count": s["count"]} for s in data["sections"]],
        "counts": {k: sum(1 for n in nodes if n["kind"] == k) for k in ("topic", "subsection", "resource", "method", "tool", "org")},
        "edges": len(edges),
        "concepts_total": len(concepts),
        "cross_topic_concepts": sum(1 for n in concepts if len(n.get("spans", [])) > 1),
        "graphify": analysis["meta"] if analysis else previous.get("meta"),
    }
    js = JS_HEADER + "window.GRAPH_DATA = " + json.dumps({"meta": meta, "nodes": nodes, "edges": edges},
                                                        ensure_ascii=False, separators=(",", ":")) + ";\n"
    gmeta = meta["graphify"] or {}
    graphify_json = {
        "directed": False, "multigraph": False,
        "graph": {"schema_version": 1, "graphify_version": gmeta.get("version"), "community_algorithm": gmeta.get("algorithm")},
        "nodes": sorted(({"id": n["id"], "label": n["label"], "community": n["community"],
                          "file_type": "document" if n["kind"] == "resource" else "concept", "kind": n["kind"],
                          "norm_label": n["label"].lower(), "source_file": "README.md", "topic": n["topic"], "url": n["url"]}
                         for n in nodes), key=lambda x: x["id"]),
        "links": sorted(({"source": e["source"], "target": e["target"], "relation": e["kind"],
                          "confidence": "INFERRED" if e["kind"] in ("mentions", "names") else "EXTRACTED",
                          "confidence_score": 0.55 if e["kind"] in ("mentions", "names") else 1.0,
                          "context": e["reason"], "source_file": "README.md"} for e in edges),
                        key=lambda x: (x["source"], x["target"], x["relation"])),
        "hyperedges": [],
    }
    gj = json.dumps(graphify_json, ensure_ascii=False, separators=(",", ":")) + "\n"
    return js, gj, meta


# README topic map: a Mermaid flowchart of the 12 topics and their strongest links through shared
# methods, tools and labs. Written between these markers in README.md; check mode verifies it.
README = ROOT / "README.md"
MAP_START = "<!-- topic-map:start (generated by scripts/build-knowledge-graph.py, do not edit) -->"
MAP_END = "<!-- topic-map:end -->"
MAP_EDGES = 16  # plus each topic's strongest link if it has none, so 15 to 25 links
# The topic colours of docs/graph.js (TOPIC_COLORS), in topic order; dark text on the two lightest.
TOPIC_COLORS = ["#d9483b", "#4f63d2", "#2f9e57", "#e8862a", "#1597a6", "#8d55c9",
                "#c39a10", "#e0608e", "#8a6239", "#2f87d8", "#7fa52c", "#c2459f"]
DARK_TEXT = {"#c39a10", "#7fa52c", "#e8862a"}


SHORT = {"Reinforcement learning": "RL"}


def short_label(label):
    """'Evaluation and benchmarks' -> 'Evaluation', 'Reasoning and test-time compute' -> 'Reasoning'."""
    label = label.split(" and ")[0].strip()
    return SHORT.get(label, label)


def topic_links(data):
    """Topic pairs weighted by the methods, tools and labs their resources share.

    A connector shared by topics A and B adds min(resources in A, resources in B), scaled by how
    distinctive it is (log of 12 / topics it spans, plus a floor), so very broad connectors such as
    "Evaluation and benchmarks" do not decide every link. Returns [(weight, a, b, [connector ids])].
    """
    import math
    nodes, edges = build(data)
    by = {n["id"]: n for n in nodes}
    per = {}
    for e in edges:
        src, dst = by[e["source"]], by[e["target"]]
        if src["kind"] in ("method", "tool", "org") and dst["kind"] == "resource":
            per.setdefault(src["id"], {}).setdefault(dst["topic"], set()).add(dst["id"])
    n_topics = len(data["sections"])
    pairs = {}
    for cid, tops in sorted(per.items()):
        if len(tops) < 2:
            continue
        idf = math.log(n_topics / len(tops)) + 0.35
        ts = sorted(tops)
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                w = min(len(tops[ts[i]]), len(tops[ts[j]])) * idf
                pairs.setdefault((ts[i], ts[j]), []).append((w, cid))
    out = []
    for (a, b), items in pairs.items():
        items.sort(key=lambda x: (-x[0], x[1]))
        out.append((round(sum(w for w, _ in items), 6), a, b, [c for _, c in items]))
    out.sort(key=lambda x: (-x[0], x[1], x[2]))
    return out, by


def topic_map(data):
    """The README topic map block (markers included) as a string."""
    links, by = topic_links(data)
    order = [s["slug"] for s in data["sections"]]
    chosen = links[:MAP_EDGES]
    for slug in order:  # every topic gets at least its strongest link
        if not any(slug in (a, b) for _, a, b, _ in chosen):
            best = next((l for l in links if slug in (l[1], l[2])), None)
            if best:
                chosen.append(best)
    chosen.sort(key=lambda x: (-x[0], x[1], x[2]))
    tid = {slug: f"T{i}" for i, slug in enumerate(order)}
    lines = [MAP_START, "", "```mermaid", "flowchart TB"]
    for i, sec in enumerate(data["sections"]):
        name = sec["name"].replace('"', "'")
        lines.append(f'  {tid[sec["slug"]]}["{name}<br/>{sec["count"]} resources"]')
    wmax = chosen[0][0]
    for w, a, b, cids in chosen:
        # Edge label: the most distinctive shared methods and tools (labs only if nothing else), at most 3 words.
        names = [short_label(by[c]["label"]) for c in cids if by[c]["kind"] != "org"] or [short_label(by[c]["label"]) for c in cids]
        label = names[0]
        if len(names) > 1 and len((label + " " + names[1]).split()) <= 3 and len(label + " · " + names[1]) <= 24:
            label += " · " + names[1]
        lines.append(f'  {tid[a]} ===|"{label}"| {tid[b]}')
    for i, sec in enumerate(data["sections"]):
        col = TOPIC_COLORS[i % len(TOPIC_COLORS)]
        text = "#1d1b16" if col in DARK_TEXT else "#ffffff"
        lines.append(f"  classDef c{i} fill:{col},stroke:{col},color:{text},font-weight:600")
        lines.append(f"  class {tid[sec['slug']]} c{i}")
    for k, (w, a, b, _) in enumerate(chosen):
        width = 1.5 + 3.5 * (w / wmax)
        lines.append(f"  linkStyle {k} stroke:#8a8172,stroke-width:{width:.1f}px")
    lines += ["```", "", MAP_END]
    return "\n".join(lines)


def readme_with_map(text, block):
    a, z = text.find(MAP_START), text.find(MAP_END)
    if a < 0 or z < 0:
        raise SystemExit("error: README.md has no topic-map markers")
    return text[:a] + block + text[z + len(MAP_END):]


def sha256(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def find_chrome():
    for p in (os.environ.get("CHROME_PATH"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if p and Path(p).exists():
            return p
    return None


def render_preview():
    """Render the README image from docs/graph.html?preview=1. Returns an error message or None."""
    chrome = find_chrome()
    if not chrome:
        return "no Chrome or Chromium found (set CHROME_PATH, or SKIP_GRAPH_PREVIEW=1 to skip the image)"
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = PREVIEW.with_suffix(".tmp.png")
    if tmp_png.exists():
        tmp_png.unlink()
    with tempfile.TemporaryDirectory() as profile:
        url = (DOCS / "graph.html").as_uri() + "?preview=1"
        r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={profile}",
                            "--force-device-scale-factor=2", "--window-size=1280,640", "--virtual-time-budget=20000",
                            f"--screenshot={tmp_png}", url], capture_output=True, timeout=240)
    if not tmp_png.exists() or tmp_png.stat().st_size < 20000:
        return f"Chrome did not write a preview (exit {r.returncode})"
    tmp_png.replace(PREVIEW)
    PREVIEW_STAMP.write_text(json.dumps({"image": "assets/reading-list/knowledge-graph.png",
                                         "graph_data_sha256": sha256(OUT_JS)}, indent=1) + "\n", encoding="utf-8")
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", nargs="?", choices=["build", "preview", "check"], default="build")
    args = ap.parse_args()

    if args.mode != "check" and os.environ.get("GRAPHIFY_PYTHON") and not os.environ.get("_GRAPH_REEXEC"):
        try:
            import graphify  # noqa: F401
        except ImportError:
            env = dict(os.environ, _GRAPH_REEXEC="1")
            sys.exit(subprocess.run([os.environ["GRAPHIFY_PYTHON"], __file__] + sys.argv[1:], env=env).returncode)

    data = json.loads(DATA.read_text(encoding="utf-8"))
    previous = {}
    if OUT_JS.exists():
        old = read_js(OUT_JS)
        previous = {"community": {n["id"]: n.get("community", -1) for n in old["nodes"]}, "meta": old["meta"].get("graphify")}

    if args.mode == "check":
        js, gj, meta = generate(data, previous)
        problems = []
        if not OUT_JS.exists() or OUT_JS.read_text(encoding="utf-8") != js:
            problems.append("docs/graph-data.js")
        if not OUT_GRAPHIFY.exists() or OUT_GRAPHIFY.read_text(encoding="utf-8") != gj:
            problems.append("docs/graph.json")
        readme = README.read_text(encoding="utf-8")
        if MAP_START not in readme or readme_with_map(readme, topic_map(data)) != readme:
            problems.append("README.md topic map")
        stamp = json.loads(PREVIEW_STAMP.read_text(encoding="utf-8")) if PREVIEW_STAMP.exists() else {}
        if not PREVIEW.exists() or not OUT_JS.exists() or stamp.get("graph_data_sha256") != sha256(OUT_JS):
            problems.append("assets/reading-list/knowledge-graph.png (rendered from an older graph)")
        if problems:
            sys.exit("error: out of date: " + ", ".join(problems) + "; run python3 scripts/build-reading-list-site.py")
        print(f"graph check: {len(read_js(OUT_JS)['nodes'])} nodes, {meta['edges']} edges, graph-data.js, graph.json, preview and README topic map in sync")
        return

    nodes, edges = build(data)
    analysis = graphify_communities(nodes, edges)
    if analysis:
        previous["analysis"] = analysis
    js, gj, meta = generate(data, previous)
    OUT_JS.write_text(js, encoding="utf-8")
    OUT_GRAPHIFY.write_text(gj, encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    if MAP_START in readme:
        new = readme_with_map(readme, topic_map(data))
        if new != readme:
            README.write_text(new, encoding="utf-8")
            print("README.md: topic map updated")
    c = meta["counts"]
    print(f"graph: {sum(c.values())} nodes ({c['topic']} topics, {c['subsection']} subsections, {c['resource']} resources, "
          f"{c['method']} methods, {c['tool']} tools, {c['org']} organizations), {meta['edges']} edges, "
          f"{meta['cross_topic_concepts']} of {meta['concepts_total']} concepts span several topics")
    g = meta["graphify"] or {}
    print("graphify:", f"{g.get('version')}, {g.get('communities')} communities ({g.get('algorithm')})" if analysis
          else f"not available, kept the communities from the last Graphify run ({g.get('version')}, {g.get('algorithm')})")
    if args.mode == "preview":
        if os.environ.get("SKIP_GRAPH_PREVIEW") == "1":
            print("preview: skipped (SKIP_GRAPH_PREVIEW=1)")
            return
        err = render_preview()
        if err:
            sys.exit(f"error: preview failed: {err}")
        print(f"preview: wrote {PREVIEW.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
