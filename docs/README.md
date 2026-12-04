# Reading list explorer

A static, interactive view of the [Reading list](../README.md#reading-list) with search, topic and type filters, paid-label filters, and links you can share.

- `index.html`, `styles.css`, `app.js`: the page (plain HTML, CSS and JavaScript, no framework, no build step to view it)
- `data.json`, `data.js`: the list itself, **generated** from `README.md`. Do not edit them by hand.

## Rebuild after editing the README

```sh
python3 scripts/build-reading-list-site.py          # writes docs/data.json and docs/data.js
python3 scripts/build-reading-list-site.py check    # verify only
```

The script accepts the original `- [Title](url): ...` entries and the visual card form `**[Title](url)**: ...`. It ignores the surrounding presentation table and normalizes each card to the original line before checking the exact title, URL, author, description and Also links.

The price control follows the literal `(paid)` labels in the README. Unmarked entries have no such label. Availability and pricing are set by each source.

## Preview locally

Open `docs/index.html` in a browser, or run `python3 -m http.server 8000` inside `docs/` and visit <http://localhost:8000/>.

Links such as `#topic=agents&type=video` or `#inference-and-serving` open a filtered view directly.
