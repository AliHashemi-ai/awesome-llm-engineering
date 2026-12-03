# Reading list explorer

A static, interactive view of the [Reading list](../README.md#reading-list): search, topic and type filters, free or paid, and links you can share.

- `index.html`, `styles.css`, `app.js`: the page (plain HTML, CSS and JavaScript, no framework, no build step to view it)
- `data.json`, `data.js`: the list itself, **generated** from `README.md`. Do not edit them by hand.

## Rebuild after editing the README

```sh
python3 scripts/build-reading-list-site.py          # writes docs/data.json and docs/data.js
python3 scripts/build-reading-list-site.py check    # verify only
```

The script rebuilds every entry back into a markdown line and stops with an error if anything differs from the README, so the page cannot drift from the list.

## Preview locally

Open `docs/index.html` in a browser, or run `python3 -m http.server 8000` inside `docs/` and visit <http://localhost:8000/>.

Links such as `#topic=agents&type=video` or `#inference-and-serving` open a filtered view directly.
