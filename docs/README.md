# Reading list explorer

A static, interactive view of the [Reading list](../README.md#reading-list) with search, topic and type filters, paid-label filters, and links you can share.

- `index.html`, `styles.css`, `app.js`: the page (plain HTML, CSS and JavaScript, no framework, no build step to view it)
- `data.json`, `data.js`: the list itself, **generated** from `README.md`. Do not edit them by hand.

## Rebuild after editing the README

```sh
python3 scripts/build-reading-list-site.py          # writes docs/data.json and docs/data.js
python3 scripts/build-reading-list-site.py check    # verify only
```

The script reads one table per subsection with the columns Source (logo), Resource, Type and Note. It recomputes each row's source logo, Type word and position (free before paid, then courses and playlists, videos, papers, blogs and guides, docs, repos, books) and rebuilds every row to confirm the exact title, URL, note and Also links.

The price control follows the literal `(paid)` labels in the README. Unmarked entries have no such label. Availability and pricing are set by each source.

## Preview locally

Open `docs/index.html` in a browser, or run `python3 -m http.server 8000` inside `docs/` and visit <http://localhost:8000/>.

Links such as `#topic=agents&type=video` or `#inference-and-serving` open a filtered view directly.

## Knowledge graph

`graph.html` shows the reading list as an interactive graph: topics, subsections, every resource, and the methods, tools and labs that link resources across topics. Every link carries a reason. It uses the vendored d3 v7.9.0 in `vendor/` (ISC license in `vendor/d3-LICENSE.txt`), so it works offline and from `file://`.

- `graph-data.js`: the graph, **generated** from `data.json` by `scripts/build-knowledge-graph.py` (also run by `build-reading-list-site.py`).
- `graph.json`: the same graph in [Graphify](https://github.com/Graphify-Labs/graphify) format, with Leiden communities. Query it with `graphify explain "vLLM" --graph docs/graph.json`.
- `../assets/reading-list/knowledge-graph.png`: the README preview, rendered from `graph.html?preview=1` with `python3 scripts/build-knowledge-graph.py --preview` (needs Chrome or Chromium).

Graphify is optional for rebuilding. Install it in a virtual environment and point the script at it, for example `GRAPHIFY_PYTHON=.venv/bin/python python3 scripts/build-knowledge-graph.py`. Without it, the graph still rebuilds and keeps the communities from the last Graphify run.
