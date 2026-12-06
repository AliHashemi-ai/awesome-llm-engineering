#!/usr/bin/env python3
"""Build the reading list knowledge graph (docs/graph.html data) from docs/data.json.

Nodes: the topics and subsections of the Reading list, every resource (with its
exact URL), and shared concepts (methods, tools) and organizations that link
resources across topics. Every edge carries a reason.

Graphify (https://github.com/Graphify-Labs/graphify, PyPI package `graphifyy`)
is used for Leiden community detection, the most connected nodes and the
standard graphify-format docs/graph.json, which `graphify query/explain/path
--graph docs/graph.json` can read. Graphify is optional: without it the page
still builds and communities fall back to the topics.

Writes:
    docs/graph-data.js   data for docs/graph.html (works from file:// and GitHub Pages)
    docs/graph.json      graphify graph.json (only when graphify is available)

Usage (from the repository root, Python 3.9+, standard library only):

    python3 scripts/build-knowledge-graph.py            # rebuild graph data
    python3 scripts/build-knowledge-graph.py --preview  # also render the README preview image
    python3 scripts/build-knowledge-graph.py check      # verify graph data matches docs/data.json

To use graphify from a separate environment, point GRAPHIFY_PYTHON at its interpreter, e.g.
    GRAPHIFY_PYTHON=/path/to/venv/bin/python python3 scripts/build-knowledge-graph.py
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

# Shared concepts. Each: (id, label, kind, explorer search term, regex). A resource links to a
# concept when its title, note or Also link labels match the regex (case-insensitive).
CONCEPTS = [
    # Methods
    ("pretraining", "Pretraining", "method", "pretrain", r"\bpre-?train"),
    ("scaling-laws", "Scaling laws", "method", "scaling", r"scaling[- ]laws?|compute-optimal|chinchilla|scaling experiments"),
    ("data-curation", "Data curation", "method", "curat", r"curat|de-?duplicat|data mix|pretraining data|fineweb"),
    ("synthetic-data", "Synthetic data", "method", "synthetic", r"synthetic"),
    ("tokenization", "Tokenization", "method", "tokeniz", r"tokeni[sz]"),
    ("attention", "Attention", "method", "attention", r"attention"),
    ("parallelism", "Parallelism and sharding", "method", "parallel", r"parallelism|\bfsdp\b|\bzero\b|data, tensor|tensor parallel|pipeline parallel|pipeline-parallel|sharding"),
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
    ("serving", "Inference serving", "method", "serving", r"serving|\bserve\b|inference engine|disaggregated|prefill"),
    ("gpus", "GPUs and kernels", "method", "gpu", r"\bgpus?\b|kernel|accelerator|roofline|blackwell|mi300x|nvl72|hardware"),
    ("evaluation", "Evaluation and benchmarks", "method", "eval", r"\bevals?\b|evaluat|benchmark|leaderboard"),
    ("llm-judge", "LLM-as-a-judge", "method", "judge", r"judge"),
    ("agents", "Agents", "method", "agent", r"\bagents?\b|\bagentic\b"),
    ("tool-use", "Tool use and MCP", "method", "tool", r"tool[- ]?(use|using|calling)|function calling|\bmcp\b|model context protocol"),
    ("rag", "RAG", "method", "rag", r"\brag\b|retrieval"),
    ("harness", "Agent harnesses", "method", "harness", r"harness"),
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
]

GITHUB_REPO = "https://github.com/AliHashemi-ai/awesome-llm-engineering"


def explorer(**params):
    return "index.html#" + urllib.parse.urlencode(params)


def text_fields(e):
    also = " ".join(a["label"] for a in e.get("also", []))
    return {"title": e["title"], "note": e["description"], "Also link": also}


def match_reason(fields, rx, label):
    for where, text in fields.items():
        if text and re.search(rx, text, re.I):
            return f'{where.capitalize() if where != "Also link" else "An Also link"} mentions {label}'
    return None


def build(data):
    sections = data["sections"]
    topic_of = {s["slug"]: s for s in sections}
    nodes, edges = [], []

    def node(**kw):
        nodes.append(kw)

    def edge(s, t, kind, reason):
        edges.append({"source": s, "target": t, "kind": kind, "reason": reason})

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

    # Concepts and organizations: keep those that link at least two resources.
    for cid, label, kind, term, rx in CONCEPTS:
        links = []
        for e in data["entries"]:
            why = match_reason(text_fields(e), rx, label)
            if why:
                links.append((e, why))
        if len(links) >= 2:
            topics = sorted({e["section"] for e, _ in links})
            node(id=f"concept:{cid}", label=label, kind=kind, topic=None, url=explorer(q=term),
                 note=f"{'Tool' if kind == 'tool' else 'Method'} shared by {len(links)} resources across {len(topics)} topic{'s' if len(topics) != 1 else ''}.",
                 spans=topics)
            for e, why in links:
                edge(f"concept:{cid}", f"res:{e['id']}", "mentions", why)
    for oid, label, term, host_rule, rx in ORGS:
        links = []
        for e in data["entries"]:
            parsed = urllib.parse.urlparse(e["url"])
            host = parsed.netloc.lower().removeprefix("www.")
            if host_rule(host, parsed.path):
                links.append((e, f"Published on {host}"))
            else:
                why = match_reason({"title": e["title"], "note": e["description"]}, rx, label)
                if why:
                    links.append((e, why))
        if len(links) >= 2:
            topics = sorted({e["section"] for e, _ in links})
            node(id=f"org:{oid}", label=label, kind="org", topic=None, url=explorer(q=term),
                 note=f"Organization behind or named in {len(links)} resources across {len(topics)} topic{'s' if len(topics) != 1 else ''}.",
                 spans=topics)
            for e, why in links:
                edge(f"org:{oid}", f"res:{e['id']}", "by", why)
    return nodes, edges


def graphify_analysis(nodes, edges):
    """Leiden communities, top hubs and a graphify graph.json, if graphify can be imported."""
    try:
        from graphify.build import build_from_json
        from graphify.cluster import cluster
        from graphify.analyze import god_nodes
        from graphify.export import to_json
    except ImportError:
        return None
    file_type = {"resource": "document", "topic": "concept", "subsection": "concept", "method": "concept", "tool": "concept", "org": "concept"}
    extraction = {
        "nodes": [{"id": n["id"], "label": n["label"], "file_type": file_type[n["kind"]], "source_file": "README.md",
                   "kind": n["kind"], "url": n["url"], "topic": n["topic"]} for n in nodes],
        "edges": [{"source": e["source"], "target": e["target"], "relation": e["kind"],
                   "confidence": "EXTRACTED" if e["kind"] in ("contains", "lists", "by") else "INFERRED",
                   "source_file": "README.md", "context": e["reason"]} for e in edges],
    }
    G = build_from_json(extraction, dedup=False)
    with tempfile.TemporaryDirectory() as tmp:
        communities = cluster(G, cache_dir=tmp)
    hubs = god_nodes(G, top_n=12)
    comm_of = {nid: cid for cid, members in communities.items() for nid in members}
    to_json(G, communities, str(OUT_GRAPHIFY), force=True)
    # The graph is derived from docs/data.json, not from a commit: drop the commit stamp so rebuilds are stable.
    g = json.loads(OUT_GRAPHIFY.read_text(encoding="utf-8"))
    g.pop("built_at_commit", None)
    OUT_GRAPHIFY.write_text(json.dumps(g, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    import importlib.metadata as md
    return {"community": comm_of, "hubs": [h.get("id") or h.get("label") for h in hubs],
            "version": md.version("graphifyy"), "communities": len(communities)}


def find_chrome():
    for p in (os.environ.get("CHROME_PATH"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if p and Path(p).exists():
            return p
    return None


def render_preview():
    chrome = find_chrome()
    if not chrome:
        print("preview: no Chrome or Chromium found, skipped (set CHROME_PATH)")
        return False
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as profile:
        url = (DOCS / "graph.html").as_uri() + "?preview=1"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={profile}",
                        "--force-device-scale-factor=2", "--window-size=1200,640", "--virtual-time-budget=20000",
                        f"--screenshot={PREVIEW}", url], capture_output=True, timeout=180)
    ok = PREVIEW.exists() and PREVIEW.stat().st_mtime > time.time() - 300
    print(f"preview: {'wrote' if ok else 'FAILED to write'} {PREVIEW.relative_to(ROOT)}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", nargs="?", choices=["build", "check"], default="build")
    ap.add_argument("--preview", action="store_true", help="also render assets/reading-list/knowledge-graph.png")
    args = ap.parse_args()

    if args.mode == "build" and os.environ.get("GRAPHIFY_PYTHON") and not os.environ.get("_GRAPH_REEXEC"):
        try:
            import graphify  # noqa: F401
        except ImportError:
            env = dict(os.environ, _GRAPH_REEXEC="1")
            sys.exit(subprocess.run([os.environ["GRAPHIFY_PYTHON"], __file__] + sys.argv[1:], env=env).returncode)

    data = json.loads(DATA.read_text(encoding="utf-8"))
    nodes, edges = build(data)

    if args.mode == "check":
        if not OUT_JS.exists():
            sys.exit("error: docs/graph-data.js missing; run python3 scripts/build-knowledge-graph.py")
        payload = OUT_JS.read_text(encoding="utf-8")
        current = json.loads(payload[payload.index("{"):payload.rindex("}") + 1])
        want = {(n["id"], n["url"]) for n in nodes}
        have = {(n["id"], n["url"]) for n in current["nodes"]}
        want_e = {(e["source"], e["target"], e["kind"]) for e in edges}
        have_e = {(e["source"], e["target"], e["kind"]) for e in current["edges"]}
        if want != have or want_e != have_e:
            sys.exit("error: docs/graph-data.js is out of date; run python3 scripts/build-knowledge-graph.py")
        print(f"graph check: {len(current['nodes'])} nodes, {len(current['edges'])} edges, in sync with docs/data.json")
        return

    analysis = graphify_analysis(nodes, edges)
    previous = {}
    if not analysis and OUT_JS.exists():
        # Without graphify, keep the communities and graphify metadata from the last graphify build.
        old = OUT_JS.read_text(encoding="utf-8")
        old = json.loads(old[old.index("{"):old.rindex("}") + 1])
        previous = {"community": {n["id"]: n.get("community", -1) for n in old["nodes"]}, "meta": old["meta"].get("graphify")}
    degree = {n["id"]: 0 for n in nodes}
    for e in edges:
        degree[e["source"]] += 1
        degree[e["target"]] += 1
    topic_index = {s["slug"]: i for i, s in enumerate(data["sections"])}
    for n in nodes:
        n["degree"] = degree[n["id"]]
        if analysis:
            n["community"] = analysis["community"].get(n["id"], -1)
        elif n["id"] in previous.get("community", {}):
            n["community"] = previous["community"][n["id"]]
        else:
            n["community"] = topic_index.get(n["topic"], -1) if n["topic"] else -1
    cross = sum(1 for n in nodes if n["kind"] in ("method", "tool", "org") and len(n.get("spans", [])) > 1)
    meta = {
        "generated_from": "docs/data.json",
        "repo": GITHUB_REPO,
        "topics": [{"slug": s["slug"], "name": s["name"], "count": s["count"]} for s in data["sections"]],
        "counts": {k: sum(1 for n in nodes if n["kind"] == k) for k in ("topic", "subsection", "resource", "method", "tool", "org")},
        "edges": len(edges),
        "cross_topic_concepts": cross,
        "graphify": ({"version": analysis["version"], "communities": analysis["communities"], "hubs": analysis["hubs"]}
                     if analysis else previous.get("meta")),
    }
    payload = json.dumps({"meta": meta, "nodes": nodes, "edges": edges}, ensure_ascii=False, separators=(",", ":"))
    OUT_JS.write_text("// Generated by scripts/build-knowledge-graph.py from docs/data.json. Do not edit.\n"
                      f"window.GRAPH_DATA = {payload};\n", encoding="utf-8")
    c = meta["counts"]
    print(f"graph: {len(nodes)} nodes ({c['topic']} topics, {c['subsection']} subsections, {c['resource']} resources, "
          f"{c['method']} methods, {c['tool']} tools, {c['org']} organizations), {len(edges)} edges, "
          f"{cross} cross-topic concepts")
    print("graphify:", f"{analysis['version']}, {analysis['communities']} communities, wrote docs/graph.json" if analysis
          else "not available, kept the communities from the last graphify build (docs/graph.json not updated)")
    if args.preview:
        render_preview()


if __name__ == "__main__":
    main()
