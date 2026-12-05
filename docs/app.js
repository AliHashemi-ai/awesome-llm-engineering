/* Reading list explorer. Vanilla JS, no dependencies.
   Data comes from data.js, generated from README.md by
   scripts/build-reading-list-site.py. */
(function () {
  "use strict";

  var DATA = window.READING_LIST;
  var main = document.getElementById("results");
  if (!DATA || !DATA.entries) {
    main.innerHTML = '<p class="empty">The reading list data did not load. The full list is in the <a href="https://github.com/AliHashemi-ai/awesome-llm-engineering#reading-list">README on GitHub</a>.</p>';
    return;
  }

  var ENTRIES = DATA.entries;
  var SECTIONS = DATA.sections;
  var TYPES = DATA.types;
  var TYPE_ORDER = Object.keys(TYPES);

  var ICONS = {
    video: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M10 9.2v5.6l4.8-2.8z" class="fill"/></svg>',
    playlist: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h11M4 11h11M4 16h6"/><path d="M15 14.5v5l4.5-2.5z" class="fill"/></svg>',
    course: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5v4.2c1.6 1.4 3.5 2.1 5.5 2.1s3.9-.7 5.5-2.1v-4.2M21.5 9.5v5"/></svg>',
    paper: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 15.5h6M9 9h2"/></svg>',
    book: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5.5c3-1 6-1 9 1 3-2 6-2 9-1V19c-3-1-6-1-9 1-3-2-6-2-9-1z"/><path d="M12 6.5V20"/></svg>',
    documentation: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5c-2 0-2.5 1-2.5 2.5v2.2c0 1.3-.8 2.3-2 2.3 1.2 0 2 1 2 2.3v2.2C6.5 18 7 19 9 19M15 5c2 0 2.5 1 2.5 2.5v2.2c0 1.3.8 2.3 2 2.3-1.2 0-2 1-2 2.3v2.2c0 1.5-.5 2.5-2.5 2.5"/></svg>',
    repository: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="7" cy="5.5" r="2"/><circle cx="7" cy="18.5" r="2"/><circle cx="17" cy="8.5" r="2"/><path d="M7 7.5v9M17 10.5c0 4-10 2-10 6"/></svg>',
    channel: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19a1 1 0 1 0 0 .01M4.5 12.5a7 7 0 0 1 7 7M4.5 5.5a14 14 0 0 1 14 14"/></svg>',
    other: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>'
  };
  var EXT = '<svg class="i ext" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 16L16 8M9 8h7v7"/></svg>';
  var PLAY = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>';

  var sectionBySlug = {};
  SECTIONS.forEach(function (s, i) {
    s.index = i + 1;
    s.subBySlug = {};
    s.subsections.forEach(function (sub) { s.subBySlug[sub.slug] = sub; });
    sectionBySlug[s.slug] = s;
  });

  /* Text helpers */

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fold(s) {
    return String(s).normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  }
  function pad(n) { return n < 10 ? "0" + n : String(n); }
  function safeUrl(u) { return /^https?:\/\//i.test(u) ? u : "#"; }

  var searchIndex = ENTRIES.map(function (e) {
    var sec = sectionBySlug[e.section];
    var sub = e.subsection ? sec.subBySlug[e.subsection] : null;
    return fold([
      e.title, e.author, e.description, e.url,
      e.also.map(function (a) { return a.label + " " + a.url; }).join(" "),
      sec.name, sub ? sub.name : "", TYPES[e.type]
    ].join(" \u0001 "));
  });

  /* State, kept in the URL hash so any view can be linked */

  var state = { q: "", topic: null, sub: null, types: [], price: "all", view: "cards" };

  function readHash() {
    var h = decodeURIComponent(location.hash.replace(/^#/, ""));
    var next = { q: "", topic: null, sub: null, types: [], price: "all", view: state.view };
    if (h && h.indexOf("=") === -1) {
      if (sectionBySlug[h]) {
        next.topic = h;
      } else {
        SECTIONS.some(function (s) {
          if (s.subBySlug[h]) { next.topic = s.slug; next.sub = h; return true; }
          return false;
        });
      }
    } else if (h) {
      var p = new URLSearchParams(h);
      next.q = p.get("q") || "";
      var t = p.get("topic");
      if (t && sectionBySlug[t]) {
        next.topic = t;
        var sb = p.get("sub");
        if (sb && sectionBySlug[t].subBySlug[sb]) next.sub = sb;
      }
      next.types = (p.get("type") || "").split(",").filter(function (x) { return TYPES[x]; });
      var pr = p.get("price");
      if (pr === "free" || pr === "paid") next.price = pr;
      var v = p.get("view");
      if (v === "list" || v === "cards") next.view = v;
    }
    state = next;
  }

  function writeHash() {
    var p = new URLSearchParams();
    if (state.topic) p.set("topic", state.topic);
    if (state.sub) p.set("sub", state.sub);
    if (state.types.length) p.set("type", state.types.join(","));
    if (state.price !== "all") p.set("price", state.price);
    if (state.view !== "cards") p.set("view", state.view);
    if (state.q) p.set("q", state.q);
    var s = p.toString();
    var url = location.pathname + location.search + (s ? "#" + s : "");
    if (url !== location.pathname + location.search + location.hash) {
      history.replaceState(null, "", url);
    }
  }

  /* Filtering */

  function terms() {
    return fold(state.q).split(/\s+/).filter(Boolean);
  }
  function test(e, i, skip, ts) {
    skip = skip || {};
    if (!skip.topic && state.topic && e.section !== state.topic) return false;
    if (!skip.topic && !skip.sub && state.sub && e.subsection !== state.sub) return false;
    if (!skip.type && state.types.length && state.types.indexOf(e.type) === -1) return false;
    if (!skip.price && state.price === "free" && e.paid) return false;
    if (!skip.price && state.price === "paid" && !e.paid) return false;
    if (!skip.q) {
      for (var k = 0; k < ts.length; k += 1) {
        if (searchIndex[i].indexOf(ts[k]) === -1) return false;
      }
    }
    return true;
  }
  function filtered(skip) {
    var ts = terms();
    return ENTRIES.filter(function (e, i) { return test(e, i, skip, ts); });
  }
  function anyFilter() {
    return !!(state.q || state.topic || state.types.length || state.price !== "all");
  }

  /* Highlighting */

  var hlRe = null;
  function buildHl() {
    var ts = state.q.trim().split(/\s+/).filter(Boolean);
    hlRe = ts.length
      ? new RegExp("(" + ts.map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|") + ")", "gi")
      : null;
  }
  function hl(text) {
    if (!hlRe) return esc(text);
    var out = "", last = 0;
    String(text).replace(hlRe, function (m, _g, idx) {
      out += esc(text.slice(last, idx)) + "<mark>" + esc(m) + "</mark>";
      last = idx + m.length;
      return m;
    });
    return out + esc(text.slice(last));
  }
  /* Descriptions may contain markdown links; render them as real links. */
  function richText(md) {
    var re = /\[([^\]]+)\]\(([^)\s]+)\)/g, out = "", last = 0, m;
    while ((m = re.exec(md))) {
      out += hl(md.slice(last, m.index));
      out += '<a href="' + esc(safeUrl(m[2])) + '" target="_blank" rel="noopener noreferrer">' + hl(m[1]) + "</a>";
      last = m.index + m[0].length;
    }
    return out + hl(md.slice(last));
  }
  function titleHtml(e) {
    var t = e.title, badge = "";
    if (e.paid && /\s\(paid\)$/.test(t)) {
      t = t.replace(/\s\(paid\)$/, "");
      badge = ' <span class="badge" title="Marked (paid) in the list">paid</span>';
    } else if (e.paid) {
      badge = ' <span class="badge">paid</span>';
    }
    return { text: hl(t), badge: badge };
  }

  /* Rendering */

  function typeTag(e) {
    return '<span class="type">' + ICONS[e.type] + esc(TYPES[e.type]) + "</span>";
  }
  function alsoHtml(e) {
    if (!e.also.length) return "";
    return '<p class="also"><span>Also</span>' + e.also.map(function (a) {
      return '<a href="' + esc(safeUrl(a.url)) + '" target="_blank" rel="noopener noreferrer">' + hl(a.label) +
        (a.paid ? ' <span class="badge">paid</span>' : "") + "</a>";
    }).join("") + "</p>";
  }
  function crumbHtml(e) {
    var sec = sectionBySlug[e.section];
    var sub = e.subsection ? sec.subBySlug[e.subsection] : null;
    return '<p class="crumb"><button type="button" data-go-topic="' + sec.slug + '">' + esc(sec.name) + "</button>" +
      (sub ? '<span aria-hidden="true">/</span><button type="button" data-go-topic="' + sec.slug + '" data-go-sub="' + sub.slug + '">' + esc(sub.name) + "</button>" : "") +
      "</p>";
  }

  function card(e) {
    var t = titleHtml(e);
    var media = "";
    if (e.youtubeId) {
      media = '<a class="thumb" href="' + esc(safeUrl(e.url)) + '" target="_blank" rel="noopener noreferrer" aria-label="Watch ' + esc(e.title) + '"><img src="https://i.ytimg.com/vi/' + encodeURIComponent(e.youtubeId) +
        '/hqdefault.jpg" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" width="480" height="360">' +
        '<span class="play">' + PLAY + "Video</span></a>";
    } else {
      media = '<div class="tile" aria-hidden="true">' + ICONS[e.type] +
        '<span class="tile-type">' + esc(TYPES[e.type]) + '</span><span class="tile-label">' + esc(e.host) + "</span></div>";
    }
    return '<article class="card' + (e.youtubeId ? " has-thumb" : "") + '" style="--c: var(--t-' + e.type + ')">' +
      media +
      '<div class="card-body">' +
      '<p class="meta">' + typeTag(e) + (e.youtubeId ? '<span class="sep" aria-hidden="true">·</span><span class="host">' + esc(e.host) + "</span>" : "") + "</p>" +
      '<h4><a href="' + esc(safeUrl(e.url)) + '" target="_blank" rel="noopener noreferrer">' + t.text + EXT + "</a>" + t.badge + "</h4>" +
      (e.author ? '<p class="author">' + hl(e.author) + "</p>" : "") +
      (e.description ? '<p class="desc">' + richText(e.description) + "</p>" : "") +
      alsoHtml(e) +
      crumbHtml(e) +
      "</div></article>";
  }

  function row(e) {
    var t = titleHtml(e);
    return '<li class="row" style="--c: var(--t-' + e.type + ')">' +
      '<p class="meta">' + typeTag(e) + "</p>" +
      '<p class="title"><a href="' + esc(safeUrl(e.url)) + '" target="_blank" rel="noopener noreferrer">' + t.text + "</a>" + t.badge + "</p>" +
      (e.author ? '<p class="author">' + hl(e.author) + "</p>" : "") +
      (e.description ? '<p class="desc">' + richText(e.description) + "</p>" : "") +
      alsoHtml(e) +
      "</li>";
  }

  function block(list) {
    if (state.view === "list") return '<ul class="list">' + list.map(row).join("") + "</ul>";
    return '<div class="grid">' + list.map(card).join("") + "</div>";
  }

  function renderResults(list) {
    if (!list.length) return renderEmpty();
    var html = "";
    SECTIONS.forEach(function (sec) {
      var inSec = list.filter(function (e) { return e.section === sec.slug; });
      if (!inSec.length) return;
      var countText = inSec.length === sec.count ? sec.count + (sec.count === 1 ? " resource" : " resources") : inSec.length + " of " + sec.count;
      html += '<section class="group" aria-labelledby="g-' + sec.slug + '">' +
        '<div class="group-head"><span class="idx">' + pad(sec.index) + "</span>" +
        '<h2 id="g-' + sec.slug + '">' + (state.topic === sec.slug ? esc(sec.name) :
          '<button type="button" data-go-topic="' + sec.slug + '" title="Show only this topic">' + esc(sec.name) + "</button>") + "</h2>" +
        '<span class="n">' + countText + "</span></div>";

      var loose = inSec.filter(function (e) { return !e.subsection; });
      if (loose.length) html += block(loose);
      sec.subsections.forEach(function (sub) {
        var inSub = inSec.filter(function (e) { return e.subsection === sub.slug; });
        if (!inSub.length) return;
        html += '<div class="sub"><div class="sub-head"><h3>' + esc(sub.name) + '</h3><span class="n">' + inSub.length + "</span></div>" +
          block(inSub) + "</div>";
      });
      html += "</section>";
    });
    main.innerHTML = html;
  }

  function renderEmpty() {
    var elsewhere = state.q ? filtered({ topic: true, type: true, price: true }).length : 0;
    var html = '<div class="empty"><h2>Nothing matches</h2>';
    if (state.q) html += "<p>No resource matches <strong>" + esc(state.q) + "</strong> with the current filters.</p>";
    else html += "<p>No resource matches this combination of filters.</p>";
    if (elsewhere) html += "<p>" + elsewhere + " " + (elsewhere === 1 ? "match" : "matches") + " if you drop the topic, type and price filters.</p>";
    html += '<div class="actions">';
    if (elsewhere) html += '<button type="button" class="btn" data-action="keep-search">Search everything</button>';
    if (state.q) html += '<button type="button" class="btn ghost" data-action="clear-search">Clear search</button>';
    html += '<button type="button" class="btn ghost" data-action="reset">Reset all filters</button></div></div>';
    main.innerHTML = html;
  }

  /* Static chrome */

  var totalUnmarked = ENTRIES.filter(function (e) { return !e.paid; }).length;
  var totalVideo = ENTRIES.filter(function (e) { return e.type === "video" || e.type === "playlist"; }).length;

  function renderStats() {
    var items = [
      { n: ENTRIES.length, label: "Resources", act: "reset" },
      { n: SECTIONS.length, label: "Topics", act: "topics" },
      { n: totalVideo, label: "Videos and playlists", act: "videos" },
      { n: totalUnmarked, label: "Entries without (paid)", act: "free" }
    ];
    document.getElementById("stats").innerHTML = items.map(function (it) {
      return "<div><dt>" + it.label + '</dt><dd><button type="button" data-stat="' + it.act + '" aria-label="' +
        it.n + " " + it.label.toLowerCase() + ', show">' + it.n + "</button></dd></div>";
    }).join("");
    if (DATA.intro) document.getElementById("lede").textContent = DATA.intro.split(". ")[0].replace(/\.$/, "") + ".";
  }

  var topicGrid = document.getElementById("topic-grid");
  function renderTopicTiles() {
    topicGrid.innerHTML = SECTIONS.map(function (s) {
      var mix = TYPE_ORDER.map(function (t) {
        var n = ENTRIES.filter(function (e) { return e.section === s.slug && e.type === t; }).length;
        return n ? '<span style="flex:' + n + ';background:var(--t-' + t + ')"></span>' : "";
      }).join("");
      return '<li><button type="button" class="topic" data-topic="' + s.slug + '" aria-pressed="false">' +
        '<span class="num">' + pad(s.index) + '</span><span class="name">' + esc(s.name) + '</span><span class="tc" data-tc></span>' +
        '<span class="mix" aria-hidden="true">' + mix + "</span></button></li>";
    }).join("");
  }

  var typeChips = document.getElementById("type-chips");
  function renderTypeChips() {
    var html = '<legend class="visually-hidden">Type</legend>';
    TYPE_ORDER.forEach(function (t) {
      if (!ENTRIES.some(function (e) { return e.type === t; })) return;
      html += '<button type="button" class="chip" data-type="' + t + '" aria-pressed="false" style="--c: var(--t-' + t + ')">' +
        '<span class="dot" aria-hidden="true"></span>' + esc(TYPES[t]) + ' <span class="n" data-n></span></button>';
    });
    typeChips.innerHTML = html;
  }

  /* Update everything that depends on state */

  var countEl = document.getElementById("count");
  var resetBtn = document.getElementById("reset");
  var qInput = document.getElementById("q");
  var subWrap = document.getElementById("subtopics");
  var subChips = document.getElementById("sub-chips");
  var subLabel = document.getElementById("subtopics-label");

  function update() {
    buildHl();
    var list = filtered();
    var filtersOn = anyFilter();

    if (qInput.value !== state.q) qInput.value = state.q;

    var forTopics = filtered({ topic: true });
    Array.prototype.forEach.call(topicGrid.querySelectorAll(".topic"), function (b) {
      var slug = b.getAttribute("data-topic");
      var sec = sectionBySlug[slug];
      var n = forTopics.filter(function (e) { return e.section === slug; }).length;
      b.setAttribute("aria-pressed", state.topic === slug ? "true" : "false");
      b.classList.toggle("is-dim", filtersOn && n === 0);
      b.querySelector("[data-tc]").innerHTML = (filtersOn && n !== sec.count) ? "<b>" + n + "</b>/" + sec.count : String(sec.count);
      b.setAttribute("aria-label", sec.name + ", " + (filtersOn ? n + " of " + sec.count : sec.count) + " resources");
    });

    var forTypes = filtered({ type: true });
    Array.prototype.forEach.call(typeChips.querySelectorAll(".chip"), function (b) {
      var t = b.getAttribute("data-type");
      var n = forTypes.filter(function (e) { return e.type === t; }).length;
      var on = state.types.indexOf(t) !== -1;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.querySelector("[data-n]").textContent = n;
      b.disabled = !on && n === 0;
    });

    Array.prototype.forEach.call(document.querySelectorAll("#price button"), function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-price") === state.price ? "true" : "false");
    });
    Array.prototype.forEach.call(document.querySelectorAll("#view button"), function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-view") === state.view ? "true" : "false");
    });

    var sec = state.topic ? sectionBySlug[state.topic] : null;
    if (sec && sec.subsections.length) {
      var forSubs = filtered({ sub: true });
      subWrap.hidden = false;
      subLabel.textContent = sec.name;
      subChips.innerHTML = '<button type="button" class="chip" data-sub="" aria-pressed="' + (!state.sub) + '">All <span class="n">' + forSubs.length + "</span></button>" +
        sec.subsections.map(function (s) {
          var n = forSubs.filter(function (e) { return e.subsection === s.slug; }).length;
          return '<button type="button" class="chip" data-sub="' + s.slug + '" aria-pressed="' + (state.sub === s.slug) + '"' +
            (n === 0 && state.sub !== s.slug ? " disabled" : "") + ">" + esc(s.name) + ' <span class="n">' + n + "</span></button>";
        }).join("");
    } else {
      subWrap.hidden = true;
      subChips.innerHTML = "";
    }

    countEl.innerHTML = filtersOn
      ? "Showing <b>" + list.length + "</b> of " + ENTRIES.length
      : "<b>" + ENTRIES.length + "</b> resources";
    resetBtn.hidden = !filtersOn;

    renderResults(list);
    writeHash();
  }

  /* Events */

  function scrollToResults() {
    var nav = document.querySelector(".topics");
    var top = nav.offsetTop + nav.offsetHeight;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (Math.abs(window.scrollY - top) > 4) window.scrollTo({ top: top, behavior: reduce ? "auto" : "smooth" });
  }

  function setTopic(topic, sub, scroll) {
    state.topic = topic || null;
    state.sub = topic && sub ? sub : null;
    update();
    if (scroll) scrollToResults();
  }

  function resetAll() {
    state = { q: "", topic: null, sub: null, types: [], price: "all", view: state.view };
    update();
  }

  topicGrid.addEventListener("click", function (ev) {
    var b = ev.target.closest(".topic");
    if (!b) return;
    var slug = b.getAttribute("data-topic");
    setTopic(state.topic === slug ? null : slug, null, true);
  });

  typeChips.addEventListener("click", function (ev) {
    var b = ev.target.closest(".chip");
    if (!b || b.disabled) return;
    var t = b.getAttribute("data-type");
    var i = state.types.indexOf(t);
    if (i === -1) state.types.push(t); else state.types.splice(i, 1);
    state.types.sort(function (a, c) { return TYPE_ORDER.indexOf(a) - TYPE_ORDER.indexOf(c); });
    update();
  });

  subChips.addEventListener("click", function (ev) {
    var b = ev.target.closest(".chip");
    if (!b || b.disabled) return;
    state.sub = b.getAttribute("data-sub") || null;
    update();
  });

  document.getElementById("price").addEventListener("click", function (ev) {
    var b = ev.target.closest("button");
    if (!b) return;
    state.price = b.getAttribute("data-price");
    update();
  });

  document.getElementById("view").addEventListener("click", function (ev) {
    var b = ev.target.closest("button");
    if (!b) return;
    state.view = b.getAttribute("data-view");
    try { localStorage.setItem("rl-view", state.view); } catch (e) {}
    update();
  });

  resetBtn.addEventListener("click", function () { resetAll(); qInput.focus(); });

  var qTimer = null;
  qInput.addEventListener("input", function () {
    clearTimeout(qTimer);
    qTimer = setTimeout(function () { state.q = qInput.value.trim() ? qInput.value : ""; update(); }, 90);
  });
  qInput.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && qInput.value) { ev.preventDefault(); qInput.value = ""; state.q = ""; update(); }
  });

  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "/" || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    var tag = (document.activeElement && document.activeElement.tagName) || "";
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag) || document.activeElement.isContentEditable) return;
    ev.preventDefault();
    qInput.focus();
    qInput.select();
  });

  main.addEventListener("click", function (ev) {
    var go = ev.target.closest("[data-go-topic]");
    if (go) {
      setTopic(go.getAttribute("data-go-topic"), go.getAttribute("data-go-sub"), true);
      return;
    }
    var act = ev.target.closest("[data-action]");
    if (!act) return;
    var a = act.getAttribute("data-action");
    if (a === "reset") resetAll();
    if (a === "clear-search") { state.q = ""; update(); }
    if (a === "keep-search") { state.topic = null; state.sub = null; state.types = []; state.price = "all"; update(); }
    qInput.focus();
  });

  /* A thumbnail that fails to load becomes a plain type tile. */
  main.addEventListener("error", function (ev) {
    var img = ev.target;
    if (!img || img.tagName !== "IMG") return;
    var thumb = img.closest(".thumb");
    var c = img.closest(".card");
    if (!thumb || !c) return;
    var tile = document.createElement("div");
    tile.className = "tile";
    tile.setAttribute("aria-hidden", "true");
    tile.innerHTML = ICONS.video + '<span class="tile-type">Video</span><span class="tile-label">youtube.com</span>';
    thumb.replaceWith(tile);
    c.classList.remove("has-thumb");
  }, true);

  document.getElementById("stats").addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-stat]");
    if (!b) return;
    var a = b.getAttribute("data-stat");
    if (a === "reset") resetAll();
    if (a === "topics") { document.getElementById("topic-grid").querySelector(".topic").focus(); return; }
    if (a === "videos") { resetAll(); state.types = ["video", "playlist"]; update(); }
    if (a === "free") { resetAll(); state.price = "free"; update(); }
    scrollToResults();
  });

  window.addEventListener("hashchange", function () { readHash(); update(); });

  /* Theme: auto, light, dark */

  var themeBtn = document.getElementById("theme-toggle");
  var themeLabel = document.getElementById("theme-label");
  var THEME_NAMES = { auto: "Auto", light: "Light", dark: "Dark" };
  function applyTheme(mode) {
    if (mode === "light" || mode === "dark") document.documentElement.setAttribute("data-theme", mode);
    else document.documentElement.removeAttribute("data-theme");
    themeBtn.setAttribute("data-mode", mode);
    themeLabel.textContent = THEME_NAMES[mode];
    themeBtn.setAttribute("aria-label", "Colour theme: " + (mode === "auto" ? "match system" : mode) + ". Click to change.");
  }
  var savedTheme = "auto";
  try { savedTheme = localStorage.getItem("rl-theme") || "auto"; } catch (e) {}
  applyTheme(savedTheme);
  themeBtn.addEventListener("click", function () {
    var order = ["auto", "light", "dark"];
    var next = order[(order.indexOf(themeBtn.getAttribute("data-mode")) + 1) % order.length];
    try { if (next === "auto") localStorage.removeItem("rl-theme"); else localStorage.setItem("rl-theme", next); } catch (e) {}
    applyTheme(next);
  });

  /* Start */

  try { var v = localStorage.getItem("rl-view"); if (v === "list" || v === "cards") state.view = v; } catch (e) {}
  renderStats();
  renderTopicTiles();
  renderTypeChips();
  readHash();
  update();
})();
