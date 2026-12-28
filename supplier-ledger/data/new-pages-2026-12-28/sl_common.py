"""Shared writer for the 27 Dec+ Supplier Ledger lists: page.json, candidates.csv, evidence.csv from supplier dicts."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = "2026-12-28"  # must match build_drafts.DATE


def write(slug, S, DROPS, page):
    out = ROOT / slug
    out.mkdir(exist_ok=True)
    ev, cand, sup = [], [], []
    for s in S:
        n, u = s["name"], s["url"]
        ev.append([n, "identity", n, u, D, n])
        ev.append([n, "location", s["city"], s.get("city_url", u), D, s.get("city_quote", s["city"])])
        for c, q, *lk in s["features"] + s["specs"]:
            ev.append([n, "process", c, lk[0] if lk else u, D, q])
        ev.append([n, "scale or history", s["scale"], s.get("scale_url", u), D, s["scale_quote"]])
        ev.append([n, "work reference", s["work"], s.get("work_url", u), D, s["work_quote"]])
        for st in s["standards"]:
            ev.append([n, "standard mentioned", st, s.get("std_url", u), D, s["std_quote"]])
        ev.append([n, "price review", "No comparable job price located on reviewed pages", u, D, "Review scope: " + u])
        images = []
        for im in s.get("images", []):
            src = im.get("source", u)
            ev.append([n, "illustration", im["caption"], src, D, "Photo on the supplier's own page"])
            images.append(dict(im, source=src))
        p, c, w = s["scores"]
        raw = p + c + w
        cand.append([n, s["domain"], u, D, 0, p, c, w, "not tested", 0, 0, raw, round(raw * 100 / 85, 1), "keep", s["fit"]])
        feats = s["features"]
        sup.append(dict(name=n, city=s["city"], fit=s["fit"], request=s["request"],
                        features=[f[0] for f in feats], links=[(f[2] if len(f) > 2 else u) for f in feats],
                        scale=s["scale"], work=s["work"], standards=s["standards"],
                        tolerance=s.get("tolerance", ""), lead="", images=images,
                        fact_file=f"knowledge/competitors/sl-{s['domain'].split('.')[0]}.md", lack=s["lack"],
                        specs=[[x[0], x[2] if len(x) > 2 else u] for x in s["specs"]]))
    for n, dom, u, p, c, w, why in DROPS:
        raw = p + c + w
        cand.append([n, dom, u, D, 0, p, c, w, "not tested", 0, 0, raw, round(raw * 100 / 85, 1), "drop", why])
    keep = cand[:len(S)]
    assert [r[11] for r in keep] == sorted([r[11] for r in keep], reverse=True), [r[11] for r in keep]
    assert all(r[11] < keep[-1][11] for r in cand[len(S):]), "a dropped candidate outscores the last pick"
    hdr = ["supplier", "domain", "source_url", "checked", "certifications", "process", "capacity", "proof", "responsiveness",
           "reputation", "ai_visibility", "raw_85", "score_100", "decision", "reason"]
    with (out / "candidates.csv").open("w", newline="") as f:
        csv.writer(f).writerows([hdr] + cand)
    with (out / "evidence.csv").open("w", newline="") as f:
        csv.writer(f).writerows([["supplier", "field", "claim", "url", "checked", "quote"]] + ev)
    page["suppliers"] = sup
    page["url"] = f"https://suppliers.rankcitations.com/{slug}/"
    (out / "page.json").write_text(json.dumps(page, indent=1, ensure_ascii=False))
    print("wrote", out)
