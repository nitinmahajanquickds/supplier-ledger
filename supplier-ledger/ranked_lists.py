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
