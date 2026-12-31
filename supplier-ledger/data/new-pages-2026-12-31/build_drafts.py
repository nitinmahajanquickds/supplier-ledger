"""Offline listicle previews only. Run with --out <new temporary directory>."""
import argparse
import csv
from html import escape as esc
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
DATE = "2026-12-31"
DAY = "31 Dec 2026"
HOST = "https://suppliers.rankcitations.com"
PROFILE = "https://www.linkedin.com/in/nitinmahajan2"
CSS = """
*{box-sizing:border-box}body{margin:0;color:#142e3d;background:white;font:18px/1.6 system-ui,sans-serif}
main,nav{max-width:1240px;margin:auto;padding:18px 4%}nav{border-bottom:1px solid #b5cbca}
p,ul,ol,blockquote,figure,.byline{max-width:78ch}h1,h2,h3{line-height:1.2;letter-spacing:-.025em}
h1{font-size:clamp(34px,5vw,55px);max-width:24ch;margin:0 0 24px}h2{font-size:26px}h3{font-size:21px}
a{color:#005b63;text-underline-offset:3px}img{display:block;max-width:100%;height:auto}
.byline{display:flex;align-items:center;gap:16px;font-size:15px}.byline img{border-radius:50%;flex:none}
#tldr,#verdict{background:#edf6f3;padding:18px 22px;border-left:4px solid #006d63}
.sec,section.entry,#faq details{padding:18px 0;border-top:1px solid #bfd2d2}
summary{cursor:pointer;color:#005b63;font-weight:700}summary h2{display:inline}
blockquote{margin:20px 0;background:#f5f5f1;padding:20px;font:18px/1.6 Georgia,serif}
.nm:before{content:"Nitin Mahajan, in his words";display:block;font:600 14px system-ui;margin-bottom:8px}
figure{margin:24px 0}figcaption,small,.notes{font-size:15px}
caption{font-weight:700;text-align:left;padding:10px 0}table{width:100%;border-collapse:collapse;table-layout:fixed;margin:18px 0}
th,td{padding:10px 7px;text-align:left;vertical-align:top;overflow-wrap:anywhere;border-bottom:1px solid #c2d4d4}
th{font-size:17px;font-weight:700;background:#e1efec;color:#112f39}td{font-size:15px;color:#142e3d}
tr:nth-child(even){background:#f6f9f8}.picks th:first-child{width:15%}.picks th:nth-child(2){width:17%}
.honest th:nth-child(2){width:7%}.picks th:nth-child(3){width:9%}.entry h3{margin-top:6px}#sources li{margin-bottom:8px}
@media(max-width:1000px){caption,table,tbody,tr,td{display:block}thead{position:absolute;clip-path:inset(100%);width:1px}
td{display:grid;grid-template-columns:36% 1fr;gap:8px}td:before{content:attr(data-label);font-weight:700}
tr{margin-bottom:20px;border-top:3px solid #006d63}body{font-size:17px}.byline{align-items:start;flex-wrap:wrap}}
"""


def read_csv(folder, filename):
    with (folder / filename).open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def table(headers, rows, style="", caption=None):
    head = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = ""
    for row in rows:
        cells = "".join(f'<td data-label="{h}">{v}</td>' for h, v in zip(headers, row))
        body += f'<tr>{cells}</tr>'
    caption = caption or ("Supplier comparison" if style else "Illustrative costs by lot size")
    return f'<div role="region" tabindex="0" aria-label="{caption}"><table class="{style}"><caption>{caption}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def section(anchor, title, body, opened=False):
    return (f'<details class="sec" id="{anchor}"{" open" if opened else ""}>'
            f'<summary><h2>{esc(title)}</h2></summary>{body}</details>')


MISSING = f"Not published (checked {DAY})"


def validate_rank(vendor, facts):
    pairs = list(zip(vendor["features"], vendor["links"])) + vendor["specs"]
    dated = {(r["claim"], r["url"]) for r in facts
             if r["field"] in {"process", "capability"} and r["checked"] == DATE and r["quote"].strip()}
    if len(vendor["features"]) != len(vendor["links"]):
        raise ValueError(f"Unlinked feature for {vendor['name']}")
    if len({claim.casefold() for claim, _ in pairs}) < 4 or any(tuple(p) not in dated for p in pairs):
        raise ValueError(f"Fewer than four sourced facts or missing evidence for {vendor['name']}")
    if not vendor["lack"].strip():
        raise ValueError(f"Missing limitation for {vendor['name']}")


def example(x, first, second):
    qty, currency = x["quantity"], x["currency"]
    a, b = x["setup_a"], x["setup_b"]
    u, v = x["unit_a"], x["unit_b"]
    crossing = (a - b) / (v - u)
    big = max(qty * 2, int(-(-crossing * 1.5 // 1000)) * 1000)  # second volume sits above the break-even
    money = lambda n: f"{n:,.0f}" if float(n).is_integer() else f"{n:,.2f}"
    rows = []
    for label, setup, unit in [("A", a, u), ("B", b, v)]:
        for count in (qty, big):
            total = setup + count * unit
            rows.append([label, f"{count:,}", money(setup), f"{unit:,.2f}", money(total), f"{total/count:,.2f}"])
    return f"""<p>Neither {first} nor {second} supplied these numbers. This hypothetical purchase of a {esc(x['item'])} shows when a larger setup bill pays for itself. All amounts are in {currency}.</p>
    <p>Assume a single setup for {qty:,} or {big:,} pieces. Each offer covers the same delivered condition. Divide the order total by the number of accepted units.</p>
    {table(["Offer","Quantity","Setup","Piece rate","Total","Each incl. setup"],rows)}
    <p>A costs {currency} {money(a-b)} more to set up and saves {currency} {v-u:,.2f} per {esc(x['item'])}. The break-even is about {round(crossing):,} pieces. Above it A wins if the tooling cost stays fixed.</p>"""


def render(folder):
    data = json.loads((folder / "page.json").read_text())
    candidates = read_csv(folder, "candidates.csv")
    evidence = read_csv(folder, "evidence.csv")
    vendors = data["suppliers"]
    assert 25 <= len(candidates) <= 40 and 2 <= len(vendors) <= 10
    assert [v["name"] for v in vendors] == [x["supplier"] for x in candidates[:len(vendors)]]
    assert len({x["domain"] for x in candidates}) == len(candidates)
    scores = []
    for idx, row in enumerate(candidates):
        points = sum(int(row[k]) for k in ("certifications","process","capacity","proof","reputation","ai_visibility"))
        assert row["responsiveness"] == "not tested"
        assert points == int(row["raw_85"]) and round(points * 100 / 85, 1) == float(row["score_100"])
        assert row["decision"] == ("keep" if idx < len(vendors) else "drop")
        if row["decision"] == "keep":
            scores.append(points)
    assert scores == sorted(scores, reverse=True)
    url, title, place = data["url"], data["title"], data["place"]
    assert url == f"{HOST}/{folder.name}/"
    first, second = [esc(x["name"]) for x in vendors[:2]]
    f1, f2 = vendors[0]["features"]
    assert data["title"].startswith(f"Top {len(vendors)} ")
    size = len(candidates)
    tldr = (f"At Supplier Ledger we compared {size} candidates using dated supplier records. "
            f"Start with {first} for {esc(vendors[0]['fit'])} because it lists {esc(f1)} and {esc(f2)}. "
            f"Consider {second} for {esc(vendors[1]['fit'])}. This list is a poor fit for buyers needing confirmed delivery dates.")
    summary = f"Compare {len(vendors)} {data['process']} suppliers in {place} by equipment, evidence score and job fit. Check lead times and questions for your quote."
    picks, entries, sources, products, items = [], [], [], [], []
    chunks = {}
    for pos, (v, row) in enumerate(zip(vendors, candidates), 1):
        start = len(entries)
        name, fit = esc(v["name"]), esc(v["fit"])
        facts = [e for e in evidence if e["supplier"] == v["name"]]
        assert all(e["checked"] and e["url"] and e["quote"] for e in facts)
        for column, field, unit in (("certifications", "certificate expiry", 10),
                                    ("reputation", "Google rating", 10),
                                    ("ai_visibility", "AI answer", 5)):
            if int(row[column]) > unit * sum(e["field"] == field for e in facts):
                raise ValueError(f"Missing {field} evidence for {name}")
        validate_rank(v, facts)
        terms = [link(u, t) for t, u in zip(v["features"], v["links"])]
        specs = [link(u, t) for t, u in v["specs"]]
        docs = [r for r in facts if r["field"] == "certificate expiry"]
        citations = [link(r["url"], r["claim"]) for r in docs]
        standards = ", ".join(map(esc, v["standards"]))
        quality = " · ".join(citations) or ("Supplier lists " + standards if standards else MISSING)
        score = row["score_100"]
        limits = [esc(t) for t in (v["tolerance"], v["lead"]) if t and not any(t in st for st, _ in v["specs"])]
        picks.append([link(f"#pick-{pos}", v["name"]), fit, score, quality,
                      " · ".join(terms), " · ".join(specs + limits)])
        scale = f' Scale or history · {esc(v["scale"])}.' if v["scale"] else ""
        track = esc(v["work"])
        signals = []
        for r in facts:
            if r["field"] in ("scope exclusion", "registrar"):
                signals.append(link(r["url"], r["claim"]))
            elif r["field"] == "Google rating":
                signals.append(link(r["url"], r["claim"]))
            elif r["field"] == "AI answer":
                signals.append(esc(r["claim"]) + " (" + link("#ai-scan", "our scan") + ")")
            elif r["field"] == "ChatGPT web search":
                signals.append("ChatGPT web search surfaced " + link(r["url"], r["quote"]) +
                               " for “" + esc(r["claim"]) + "”")
        context = f'<p>{" · ".join(signals)}.</p>' if signals else ""
        scope = f'<p>Certificate expiry · {" · ".join(citations)}. Check renewal before release.</p>' if docs else ""
        noshot = f' data-noshot="{esc(v["noshot"])}"' if v.get("noshot") else ""
        entries.append(f"""<section class="entry" id="pick-{pos}"{noshot}><h3>{pos}. {name} · {esc(v['city'])}</h3>
        <p><strong>Best for {fit}.</strong> {name} lists {terms[0]} and {terms[1]}. Other capabilities include {" and ".join(specs)}.{scale} Work cited · {track}.</p>
        <p><strong>{score}/100.</strong> Process {row['process']}/20 · capacity {row['capacity']}/15 · work {row['proof']}/15 · certifications {row['certifications']}/20 · reputation {row['reputation']}/10 · AI visibility {row['ai_visibility']}/5. Raw score {row['raw_85']}/85.</p>
        {scope}{context}
        {("<p>"+esc(v["detail"])+"</p>") if v.get("detail") else ""}
        <p><strong>What it lacks</strong> · The reviewed pages lack {esc(v["lack"])}.</p>
        <p><strong>Before you order.</strong> {esc(v['request'])}</p>
        <p class="notes">{link(row['source_url'],v["name"] + " supplier information")} checked {DAY}.</p>""")
        for shot in v["images"]:
            caption = esc(shot["caption"])
            if not any(r["field"] == "illustration" and r["url"] == shot["source"]
                       and r["claim"] == shot["caption"] and r["checked"] == DATE for r in facts):
                raise ValueError(f"Missing image source for {name}")
            entries.append(f"""<figure class="shot" data-kind="{shot['kind']}"><img width="{shot['width']}" height="{shot['height']}" src="/ledger-assets/{shot['file']}" alt="{caption}">
            <figcaption>{caption}. {link(shot['source'],v['name']+chr(39)+'s own page')}, captured {DAY}.</figcaption></figure>""")
        entries.append("</section>")
        chunks[v["name"]] = "".join(entries[start:])
        refs = {}
        for fact in facts:
            label = fact["field"] if fact["field"] != "Maps location" else "Maps location, "+fact["checked"]
            refs.setdefault(fact["url"], []).append(label)
        sources.append(f'<li>{name}, {DAY} · '+ " · ".join(link(k,", ".join(dict.fromkeys(l))) for k,l in refs.items())+"</li>")
        items.append(dict({"@type":"ListItem"},position=pos,name=v["name"],url=url+f"#pick-{pos}"))
        products.append(dict(name=v["name"],fact_file=v["fact_file"],access="Public manufacturer technical and facility pages",
                             has=[dict(feature=t,evidence=u) for t,u in list(zip(v["features"],v["links"])) + v["specs"]],
                             lacks=[dict(feature=v["lack"],evidence=row["source_url"])]))
    feature_study = dict(checked=DATE,products=products,ours_unique=[])
    for t in vendors[0]["features"]:
        other = next(x for x in vendors[1:] if t.lower() not in [s.lower() for s in x["features"]])
        feature_study["ours_unique"].append(dict(feature=t,term=t,vs_gap=f"{other['name']} leads with {' and '.join(other['features'])} on its page ({DAY}); ask both how they run {t} for your part."))
    rank = {v["name"]: i for i, v in enumerate(vendors)}
    scan = json.loads((folder / "signals.json").read_text()) if (folder / "signals.json").exists() else None
    if scan:
        assert scan["checked"] == DATE, "signals.json must be dated with the batch"
        rows = [[esc(x["name"]), "Named" if x["chatgpt"] else "Not named", "Named" if x["ai_mode"] else "Not named",
                 (f'{x["rating"]} from {x["reviews"]} review' + ('' if x["reviews"] == 1 else 's') if x["rating"] is not None
                 else ("A Google listing with no reviews" if x.get("maps_url") else "No Google Maps listing linked to its website"))]
                for x in sorted(scan["suppliers"], key=lambda x: rank.get(x["name"], 99)) if x["name"] in rank]
        scan_note = 'The results are under <a href="#ai-scan">AI answers and Google reviews</a>.'
        gpt_names = [x["name"] for x in sorted(scan["suppliers"], key=lambda x: rank.get(x["name"], 99)) if x["chatgpt"] and x["name"] in rank]
        aim_names = [x["name"] for x in sorted(scan["suppliers"], key=lambda x: rank.get(x["name"], 99)) if x["ai_mode"] and x["name"] in rank]
        said = lambda l: (", ".join(map(esc, l[:-1])) + " and " + esc(l[-1]) if len(l) > 1 else esc(l[0])) if l else "none of them"
        scan_html = (f'<p>Of the {len(vendors)} suppliers ranked here, ChatGPT named {said(gpt_names)}, and Google AI Mode named {said(aim_names)} on {DAY}, when we asked “{esc(scan["question"])}” from the US.</p>'
                     + '<p>We also looked up each ranked supplier on Google Maps and matched the listing to its website.</p>'
                     + table(["Supplier", "ChatGPT", "Google AI Mode", "Google rating"], rows, caption=f"AI answers and Google ratings, {DAY}")
                     + '<p>AI answers change from day to day, so treat this as one dated reading, not a ranking of its own. '
                     + 'This scoring scan and the five-engine test on this page asked the same question in separate runs on the same day, and they named different shops, which shows how much the answers move. Only this scan feeds the AI visibility points.</p>')
    else:
        scan_note, scan_html = "We did not run that check for this list, so no supplier earns these points.", ""
    if all(v.get("honest") for v in vendors):
        hrows = [[link(f"#pick-{i}", v["name"]), row["score_100"]] + [esc(x) for x in v["honest"]]
                 for i, (v, row) in enumerate(zip(vendors, candidates), 1)]
        top_table = ('<h2 id="honest">Who each shop suits, and what it does and does not show</h2>'
                     + table(["Shop", "Score /100", "Who it's for", "Who it's not for", "What's good", "What's not good", "How it quotes"], hrows, "picks honest",
                             f"Who each {data['process']} shop suits, checked {DAY}"))
    else:
        top_table = table(["Supplier","Best for","Score","Certificates or claims","Machines or process","Other capabilities and limits"],picks,"picks")
    method = f"""<p>{first} leads on documented evidence for {esc(vendors[0]['fit'])}. We reviewed {size} candidates on {DAY}. No paid placement. We break ties by the fit between the published process and the buyer’s job. Review interval is 90 days.</p>
    <p>We required local production and four dated capabilities. A company may divide these operations across plants. Ask which address will appear on your inspection report.</p>
    <ul><li><strong>Certifications, 20 points.</strong> We give 10 per distinct in-date issuer document linked here, up to 20. A combined certificate counts once. We read supplier-hosted copies. A registrar match is identified separately where available. A standards mention or ITAR statement alone earns zero. Check the site address and covered operations before sending controlled work.</li>
    <li><strong>Process and equipment, 20.</strong> Machine specifications, inspection and finishing add weight to named processes.</li>
    <li><strong>Capacity, 15.</strong> Floor area, staff and shifts offer better evidence than company age alone.</li>
    <li><strong>Proof of work, 15.</strong> Industries, part photographs and case histories count here.</li>
    <li><strong>Buyer reputation, 10.</strong> The Google rating on the supplier's own Maps listing, matched by its website. 4.5 or higher from 20+ reviews earns 10, 4.0+ from 10+ earns 7, 3.5+ from 5+ earns 4, anything thinner earns 0. Anyone can post a review, so check recent references for work like yours.</li>
    <li><strong>AI visibility, 5.</strong> We asked ChatGPT and Google AI Mode the buyer's question on {DAY}. Named by both earns 5, by one earns 3. {scan_note}</li>
    <li><strong>Responsiveness, 15.</strong> Not tested. No suppliers were contacted.</li></ul>
    <p>We scale the remaining 85 points to 100. For {first}, {scores[0]} ÷ 85 × 100 gives {candidates[0]['score_100']}. Zero means we found no qualifying evidence.</p>
    <p>{esc(data['interpretation'])}</p>"""
    excluded = "".join(f'<li>{link(x["source_url"], x["supplier"])}: {esc(x["reason"])}</li>' for x in candidates[len(vendors):])
    others = (f'<p>{esc(data["others"])}</p><ul>{excluded}</ul>')
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in data["faq"])
    if data.get("groups"):  # situation groups (page-types section 11): entries keep their rank number
        placed = [n for _, ns in data["groups"] for n in ns]
        assert sorted(placed) == sorted(chunks), "every pick sits in exactly one group"
        feat_html = "".join(f'<h2 class="group">{esc(h)}</h2>' + "".join(chunks[n] for n in ns) for h, ns in data["groups"])
    else:
        feat_html = "".join(entries)
    cluster_html = ('<p class="notes">Related lists: ' + " · ".join(link(u, t) for t, u in data["cluster"]) + "</p>") if data.get("cluster") else ""
    if data.get("vet"):
        vi, vs, vf = data["vet"]
        vet_html = section("vet", f"How do you vet a shop before the first order?",
                           f'<p>{esc(vi.format(pick=first, alt=second))}</p><ol>' + "".join(f"<li>{esc(x)}</li>" for x in vs) + "</ol>"
                           + "<p><strong>Red flags</strong></p><ul>" + "".join(f"<li>{esc(x)}</li>" for x in vf) + "</ul>")
    else:
        vet_html = ""
    diag_html = ("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in data["diagnostic"]) + "</ul>") if data.get("diagnostic") else ""
    body = f"""<nav>{link("/","Supplier Ledger")} / {place}</nav>
    <main><h1>{esc(title)}</h1>
    <div class="byline"><img src="/ledger-assets/nitin.jpg" alt="Nitin Mahajan" width="72" height="72"><span>{link(PROFILE,"Nitin Mahajan")}, author at Supplier Ledger. Nitin has 20 years of B2B sourcing and negotiation experience across 18 markets. He was a partner at McKinsey in Singapore.<br>
    Draft dated <time datetime="{DATE}">{DAY}</time> · Last updated <time datetime="{DATE}">{DAY}</time> · 13 min read</span></div>
    <p id="tldr"><strong>TL;DR</strong> {tldr}</p>
    <div id="takeaways"><strong>Key takeaways</strong><ul>{''.join('<li>'+esc(t)+'</li>' for t in data['takeaways'])}</ul></div>
    <p class="notes"><a href="#method">How we ranked {size} candidates</a> · Checked {DAY} · Responsiveness was not tested. Scores use 85 available points scaled to 100. No paid placement.</p>
    <p class="notes">Tolerances and lead times appear only where a supplier publishes them. Request a job price and ship date for your lot size. Certificates show as claims unless we found the issuer's document with an expiry date. {esc(data["buyer_note"])}</p>
    {top_table}
    {section("method","How did we rank these suppliers?",method,True)}
    {cluster_html}
    {section("features","Which supplier fits the work?",f'<p>{first} and {second} address different buying needs. Compare the last operation each can deliver.</p>'+feat_html,True)}
    {section("others","Also checked",others)}
    {section("ai-scan","What did AI answers and Google reviews show?",scan_html) if scan_html else ""}
    {section("cost","What does the order cost at two volumes?",example(data["example"],first,second)+f'<p>{esc(data["cost_note"])}</p>')}
    {vet_html}
    <section id="verdict"><h2>How should you choose in {place}?</h2><p>{esc(data["scenario"][0])}</p>{diag_html}<p>{esc(data["scenario"][1])}</p></section>
    {section("rfq-guide",data["guide_title"],f'<p>Send {first}, {second} and every other supplier on this list the same pack, so the quotes compare like for like.</p>'+''.join('<p>'+esc(para)+'</p>' for para in data["guide"]))}
    <section id="faq"><h2>Frequently asked questions</h2>{faq}</section>
    <section id="sources"><h2>Sources checked {DAY}</h2><p>Each link identifies the source of a capability, review or certificate. Location records carry their own dates.</p><ol>{''.join(sources)}</ol></section>
    <p>{link('#tldr','Return to the supplier comparison for '+place)}</p>
    <p>{link('/methodology/', 'Directory methodology')} · {link('/data/', 'Download supplier data')} · {link('/about/', 'About Supplier Ledger')}</p></main>"""
    org = {"@type":"Organization","name":"Supplier Ledger","url":HOST+"/"}
    person = {"@type":"Person","name":"Nitin Mahajan","jobTitle":"Author","url":PROFILE,"sameAs":[PROFILE],"image":HOST+"/ledger-assets/nitin.jpg"}
    schema = {"@context":"https://schema.org","@graph":[org,person,
        {"@type":"Article","headline":title,"url":url,"author":person,"publisher":org,"dateModified":DATE,"datePublished":DATE},
        {"@type":"ItemList","itemListElement":items},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in data["faq"]]},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Supplier Ledger","item":HOST+"/"},{"@type":"ListItem","position":2,"name":title,"item":url}]}]}
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>{esc(title)}</title><link rel="canonical" href="{url}"><meta name="description" content="{esc(summary)}">
    <meta name="page-standard" content="v1"><meta name="page-type" content="listicle"><meta name="ai-check" content="unscored">
    <meta name="page-subtype" content="supplier-list"><meta name="todo" content="add founder quote when available">
    <meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(summary)}"><meta property="og:image" content="{HOST}/og.png"><meta name="twitter:card" content="summary_large_image">
    <script type="application/json" id="serp-study">{json.dumps(data["serp"])}</script>
    <script type="application/json" id="feature-study">{json.dumps(feature_study)}</script>
    <script type="application/ld+json">{json.dumps(schema)}</script><style>{CSS}</style></head><body>{body}</body></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    out = parser.parse_args().out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    assets = out / "ledger-assets"
    assets.mkdir()
    used = {"nitin.jpg"}
    shutil.copy2(ROOT / "assets" / "nitin.jpg", assets)
    for source in sorted(ROOT.glob("*/page.json")):
        dest = out / source.parent.name
        for vendor in json.loads(source.read_text())["suppliers"]:
            for shot in vendor["images"]:
                filename = shot["file"]
                if filename in used:
                    raise ValueError(f"Reused image: {filename}")
                used.add(filename)
                shutil.copy2(ROOT / "assets" / filename, assets)
        dest.mkdir()
        (dest / "index.html").write_text(render(source.parent), encoding="utf-8")
