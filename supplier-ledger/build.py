"""Build the Supplier Ledger static site from data/places.json + data/crawl/*.json.

Usage: python build.py [--out site]
Writes data/companies.json (the dataset) and the static site into ./site.
"""
import argparse, collections, datetime as dt, glob, html, json, os, re, shutil, sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
import config as C
from crawl import domain_of

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
E = html.escape

# Google Maps category words that count as a primary signal for a category
MAPS_HINTS = {
    "injection-molding": ["plastic", "injection", "mold"], "cnc-machining": ["machine shop", "machining", "machinist"],
    "forging": ["forg"], "pcb-assembly": ["electronic", "circuit"], "metal-fabrication": ["fabricat", "welder", "steel"],
    "rubber-gaskets": ["gasket", "rubber", "seal"], "casters": ["caster", "wheel"],
    "industrial-packaging": ["packag", "box", "crate", "pallet supplier"], "hydraulics": ["hydraulic"],
    "powder-coating": ["powder coat", "coating"], "pallet-racking": ["rack", "shelving", "warehouse", "material handling"],
    "contract-manufacturing": ["contract", "manufacturer"], "metal-stamping": ["stamping", "metal"],
}
EXTRA_FILTERS = {  # capability/certification sub-pages: slug -> (label, kind, key)
    "iso-13485": ("ISO 13485 certified", "cert", "ISO 13485"),
    "as9100": ("AS9100 certified", "cert", "AS9100"),
    "iatf-16949": ("IATF 16949 certified", "cert", "IATF 16949"),
    "itar-registered": ("ITAR registered", "cert", "ITAR registered"),
    "iso-9001": ("ISO 9001 certified", "cert", "ISO 9001"),
    "nadcap": ("Nadcap accredited", "cert", "Nadcap"),
    "ipc-a-610": ("IPC-A-610 trained or certified", "cert", "IPC-A-610"),
    "medical": ("serving the medical industry", "ind", "Medical"),
    "aerospace": ("serving aerospace", "ind", "Aerospace"),
    "automotive": ("serving automotive", "ind", "Automotive"),
    "defense": ("serving defense", "ind", "Defense"),
}
SUB_TITLES = {  # how buyers phrase it
    ("injection-molding", "medical"): "Medical injection molding companies",
    ("cnc-machining", "as9100"): "AS9100 certified CNC machine shops",
    ("cnc-machining", "itar-registered"): "ITAR registered CNC machine shops",
}


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fmt_date(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


def lc(name):
    """Lower-case a category name for mid-sentence use, keeping acronyms like CNC and PCB."""
    w = name.split(" ", 1)
    return (w[0] if w[0].isupper() else w[0].lower()) + (" " + w[1] if len(w) > 1 else "")


def clean_quote(q):
    return re.sub(r"\s*[\u2014\u2013]\s*", " - ", q)


# ---------------------------------------------------------------- dataset

def load_companies():
    places = json.load(open(os.path.join(DATA, "places.json")))
    crawl = {}
    for f in glob.glob(os.path.join(DATA, "crawl", "*.json")):
        crawl[os.path.basename(f)[:-5]] = json.load(open(f))
    overrides = {}
    ofile = os.path.join(DATA, "overrides.json")  # corrections from companies, removals, client labels
    if os.path.exists(ofile):
        overrides = json.load(open(ofile))
    term_to_cat = {}
    for k, c in C.CATEGORIES.items():
        for t in [c["maps_term"]] + c.get("alt_terms", []):
            term_to_cat[t.lower()] = k
    comps = {}
    for p in places:
        d = domain_of(p.get("website") or "")
        if not d or d not in crawl or not crawl[d].get("live"):
            continue
        ov = overrides.get(d, {})
        if ov.get("remove"):
            continue
        st = C.STATE_ABBR.get(p.get("state") or "")
        if not st or not p.get("city"):
            continue
        cr = crawl[d]
        c = comps.get(d)
        if not c:
            c = comps[d] = {"id": slugify(d.replace(".", "-")), "domain": d, "name": clean_quote(ov.get("name") or p["title"].strip()),
                            "website": cr.get("final_url") or p["website"], "crawl": cr, "locations": [],
                            "maps_categories": set(), "found_by": set(), "client": bool(ov.get("client"))}
        loc_key = (p.get("street"), p.get("city"), st)
        if loc_key not in {(l["street"], l["city"], l["state"]) for l in c["locations"]}:
            c["locations"].append({"street": p.get("street"), "city": p["city"], "state": st, "postalCode": p.get("postalCode"),
                                   "phone": p.get("phone"), "maps_url": p.get("url"), "checked": p.get("maps_checked")})
        c["maps_categories"].update([x.lower() for x in (p.get("categories") or [])] + [(p.get("categoryName") or "").lower()])
        if (p.get("searchString") or "").lower() in term_to_cat:
            c["found_by"].add(term_to_cat[p["searchString"].lower()])
    out = []
    for d, c in comps.items():
        ev = c["crawl"]["evidence"]
        hits, in_title = ev.get("category_hits", {}), ev.get("category_in_title", [])
        cats = []
        for slug in C.CATEGORIES:
            if slug not in ev["categories"]:
                continue
            neg = C.NEGATIVE.get(slug)
            if neg and re.search(neg, " ".join([c["crawl"].get("home_title", ""), c["crawl"].get("home_description", "")] + sorted(c["maps_categories"])), re.I):
                continue
            maps_signal = slug in c["found_by"] and any(h in " ".join(c["maps_categories"]) for h in MAPS_HINTS[slug])
            if maps_signal or slug in in_title or hits.get(slug, 0) >= 3:
                cats.append(slug)
        if not cats:
            continue
        checked = c["crawl"]["checked"]
        fields = collections.OrderedDict()
        fields["name"] = {"value": c["name"], "source": c["locations"][0]["maps_url"], "source_type": "Google Maps listing", "checked": c["locations"][0]["checked"]}
        loc = c["locations"][0]
        if loc.get("street"):
            fields["address"] = {"value": f'{loc["street"]}, {loc["city"]}, {loc["state"]} {loc.get("postalCode") or ""}'.strip(),
                                 "source": loc["maps_url"], "source_type": "Google Maps listing", "checked": loc["checked"]}
        if loc.get("phone"):
            fields["phone"] = {"value": loc["phone"], "source": loc["maps_url"], "source_type": "Google Maps listing", "checked": loc["checked"]}
        fields["website"] = {"value": c["website"], "source": c["website"], "source_type": "Website loaded (HTTP 200)", "checked": checked}
        desc = c["crawl"].get("home_description")
        if desc and len(desc) > 40:
            fields["description"] = {"value": clean_quote(desc), "source": c["website"], "source_type": "Company website", "checked": checked}
        fields["capabilities"] = [{"category": s, "quote": clean_quote(ev["categories"][s]["quote"]), "source": ev["categories"][s]["source"], "checked": checked} for s in cats]
        if ev["certifications"]:
            fields["certifications"] = [{"name": k, "quote": clean_quote(v["quote"]), "source": v["source"], "checked": checked} for k, v in sorted(ev["certifications"].items())]
        if ev["industries"]:
            fields["industries"] = [{"name": k, "quote": clean_quote(v["quote"]), "source": v["source"], "checked": checked} for k, v in sorted(ev["industries"].items())]
        if ev["equipment"]:
            fields["equipment"] = [{"quote": clean_quote(x["quote"]), "source": x["source"], "checked": checked} for x in ev["equipment"]]
        if ev.get("founded"):
            f = ev["founded"]
            fields["founded"] = {"value": f["value"], "quote": clean_quote(f["quote"]), "source": f["source"], "checked": checked}
        nverified = len(fields)
        out.append({"id": c["id"], "domain": d, "name": c["name"], "website": c["website"], "categories": cats,
                    "locations": sorted(c["locations"], key=lambda l: (l["state"], l["city"])),
                    "states": sorted({l["state"] for l in c["locations"]}), "fields": fields,
                    "verified_fields": nverified,
                    "profile": nverified >= C.MIN_PROFILE_FIELDS + 1 and bool(cats) and bool(ev["certifications"] or ev["equipment"]),
                    "client": c["client"], "checked": checked})
    # unique ids
    seen = collections.Counter()
    for c in sorted(out, key=lambda x: x["domain"]):
        seen[c["id"]] += 1
        if seen[c["id"]] > 1:
            c["id"] += f"-{seen[c['id']]}"
    return sorted(out, key=lambda x: x["name"].lower())


# ---------------------------------------------------------------- html

CSS = """
:root{--ink:#16202a;--muted:#5b6773;--line:#dde3e8;--bg:#fbfcfd;--acc:#0b5cad;--chip:#eef3f8}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--acc)}header.top{border-bottom:1px solid var(--line);background:#fff}
.wrap{max-width:1120px;margin:0 auto;padding:0 18px}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:12px;padding-bottom:12px}
.brand{font-weight:700;text-decoration:none;color:var(--ink);font-size:18px}.brand small{font-weight:400;color:var(--muted);font-size:13px;margin-left:8px}
nav.top a{margin-left:14px;font-size:14px;color:var(--ink);text-decoration:none}
.crumbs{font-size:13px;color:var(--muted);margin:16px 0 4px}.crumbs a{color:var(--muted)}
h1{font-size:28px;line-height:1.25;margin:6px 0 10px}h2{font-size:20px;margin:28px 0 10px}
.verified{display:inline-block;background:#e9f6ee;color:#185c33;border:1px solid #bfe3cc;border-radius:4px;padding:2px 8px;font-size:13px;margin:4px 0 12px}
.lede{max-width:780px;color:#2c3843}.facts{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
.fact{background:#fff;border:1px solid var(--line);border-radius:6px;padding:8px 12px;font-size:14px}.fact b{display:block;font-size:20px}
.tablewrap{overflow-x:auto;border:1px solid var(--line);border-radius:6px;background:#fff}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}
th{background:#f3f6f9;font-weight:600;white-space:nowrap}tr:last-child td{border-bottom:0}
td.q{color:#3b4752;max-width:420px}td.q q{quotes:"\\201C" "\\201D"}.src{font-size:12px;color:var(--muted)}
.chip{display:inline-block;background:var(--chip);border-radius:3px;padding:1px 6px;margin:1px 3px 1px 0;font-size:12px;white-space:nowrap}
.cols{columns:3 220px;padding-left:18px}.cols li{margin:3px 0}
.box{background:#fff;border:1px solid var(--line);border-radius:6px;padding:14px 16px;margin:16px 0}
dl.kv{display:grid;grid-template-columns:180px 1fr;gap:8px 16px;margin:0}dl.kv dt{font-weight:600}dl.kv dd{margin:0}
footer{border-top:1px solid var(--line);margin-top:40px;padding:22px 0;font-size:13px;color:var(--muted);background:#fff}
.cta{font-size:14px;background:#f6f8fa;border:1px dashed var(--line);border-radius:6px;padding:10px 12px;margin:22px 0}
.label{background:#fff4d6;border:1px solid #f0d58a;border-radius:3px;padding:0 5px;font-size:12px}
@media(max-width:640px){h1{font-size:23px}dl.kv{grid-template-columns:1fr}nav.top{display:none}
table.stack thead{display:none}table.stack tr{display:block;border-bottom:1px solid var(--line);padding:8px 0}
table.stack td{display:block;border:0;padding:3px 10px}table.stack td[data-l]::before{content:attr(data-l);display:block;font-size:11px;color:var(--muted);text-transform:none}}
"""


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def date_badge(dates):
    dates = sorted(d for d in dates if d)
    if not dates:
        return ""
    if dates[0] == dates[-1]:
        return f'<div class="verified">Data verified on {fmt_date(dates[0])}</div>'
    return f'<div class="verified">Data verified on {fmt_date(dates[0])} to {fmt_date(dates[-1])}</div>'


def page(path, title, desc, body, crumbs, schema=(), canonical=None):
    url = C.SITE_URL + path
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": C.SITE_URL + u} for i, (n, u) in enumerate(crumbs)]}
    crumb_html = " › ".join(f'<a href="{u}">{E(n)}</a>' if i < len(crumbs) - 1 else E(n) for i, (n, u) in enumerate(crumbs))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{E(canonical or url)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{E(url)}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">
<style>{CSS}</style>{jsonld(bc)}{''.join(jsonld(s) for s in schema)}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">{C.BRAND}<small>US manufacturing suppliers</small></a>
<nav class="top"><a href="/categories/">Categories</a><a href="/methodology/">Methodology</a><a href="/data/">Data</a><a href="/about/">About</a></nav></div></header>
<main class="wrap"><div class="crumbs">{crumb_html}</div>{body}
<div class="cta">Supplier? See whether ChatGPT names you. Free check at <a href="{C.CTA_URL}">b2bleadsfromai.com/scan</a></div></main>
<footer><div class="wrap"><p>{E(C.DISCLOSURE)}</p>
<p>Corrections and removals: <a href="mailto:{C.CONTACT_EMAIL}">{C.CONTACT_EMAIL}</a>. Every fact on this site links to the page it came from. <a href="/methodology/">How we verify</a> · <a href="/about/">About</a> · <a href="/data/">Download the data (CC BY 4.0)</a></p></div></footer>
</body></html>"""


def org_schema(c, with_detail=False):
    loc = c["locations"][0]
    o = {"@type": "Organization", "name": c["name"], "url": c["website"],
         "address": {"@type": "PostalAddress", "streetAddress": loc.get("street"), "addressLocality": loc["city"],
                     "addressRegion": loc["state"], "postalCode": loc.get("postalCode"), "addressCountry": "US"}}
    same = [loc["maps_url"]] if loc.get("maps_url") else []
    if same:
        o["sameAs"] = same
    if c["profile"]:
        o["@id"] = f'{C.SITE_URL}/suppliers/{c["id"]}/#org'
    if loc.get("phone"):
        o["telephone"] = loc["phone"]
    if with_detail:
        o["knowsAbout"] = [C.CATEGORIES[s]["short"] for s in c["categories"]]
        if "certifications" in c["fields"]:
            o["hasCredential"] = [{"@type": "EducationalOccupationalCredential", "name": x["name"], "url": x["source"]} for x in c["fields"]["certifications"]]
        if "founded" in c["fields"]:
            o["foundingDate"] = str(c["fields"]["founded"]["value"])
    return o


def mailto(c):
    subj = quote(f"Listing correction: {c['name']} ({c['domain']})")
    return f'mailto:{C.CONTACT_EMAIL}?subject={subj}'


def list_table(rows, cat, state=None):
    trs = []
    for c in rows:
        locs = [l for l in c["locations"] if not state or l["state"] == state]
        loc = locs[0]
        cap = next(x for x in c["fields"]["capabilities"] if x["category"] == cat)
        certs = "".join(f'<span class="chip">{E(x["name"])}</span>' for x in c["fields"].get("certifications", []))
        name = f'<a href="/suppliers/{c["id"]}/">{E(c["name"])}</a>' if c["profile"] else E(c["name"])
        label = ' <span class="label">B2B Leads from AI client</span>' if c["client"] else ""
        more = f' <span class="src">+{len(locs)-1} more</span>' if len(locs) > 1 else ""
        trs.append(f"""<tr><td><b>{name}</b>{label}<br><a class="src" href="{E(c['website'])}" rel="nofollow noopener">{E(c['domain'])}</a></td>
<td data-l="Location">{E(loc['city'])}, {loc['state']}{more}</td>
<td class="q" data-l="What their own website says"><q>{E(cap['quote'])}</q><br><span class="src">Source: <a href="{E(cap['source'])}" rel="nofollow noopener">company website</a>, checked {fmt_date(cap['checked'])}</span></td>
<td data-l="Certifications stated on site">{certs or '<span class="src">None stated on site</span>'}</td></tr>""")
    return ('<div class="tablewrap"><table class="stack"><thead><tr><th>Company</th><th>Location</th><th>What their own website says</th>'
            '<th>Certifications stated on site</th></tr></thead><tbody>' + "".join(trs) + "</tbody></table></div>")


def compact_table(rows):
    trs = []
    for c in rows:
        loc = c["locations"][0]
        certs = ", ".join(x["name"] for x in c["fields"].get("certifications", []))
        name = f'<a href="/suppliers/{c["id"]}/">{E(c["name"])}</a>' if c["profile"] else E(c["name"])
        trs.append(f'<tr><td>{name}</td><td data-l="Location">{E(loc["city"])}, {loc["state"]}</td><td data-l="Website"><a href="{E(c["website"])}" rel="nofollow noopener">{E(c["domain"])}</a></td><td data-l="Certifications stated on site">{E(certs)}</td></tr>')
    return ('<div class="tablewrap"><table class="stack"><thead><tr><th>Company</th><th>Location</th><th>Website</th>'
            '<th>Certifications stated on site</th></tr></thead><tbody>' + "".join(trs) + "</tbody></table></div>")


def itemlist_schema(name, rows, path):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "url": C.SITE_URL + path,
            "numberOfItems": len(rows), "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": org_schema(c)} for i, c in enumerate(rows)]}


def dataset_schema(name, desc, path, feed, dates):
    return {"@context": "https://schema.org", "@type": "Dataset", "name": name, "description": desc, "url": C.SITE_URL + path,
            "dateModified": max(dates), "temporalCoverage": f"{min(dates)}/{max(dates)}", "isAccessibleForFree": True,
            "license": "https://creativecommons.org/licenses/by/4.0/", "spatialCoverage": "United States",
            "measurementTechnique": "Each listed company's own website was loaded and its capability text quoted, with the source URL and check date. Location and phone come from the company's Google Maps listing. Method: " + C.SITE_URL + "/methodology/",
            "creator": {"@type": "Organization", "name": C.PUBLISHER, "url": C.SITE_URL + "/about/"},
            "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": C.SITE_URL + feed}]}


def summarize(rows, state=None):
    certs = collections.Counter(x["name"] for c in rows for x in c["fields"].get("certifications", []))
    cities = collections.Counter(l["city"] for c in rows for l in c["locations"] if not state or l["state"] == state)
    return certs, cities


def facts_html(rows, state=None):
    certs, cities = summarize(rows, state)
    items = [f'<div class="fact"><b>{len(rows)}</b>suppliers listed</div>',
             f'<div class="fact"><b>{sum(1 for c in rows if c["fields"].get("certifications"))}</b>state a quality certification on their site</div>']
    for name in ("ISO 9001", "AS9100", "ISO 13485", "IATF 16949", "ITAR registered"):
        if certs.get(name, 0) >= 2:
            items.append(f'<div class="fact"><b>{certs[name]}</b>state {E(name)}</div>')
    if state and cities:
        top = ", ".join(f"{E(k)} ({v})" for k, v in cities.most_common(3))
        items.append(f'<div class="fact"><b>Most listed cities</b>{top}</div>')
    return '<div class="facts">' + "".join(items) + "</div>"


def answer_para(cat, rows, state=None, sub=None):
    """A plain, quotable answer sentence built only from counted data."""
    cn = C.CATEGORIES[cat]
    where = f"in {C.STATES[state]}" if state else "in the United States"
    certs, cities = summarize(rows, state)
    s = f"{C.BRAND} lists {len(rows)} {lc(cn['name'])} {where}"
    if sub:
        s += f" {EXTRA_FILTERS[sub][0]}"
    s += ", each checked against the company's own website."
    names = ", ".join(c["name"] for c in rows[:5]).rstrip(".")
    s += f" Alphabetically, the list starts with {names}."
    if state and cities:
        k, v = cities.most_common(1)[0]
        if v >= 2:
            s += f" {k} has the most listed locations ({v})."
    n9001 = certs.get("ISO 9001", 0)
    if n9001:
        s += f" {n9001} of them state ISO 9001 certification on their site."
    return f'<p class="lede">{E(s)}</p>'


def write(out, path, content):
    fn = os.path.join(out, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(out, path.strip("/"))
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(content)


def feed_item(c, cat=None):
    return {"name": c["name"], "website": c["website"], "profile": f'{C.SITE_URL}/suppliers/{c["id"]}/' if c["profile"] else None,
            "locations": [{k: l[k] for k in ("street", "city", "state", "postalCode", "phone")} for l in c["locations"]],
            "categories": c["categories"], "fields": c["fields"], "checked": c["checked"]}


def build(out):
    comps = load_companies()
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    today = dt.date.today().isoformat()
    json.dump(comps, open(os.path.join(DATA, "companies.json"), "w"), separators=(",", ":"), default=list)
    sitemap = []
    pages_made = collections.Counter()

    def emit(path, html_):
        write(out, path, html_)
        sitemap.append(path)

    by_cat = {s: [c for c in comps if s in c["categories"]] for s in C.CATEGORIES}
    cat_pages = {}
    # ---- category hubs, state pages, capability pages
    for slug, cat in C.CATEGORIES.items():
        rows = by_cat[slug]
        if len(rows) < C.MIN_LIST:
            continue
        state_counts = collections.Counter(st for c in rows for st in c["states"])
        min_state = C.MIN_LIST if slug in C.STATE_PRIORITY else C.NONPRIORITY_STATE_MIN
        states = [st for st, n in state_counts.most_common() if n >= min_state][: 10 if slug in C.STATE_PRIORITY else C.NONPRIORITY_STATE_MAX]
        subs = []
        for sub in C.ALLOWED_SUBS.get(slug, []):
            label, kind, key = EXTRA_FILTERS[sub]
            sel = [c for c in rows if any(x["name"] == key for x in c["fields"].get("certifications" if kind == "cert" else "industries", []))]
            if len(sel) >= C.MIN_SUB:
                subs.append((sub, sel))
        cat_pages[slug] = {"states": states, "subs": [s for s, _ in subs], "count": len(rows)}
        # feed
        os.makedirs(os.path.join(out, "data"), exist_ok=True)
        feed = f"/data/{slug}.json"
        json.dump({"title": cat["name"] + " in the United States", "publisher": C.PUBLISHER, "license": "CC BY 4.0",
                   "generated": today, "method": C.SITE_URL + "/methodology/", "count": len(rows),
                   "items": [feed_item(c) for c in rows]}, open(os.path.join(out, feed.strip("/")), "w"), separators=(",", ":"), default=list)
        dates = [c["checked"] for c in rows]
        # hub
        path = f"/{slug}/"
        title = f"{cat['name']} in the US: {len(rows)} verified suppliers"
        big = len(rows) > 150
        state_links = "".join(f'<li><a href="/{slug}/{slugify(C.STATES[st])}/">{cat["short"]} in {C.STATES[st]}</a> ({state_counts[st]})</li>' for st in states)
        sub_links = "".join(f'<li><a href="/{slug}/{s}/">{E(SUB_TITLES.get((slug, s), cat["name"] + " " + EXTRA_FILTERS[s][0]))}</a> ({len(sel)})</li>' for s, sel in subs)
        body = f"""<h1>{E(title)}</h1>{date_badge(dates)}
{answer_para(slug, rows)}<p class="lede">{E(cat['intro'])}</p>{facts_html(rows)}
{'<h2>By state</h2><ul class="cols">' + state_links + '</ul>' if states else ''}
{'<h2>By certification or industry</h2><ul class="cols">' + sub_links + '</ul>' if subs else ''}
<h2>All {len(rows)} suppliers, A to Z</h2><p class="src">Listed alphabetically. Nobody pays to be listed or to be placed higher. {'The quote from each company site is on the state pages and on each profile. ' if big else ''}Machine-readable copy with every quote and source: <a href="{feed}">{feed}</a></p>
{compact_table(rows) if big else list_table(rows, slug)}"""
        emit(path, page(path, title, f"{len(rows)} {lc(cat['name'])} in the US, each checked against its own website, with certifications and sources. Updated {fmt_date(max(dates))}.",
                        body, [("Home", "/"), (cat["name"], path)],
                        ([] if big else [itemlist_schema(title, rows, path)]) + [dataset_schema(f"{cat['name']} in the United States", f"{len(rows)} {lc(cat['name'])} with sourced capability statements", path, feed, dates)]))
        pages_made["hub"] += 1
        # state pages
        for st in states:
            srows = [c for c in rows if st in c["states"]]
            sname = C.STATES[st]
            spath = f"/{slug}/{slugify(sname)}/"
            stitle = f"{cat['name']} in {sname}: {len(srows)} verified suppliers"
            sfeed = f"/data/{slug}-{slugify(sname)}.json"
            json.dump({"title": f"{cat['name']} in {sname}", "publisher": C.PUBLISHER, "license": "CC BY 4.0", "generated": today,
                       "count": len(srows), "items": [feed_item(c) for c in srows]}, open(os.path.join(out, sfeed.strip("/")), "w"), separators=(",", ":"), default=list)
            sd = [c["checked"] for c in srows]
            # state x sub pages
            ssubs = []
            for s, sel in subs:
                ss = [c for c in sel if st in c["states"]]
                if (slug, s) in C.STATE_SUBS and len(ss) >= C.MIN_STATE_SUB:
                    ssubs.append((s, ss))
            ssub_links = "".join(f'<li><a href="/{slug}/{slugify(sname)}/{s}/">{E(SUB_TITLES.get((slug, s), cat["name"] + " " + EXTRA_FILTERS[s][0]))} in {sname}</a> ({len(ss)})</li>' for s, ss in ssubs)
            other_states = " · ".join(f'<a href="/{slug}/{slugify(C.STATES[o])}/">{C.STATES[o]}</a>' for o in states if o != st)
            body = f"""<h1>{E(stitle)}</h1>{date_badge(sd)}
{answer_para(slug, srows, st)}{facts_html(srows, st)}
{'<h2>Narrow the list</h2><ul class="cols">' + ssub_links + '</ul>' if ssubs else ''}
<h2>{len(srows)} suppliers in {sname}, A to Z</h2><p class="src">Listed alphabetically. Nobody pays to be listed or to be placed higher. JSON: <a href="{sfeed}">{sfeed}</a></p>
{list_table(srows, slug, st)}<h2>Other states</h2><p>{other_states}</p><p><a href="/{slug}/">All {lc(cat['name'])} in the US</a></p>"""
            emit(spath, page(spath, stitle, f"{len(srows)} {lc(cat['name'])} in {sname}, each checked against its own website. Certifications and sources shown. Updated {fmt_date(max(sd))}.",
                             body, [("Home", "/"), (cat["name"], path), (sname, spath)],
                             [itemlist_schema(stitle, srows, spath), dataset_schema(f"{cat['name']} in {sname}", f"{len(srows)} {lc(cat['name'])} located in {sname}", spath, sfeed, sd)]))
            pages_made["state"] += 1
            for s, ss in ssubs:
                lab = SUB_TITLES.get((slug, s), cat["name"] + " " + EXTRA_FILTERS[s][0])
                p3 = f"/{slug}/{slugify(sname)}/{s}/"
                t3 = f"{lab} in {sname}: {len(ss)} verified suppliers"
                d3 = [c["checked"] for c in ss]
                body = f"""<h1>{E(t3)}</h1>{date_badge(d3)}{answer_para(slug, ss, st, s)}
<p class="lede">Each company below states this on its own website. The quote and link are shown so you can check it yourself. Always ask for a current certificate before you place an order.</p>
{list_table(ss, slug, st)}<p><a href="{spath}">All {lc(cat['name'])} in {sname}</a> · <a href="/{slug}/{s}/">{E(lab)} in all states</a></p>"""
                emit(p3, page(p3, t3, f"{len(ss)} {lc(lab)} in {sname}, with the claim quoted from each company's site. Updated {fmt_date(max(d3))}.",
                              body, [("Home", "/"), (cat["name"], path), (sname, spath), (lab, p3)], [itemlist_schema(t3, ss, p3)]))
                pages_made["state_sub"] += 1
        # national sub pages
        for s, sel in subs:
            lab = SUB_TITLES.get((slug, s), cat["name"] + " " + EXTRA_FILTERS[s][0])
            p2 = f"/{slug}/{s}/"
            t2 = f"{lab} in the US: {len(sel)} verified suppliers"
            d2 = [c["checked"] for c in sel]
            kind, key = EXTRA_FILTERS[s][1], EXTRA_FILTERS[s][2]
            sc = collections.Counter(st for c in sel for st in c["states"])
            body = f"""<h1>{E(t2)}</h1>{date_badge(d2)}{answer_para(slug, sel, None, s)}
<p class="lede">Each company below states {'the ' + E(key) + ' certification' if kind == 'cert' else 'work for the ' + E(key.lower()) + ' industry'} on its own website. The quote and link are in the table. Always ask for a current certificate before you place an order.</p>
<div class="facts">{''.join(f'<div class="fact"><b>{n}</b>in {C.STATES[k]}</div>' for k, n in sc.most_common(4))}</div>
{list_table(sel, slug)}<p><a href="{path}">All {lc(cat['name'])}</a></p>"""
            emit(p2, page(p2, t2, f"{len(sel)} {lc(lab)} in the US, with the claim quoted from each company's site. Updated {fmt_date(max(d2))}.",
                          body, [("Home", "/"), (cat["name"], path), (lab, p2)], [itemlist_schema(t2, sel, p2)]))
            pages_made["sub"] += 1

    # ---- profiles
    for c in comps:
        if not c["profile"]:
            continue
        f = c["fields"]
        p = f"/suppliers/{c['id']}/"

        def src(x, label="source"):
            return f'<span class="src"><a href="{E(x["source"])}" rel="nofollow noopener">{label}</a>, checked {fmt_date(x["checked"])}</span>'
        rows = []
        for k in ("name", "address", "phone", "website"):
            if k in f:
                v = f[k]
                val = f'<a href="{E(v["value"])}" rel="nofollow noopener">{E(v["value"])}</a>' if k == "website" else E(str(v["value"]))
                rows.append(f'<dt>{k.capitalize()}</dt><dd>{val}<br>{src(v, v["source_type"])}</dd>')
        if len(c["locations"]) > 1:
            rows.append("<dt>Other locations</dt><dd>" + "<br>".join(f'{E(l.get("street") or "")}, {E(l["city"])}, {l["state"]}' for l in c["locations"][1:]) + "</dd>")
        if "founded" in f:
            rows.append(f'<dt>Founded</dt><dd>{f["founded"]["value"]} <q>{E(f["founded"]["quote"])}</q><br>{src(f["founded"], "company website")}</dd>')
        if "description" in f:
            rows.append(f'<dt>In their words</dt><dd><q>{E(f["description"]["value"])}</q><br>{src(f["description"], "company website")}</dd>')
        caps = "".join(f'<tr><td><a href="/{x["category"]}/">{C.CATEGORIES[x["category"]]["short"]}</a></td><td class="q"><q>{E(x["quote"])}</q><br>{src(x, "company website")}</td></tr>' for x in f["capabilities"])
        certs = "".join(f'<tr><td>{E(x["name"])}</td><td class="q"><q>{E(x["quote"])}</q><br>{src(x, "company website")}</td></tr>' for x in f.get("certifications", []))
        inds = "".join(f'<tr><td>{E(x["name"])}</td><td class="q"><q>{E(x["quote"])}</q><br>{src(x, "company website")}</td></tr>' for x in f.get("industries", []))
        eq = "".join(f'<li><q>{E(x["quote"])}</q> {src(x, "company website")}</li>' for x in f.get("equipment", []))
        loc = c["locations"][0]
        title = f"{c['name']}, {loc['city']}, {C.STATES[loc['state']]}: capabilities and certifications"
        body = f"""<h1>{E(c['name'])}</h1><p class="lede">{E(', '.join(C.CATEGORIES[s]['short'] for s in c['categories']))} in {E(loc['city'])}, {C.STATES[loc['state']]}.</p>
{date_badge([c['checked']])}{'<p><span class="label">B2B Leads from AI client</span></p>' if c['client'] else ''}
<div class="box"><dl class="kv">{''.join(rows)}</dl></div>
<h2>Capabilities</h2><div class="tablewrap"><table><thead><tr><th>Category</th><th>What their website says</th></tr></thead><tbody>{caps}</tbody></table></div>
{'<h2>Certifications stated on their website</h2><div class="tablewrap"><table><thead><tr><th>Certification</th><th>Evidence</th></tr></thead><tbody>' + certs + '</tbody></table></div><p class="src">A statement on a website is not a certificate. Ask the supplier for a current certificate and check it with the issuing registrar.</p>' if certs else ''}
{'<h2>Industries served</h2><div class="tablewrap"><table><thead><tr><th>Industry</th><th>Evidence</th></tr></thead><tbody>' + inds + '</tbody></table></div>' if inds else ''}
{'<h2>Equipment and facilities</h2><ul>' + eq + '</ul>' if eq else ''}
<div class="box"><b>Is this your company?</b> Claim or correct this listing by email: <a href="{mailto(c)}">{C.CONTACT_EMAIL}</a> (write to {C.CONTACT_EMAIL} with the page address). Listings are free and corrections are free.</div>"""
        crumbs = [("Home", "/"), (C.CATEGORIES[c["categories"][0]]["name"], f"/{c['categories'][0]}/"), (c["name"], p)]
        org = {"@context": "https://schema.org", **org_schema(c, True)}
        emit(p, page(p, title, f"{c['name']} in {loc['city']}, {loc['state']}: {', '.join(lc(C.CATEGORIES[s]['short']) for s in c['categories'])}. Every fact sourced from the company's site or Google Maps listing, checked {fmt_date(c['checked'])}.",
                     body, crumbs, [org]))
        pages_made["profile"] += 1

    # ---- home + categories index
    cat_li = "".join(f'<li><a href="/{s}/">{C.CATEGORIES[s]["name"]}</a> ({v["count"]})</li>' for s, v in cat_pages.items())
    all_dates = [c["checked"] for c in comps]
    n_listed = len({c["id"] for s in cat_pages for c in by_cat[s]})
    body = f"""<h1>US manufacturing suppliers, checked one by one</h1>{date_badge(all_dates)}
<p class="lede">{C.BRAND} lists {n_listed} US manufacturers and industrial suppliers across {len(cat_pages)} categories. Every company is here because its own website says it does the work, and we quote the line and link the page. Locations and phones come from each company's Google Maps listing. Nobody pays to be listed and order is alphabetical.</p>
<h2>Categories</h2><ul class="cols">{cat_li}</ul>
<h2>How this list differs from auto-generated lists</h2><ul>
<li>Every listing quotes the company's own website, with the link and the date we checked it.</li>
<li>Certifications appear only when the company states them, and the statement is shown.</li>
<li>Lists are by US state and by certification, the way buyers ask.</li>
<li>Order is alphabetical. No ads, no sponsored placement.</li>
<li>Every list is downloadable as JSON under CC BY 4.0.</li></ul>"""
    emit("/", page("/", f"{C.BRAND}: verified US manufacturing suppliers by category and state", f"{n_listed} US manufacturers in {len(cat_pages)} categories, each checked against its own website, with sources and dates.", body, [("Home", "/")],
                   [{"@context": "https://schema.org", "@type": "WebSite", "name": C.BRAND, "url": C.SITE_URL + "/", "publisher": {"@type": "Organization", "name": C.PUBLISHER}}]))
    states_li = ""
    for s, v in cat_pages.items():
        states_li += f'<h2><a href="/{s}/">{C.CATEGORIES[s]["name"]}</a> ({v["count"]})</h2><p>' + " · ".join(f'<a href="/{s}/{slugify(C.STATES[st])}/">{C.STATES[st]}</a>' for st in v["states"]) + (" · " if v["states"] and v["subs"] else "") + " · ".join(f'<a href="/{s}/{x}/">{E(SUB_TITLES.get((s, x), EXTRA_FILTERS[x][0].capitalize()))}</a>' for x in v["subs"]) + "</p>"
    emit("/categories/", page("/categories/", "All categories and states", "Every category, state and certification list on Supplier Ledger.", "<h1>All categories and states</h1>" + date_badge(all_dates) + states_li, [("Home", "/"), ("Categories", "/categories/")]))

    # ---- methodology, about, data
    meth = f"""<h1>How Supplier Ledger verifies suppliers</h1>{date_badge(all_dates)}
<h2>1. Finding candidates</h2><p>We search Google Maps business listings for each category in each state (through the Apify Google Maps actor) and keep only places that have a website and are not marked closed. We do not copy listings from Thomasnet, IQS Directory or any other directory.</p>
<h2>2. Checking the company's own website</h2><p>We load the company's website and up to four of its pages about capabilities, quality, industries or equipment. A company is listed in a category only if its own site describes that work, and either it was found in that category's search with a matching Google category, the phrase appears in its page title or description, or the site describes the work at least three times. We quote the sentence and link the page it came from.</p>
<h2>3. Certifications, industries and equipment</h2><p>We record a certification only when the company's site states it, and we skip sentences such as "working toward ISO 13485". A website statement is not a certificate: ask for the current certificate before ordering.</p>
<h2>4. What counts as a verified field</h2><p>Name, address, phone (Google Maps listing), website (loaded successfully on the check date), description, capabilities, certifications, industries, equipment and founding year (company website). A company gets its own profile page when it has at least {C.MIN_PROFILE_FIELDS + 1} verified fields, including a capability and either a stated certification or an equipment or facility detail. Others are listed by name, city and website only.</p>
<h2>5. Order and money</h2><p>Lists are alphabetical. Nobody pays to be listed, and nobody can pay for position. If a company ever becomes a client of B2B Leads from AI, its listing is labelled.</p>
<h2>6. Freshness</h2><p>Every fact carries the date we checked it. Data older than {C.STALE_DAYS} days is re-checked, and companies whose sites stop loading are removed.</p>
<h2>7. Lists we never publish</h2><p>We do not publish a list with fewer than {C.MIN_LIST} suppliers, and we do not rank suppliers as "best".</p>
<h2>Corrections</h2><p>Email <a href="mailto:{C.CONTACT_EMAIL}">{C.CONTACT_EMAIL}</a> with the page address. We fix or remove listings on request.</p>"""
    emit("/methodology/", page("/methodology/", "Methodology: how Supplier Ledger verifies suppliers", "How we find, check, source and date every supplier listing.", meth, [("Home", "/"), ("Methodology", "/methodology/")]))
    about = f"""<h1>About Supplier Ledger</h1>{date_badge(all_dates)}<p class="lede">{C.BRAND} is a free list of US manufacturing suppliers where every fact links to its source and carries the date it was checked.</p>
<h2>Who publishes it</h2><p>{E(C.DISCLOSURE)}</p><p>Neither RankCitations nor B2B Leads from AI affects who is listed here or in what order. Nobody can pay to be listed or to move up.</p>
<h2>Contact</h2><p><a href="mailto:{C.CONTACT_EMAIL}">{C.CONTACT_EMAIL}</a></p>"""
    emit("/about/", page("/about/", "About Supplier Ledger", "Who publishes Supplier Ledger and how it is funded.", about, [("Home", "/"), ("About", "/about/")]))
    feeds = "".join(f'<li><a href="/data/{s}.json">/data/{s}.json</a> ({v["count"]} suppliers)</li>' for s, v in cat_pages.items())
    emit("/data/", page("/data/", "Download the Supplier Ledger data", "JSON feeds for every category, CC BY 4.0.",
                        f"<h1>Download the data</h1>{date_badge(all_dates)}<p>Every category is available as JSON under CC BY 4.0. Please credit {C.BRAND} and link to the list.</p><ul>{feeds}</ul><p>State feeds use the pattern /data/&lt;category&gt;-&lt;state&gt;.json.</p>",
                        [("Home", "/"), ("Data", "/data/")]))

    # ---- llms.txt, robots, sitemap, 404, CNAME
    llms = [f"# {C.BRAND}", "", f"> {C.TAGLINE} Lists of US manufacturers by category, state and certification. Each listing quotes the company's own website with a source link and check date. Alphabetical; nobody pays for placement.", "",
            f"Publisher: {C.PUBLISHER}. {C.DISCLOSURE}", "", "## Methodology", f"- [How we verify]({C.SITE_URL}/methodology/)", "", "## Categories"]
    for s, v in cat_pages.items():
        llms.append(f"- [{C.CATEGORIES[s]['name']} in the US ({v['count']})]({C.SITE_URL}/{s}/): JSON {C.SITE_URL}/data/{s}.json")
        for st in v["states"]:
            llms.append(f"  - [{C.CATEGORIES[s]['short']} in {C.STATES[st]}]({C.SITE_URL}/{s}/{slugify(C.STATES[st])}/)")
        for x in v["subs"]:
            llms.append(f"  - [{SUB_TITLES.get((s, x), C.CATEGORIES[s]['name'] + ' ' + EXTRA_FILTERS[x][0])}]({C.SITE_URL}/{s}/{x}/)")
    open(os.path.join(out, "llms.txt"), "w").write("\n".join(llms) + "\n")
    bots = ["*", "Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "Claude-SearchBot", "Claude-User", "ClaudeBot", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "meta-externalagent", "Amazonbot", "DuckDuckBot"]
    open(os.path.join(out, "robots.txt"), "w").write("\n".join(f"User-agent: {b}\nAllow: /\n" for b in bots) + f"\nSitemap: {C.SITE_URL}/sitemap.xml\n")
    sm = "".join(f"<url><loc>{C.SITE_URL}{p}</loc><lastmod>{today}</lastmod></url>" for p in sitemap)
    open(os.path.join(out, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(out, "404.html"), "w").write(page("/404.html", "Page not found", "Page not found", '<h1>Page not found</h1>' + date_badge(all_dates) + '<p><a href="/categories/">Browse all categories</a></p>', [("Home", "/")]))
    open(os.path.join(out, "CNAME"), "w").write(C.SITE_URL.split("//")[1] + "\n")
    open(os.path.join(out, ".nojekyll"), "w").write("")
    stats = {"built": today, "companies_listed": n_listed, "profiles": pages_made["profile"], "pages": dict(pages_made),
             "total_pages": len(sitemap), "categories": {s: {"count": v["count"], "states": v["states"], "subs": v["subs"]} for s, v in cat_pages.items()}}
    json.dump(stats, open(os.path.join(DATA, "build-stats.json"), "w"), indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "site"))
    build(ap.parse_args().out)
