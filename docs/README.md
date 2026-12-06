# Reading list explorer

A static, interactive view of the [Reading list](../README.md#reading-list) with search, topic and type filters, paid-label filters, and links you can share.

- `index.html`, `styles.css`, `app.js`: the page (plain HTML, CSS and JavaScript, no framework, no build step to view it)
- `data.json`, `data.js`: the list itself, **generated** from `README.md`. Do not edit them by hand.

## Rebuild after editing the README

```sh
python3 scripts/build-reading-list-site.py          # writes docs/data.json and docs/data.js
python3 scripts/build-reading-list-site.py check    # verify only
```

The script reads one table per subsection with the columns Source (logo), Resource, Type and Note. It recomputes each row's source logo, Type word and position (free before paid, then courses and playlists, videos, papers, blogs and guides, docs and datasets, repos, books) and rebuilds every row to confirm the exact title, URL, note and Also links.

The price control follows the literal `(paid)` labels in the README. Unmarked entries have no such label. Availability and pricing are set by each source.

## Preview locally

Open `docs/index.html` in a browser, or run `python3 -m http.server 8000` inside `docs/` and visit <http://localhost:8000/>.

Links such as `#topic=agents&type=video` or `#inference-and-serving` open a filtered view directly.

On GitHub Pages (serving the `/docs` folder of `main`), the explorer is at <https://alihashemi-ai.github.io/awesome-llm-engineering/> and the graph at <https://alihashemi-ai.github.io/awesome-llm-engineering/graph.html>.

## Knowledge graph

`graph.html` shows the reading list as an interactive graph: topics, subsections, every resource, and the methods, tools and labs that link resources across topics. Every link says why it exists, quoting the words that matched. It uses the vendored d3 v7.9.0 in `vendor/` (ISC license in `vendor/d3-LICENSE.txt`), so it works offline and from `file://`.

- `graph-data.js`: the graph, **generated** from `data.json` by `scripts/build-knowledge-graph.py`.
- `graph.json`: the same graph in [Graphify](https://github.com/Graphify-Labs/graphify)'s graph.json schema, so Graphify's `query`, `explain` and `path` commands can read it.
- `graph-preview.json`: which graph data the README preview image was rendered from.
- `../assets/reading-list/knowledge-graph.png`: the README preview, rendered from `graph.html?preview=1` in headless Chrome.
- The README topic map: a Mermaid flowchart of the 12 topics and their strongest links (weighted by the methods, tools and labs they share), written between the `topic-map` markers in `../README.md`.

`python3 scripts/build-reading-list-site.py` rebuilds all of these, and its `check` mode fails when any of them is out of date. To rebuild only the graph, run `python3 scripts/build-knowledge-graph.py preview`. The image needs Chrome or Chromium; set `CHROME_PATH` to point at it, or `SKIP_GRAPH_PREVIEW=1` to skip it.

Communities come from Graphify: Leiden when its `leiden` extra (graspologic) is installed, otherwise its seeded Louvain. The page and `graph.json` record which algorithm ran. Graphify is optional. To use it from a separate environment, set `GRAPHIFY_PYTHON` to that environment's Python. Without it, the graph still rebuilds and keeps the communities from the last Graphify run.
