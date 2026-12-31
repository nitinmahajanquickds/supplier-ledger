"""Ranked "top suppliers for X in Y" lists on Supplier Ledger.

Writers draft each list as data/new-pages-*/<slug>/ (page.json, candidates.csv,
evidence.csv) with that folder's build_drafts.py. A list goes live only when a
reviewer adds its slug to data/ranked-lists.json after the fact and score review.
build.py calls emit_ranked() so approved lists ship with the rest of the site.
"""
import importlib.util
import json
from html import escape
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
APPROVED = os.path.join(DATA, "ranked-lists.json")

# Which directory category each list belongs to, by slug prefix, for hub links.
CATEGORY_BY_PREFIX = [
    ("cnc-machining", "cnc-machining"),
    ("cnc-machine-shops", "cnc-machining"),
    ("forging", "forging"),
    ("contract-manufacturers", "contract-manufacturing"),
    ("ems-", "pcb-assembly"),
    ("pcb-", "pcb-assembly"),
    ("injection-molding", "injection-molding"),
    ("metal-fabrication", "metal-fabrication"),
    ("metal-stamping", "metal-stamping"),
]


def approved_slugs():
    if not os.path.exists(APPROVED):
        return []
    return list(json.load(open(APPROVED)).get("approved", []))


def category_for(slug):
    for prefix, cat in CATEGORY_BY_PREFIX:
        if slug.startswith(prefix):
            return cat
    return None


def _drafts():
    """slug -> draft folder, newest batch wins."""
    found = {}
    for batch in sorted(d for d in os.listdir(DATA) if d.startswith("new-pages-")):
        root = os.path.join(DATA, batch)
        for slug in os.listdir(root):
            if os.path.exists(os.path.join(root, slug, "page.json")):
                found[slug] = os.path.join(root, slug)
    return found


def _builder(root):
    spec = importlib.util.spec_from_file_location("build_drafts_" + os.path.basename(root), os.path.join(root, "build_drafts.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def _d(d):
    return f"{int(d[8:10])} {MONTHS[int(d[5:7]) - 1]} {d[:4]}"


FIT_CSS = ("<style>table.fit{display:block;width:100%;border:0}table.fit caption{display:block;text-align:left;margin-bottom:10px}"
           "table.fit thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}table.fit tbody{display:block}"
           "table.fit tbody tr{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px;padding:16px 14px;border-bottom:1px solid #d9d4c8}"
           "table.fit tbody td{display:block;border:0;padding:0;font-size:15px;line-height:1.5;white-space:normal;background:none}"
           "table.fit tbody td:first-child,table.fit tbody td:last-child{grid-column:1/-1}table.fit tbody td:first-child{font-size:19px;font-weight:700}"
           "table.fit tbody td::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;color:#4d5c22;margin-bottom:3px}"
           "table.fit tbody td:first-child::before{display:none}@media(max-width:640px){table.fit tbody tr{grid-template-columns:1fr}}</style>")
FIT_HEADS = ["Supplier", "Who it's for", "Who it's not for", "What's good", "What's not good", "How it quotes"]


def fit_table(data, r, day):
    """Page standard section 12 honest fit table, built from each supplier's evidence fields in page.json.
    r["fit"][name] can override any cell (keys: for, not_for, good, not_good, quotes)."""
    over = r.get("fit", {})
    rows = []
    for i, v in enumerate(data["suppliers"], 1):
        o = over.get(v["name"], {})
        good = "; ".join(v["features"][:2]) + (f"; {', '.join(v['standards'][:2])} listed" if v.get("standards") else "")
        cells = [f'<a href="#pick-{i}">{escape(v["name"])}</a>',
                 escape(o.get("for", v["fit"][:1].upper() + v["fit"][1:])),
                 escape(o.get("not_for", f"Buyers who need {v['lack']} confirmed before they send a drawing")),
                 escape(o.get("good", good[:1].upper() + good[1:])),
                 escape(o.get("not_good", f"Does not publish {v['lack']}")),
                 escape(o.get("quotes", f"No prices on the pages we read ({day}); expect a quote per drawing"))]
        rows.append("<tr>" + "".join(f'<td data-l="{FIT_HEADS[j]}">{c}</td>' for j, c in enumerate(cells)) + "</tr>")
    head = "".join(f"<th>{h}</th>" for h in FIT_HEADS)
    return (f'<table class="stack picks fit"><caption>Who each supplier suits, from what it publishes ({day})</caption>'
            f"<thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table>")


def apply_refresh(slug, h, data=None):
    """Page standard 1.2.105 s11 refresh: best-for lines, AI-answer test, What changed, dates.
    Data in data/refresh/<slug>.json (workfiles/b2bleads/refresh-2026-12-30/sl/refresh_sl.py)."""
    import re
    p = os.path.join(os.path.dirname(__file__), "data", "refresh", slug + ".json")
    if not os.path.exists(p):
        return h
    r = json.load(open(p))
    h = h.replace("<p><strong>Best for ", '<p class="best-for"><strong>Best for ')
    if data and r.get("fit_day") and 'table class="stack picks fit"' not in h:
        i = h.find("</table>")  # after the at-a-glance picks table
        if i >= 0:
            i += len("</table>")
            h = h[:i] + "\n" + fit_table(data, r, _d(r["fit_day"])) + h[i:]
            h = h.replace("</head>", FIT_CSS + "</head>", 1)
        for i, v in enumerate(data["suppliers"], 1):
            if v.get("noshot"):  # S21: one entry may say why it has no photo
                h = h.replace(f'<section class="entry" id="pick-{i}">', f'<section class="entry" id="pick-{i}" data-noshot="{escape(v["noshot"])}">', 1)
            for im in v["images"]:
                if im.get("captured"):  # photo added after the batch day
                    h = re.sub(r'(src="/ledger-assets/' + re.escape(im["file"]) + r'"[\s\S]*?, captured )[^.<]+', r"\g<1>" + _d(im["captured"]), h, count=1)
        # in-use captions name the page each photo came from (S6)
        h = re.sub(r'(<figcaption>[^<]*<a href="[^"]+">)([^<]+?) industrial photography</a>', r"\1Source: \2's own site</a>", h)
    if r.get("ai_html") and 'id="ai-answers"' not in h:
        i = h.find('<details class="sec" id="others"')
        h = h[:i] + r["ai_html"] + "\n     " + h[i:] if i >= 0 else h
    m = re.search(r'Published <time datetime="(\d{4}-\d\d-\d\d)">', h)
    pub = m.group(1) if m else r["modified"]
    log = [(pub, "Published.")] + [tuple(x) for x in r.get("revs", [])] + [(r["modified"], r["change"])]
    merged = {}  # one entry per date: a page published and corrected the same day shows one line
    for d, t in log:
        merged[d] = (merged[d] + " " + t) if d in merged and t not in merged[d] else merged.get(d, t)
    log = list(merged.items())
    items = "".join(f'<li><time datetime="{d}">{_d(d)}</time>: {escape(t)}</li>' for d, t in log)
    i = h.find('<section id="sources">')
    if i >= 0 and 'id="changelog"' not in h:
        h = h[:i] + f'<section id="changelog"><h2>What changed</h2><ul class="list">{items}</ul></section>\n     ' + h[i:]
    h = re.sub(r'Last updated <time datetime="[^"]+">[^<]+</time>',
               f'Last updated <time datetime="{r["modified"]}">{_d(r["modified"])}</time>', h)
    h = re.sub(r'"dateModified": "[^"]+"', f'"dateModified": "{r["modified"]}"', h)
    return h


def emit_ranked(out, emit_raw):
    """Render every approved list. Returns [(slug, title, place, category)]."""
    drafts = _drafts()
    made, used = [], set()
    assets_out = os.path.join(out, "ledger-assets")
    for slug in approved_slugs():
        if slug not in drafts:
            raise SystemExit(f"ranked-lists.json approves {slug} but no draft folder has it")
        folder = drafts[slug]
        root = os.path.dirname(folder)
        mod = _builder(root)
        from pathlib import Path
        html_ = mod.render(Path(folder)).replace("Draft dated <time", "Published <time")
        data = json.load(open(os.path.join(folder, "page.json")))
        html_ = apply_refresh(slug, html_, data)
        os.makedirs(assets_out, exist_ok=True)
        files = ["nitin.jpg"] + [s["file"] for v in data["suppliers"] for s in v["images"]]
        for f in files:
            if f in used and f != "nitin.jpg":
                raise SystemExit(f"Image {f} is reused across ranked lists")
            used.add(f)
            shutil.copy2(os.path.join(root, "assets", f), assets_out)
        emit_raw(f"/{slug}/", html_)
        made.append((slug, data["title"], data["place"], category_for(slug)))
    return made


def links_html(lists, category=None):
    rows = [x for x in lists if category is None or x[3] == category]
    if not rows:
        return ""
    lis = "".join(f'<li><a href="/{s}/">{escape(t)}</a></li>' for s, t, _, _ in rows)
    return ("<h2>Ranked lists</h2><p>Lists ranked by documented evidence, with the scoring shown on each page. "
            f"Nobody can pay for a spot on these lists.</p><ul>{lis}</ul>")
