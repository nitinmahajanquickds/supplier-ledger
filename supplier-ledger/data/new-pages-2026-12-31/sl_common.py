"""Shared writer for the 27 Dec+ Supplier Ledger lists: page.json, candidates.csv, evidence.csv from supplier dicts."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = "2026-12-31"  # must match build_drafts.DATE


def _excerpt(text, name, domain):
    """The answer line that names the supplier, plus the line after it, as plain text."""
    words = [w for w in re.findall(r"[a-z0-9]+", name.lower()) if len(w) > 2][:2]
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+|\\|\*\*", "", text)
    lines = [l.strip(" -#") for l in re.split(r"\n+", text) if l.strip(" -#")]
    for k, line in enumerate(lines):
        low = line.lower()
        if domain.split(".")[0] in low or (words and re.search(r"\b" + re.escape(words[0]) + r"\b", low)):
            return " · ".join(lines[k:k + 2])[:240]
    return ""


def write(slug, S, DROPS, page):
    out = ROOT / slug
    out.mkdir(exist_ok=True)
    sig_path = out / "signals.json"
    sig = json.loads(sig_path.read_text()) if sig_path.exists() else None
    if sig:
        assert sig["checked"] == D, "signals.json must be dated with the batch"
    by_dom = {x["domain"]: x for x in (sig or {}).get("suppliers", [])}
    url = f"https://suppliers.rankcitations.com/{slug}/"

    def total(s):
        x = by_dom.get(s["domain"], {})
        return s.get("cert", 0) + sum(s["scores"]) + x.get("reputation", 0) + x.get("ai_visibility", 0)
    S = sorted(S, key=total, reverse=True)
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
        for f, c, q, *lk in s.get("extra", []):
            ev.append([n, f, c, lk[0] if lk else u, D, q])
        ev.append([n, "price review", "No comparable job price located on reviewed pages", u, D, "Review scope: " + u])
        x = by_dom.get(s["domain"])
        rep = ai = 0
        if x:
            rep, ai = x["reputation"], x["ai_visibility"]
            if x["rating"] is not None:
                ev.append([n, "Google rating", f"Google rating {x['rating']} from {x['reviews']} review" + ("" if x['reviews'] == 1 else "s"), x["maps_url"] or u, D,
                           f"{x['rating']} stars, {x['reviews']} review" + ("" if x['reviews'] == 1 else "s") + f" on the Google Maps listing linked to {s['domain']}"])
            if ai:
                who = " and ".join(e for e, k in (("ChatGPT", "chatgpt"), ("Google AI Mode", "ai_mode")) if x[k])
                quote = _excerpt(sig["chatgpt_answer"] if x["chatgpt"] else sig["ai_mode_answer"], n, s["domain"]) or n
                ev.append([n, "AI answer", f"Named by {who} for “{sig['question']}”", url + "#ai-scan", D, quote])
        images = []
        for im in s.get("images", []):
            src = im.get("source", u)
            ev.append([n, "illustration", im["caption"], src, D, "Photo on the supplier's own page"])
            images.append(dict(im, source=src))
        p, c, w = s["scores"]
        assert p <= 20 and c <= 15 and w <= 15, f"score above the cap for {n}"
        cert = s.get("cert", 0)
        assert cert in (0, 10, 20) and (cert == 0 or sum(e[0] == "certificate expiry" for e in s.get("extra", [])) * 10 >= cert), n
        raw = cert + p + c + w + rep + ai
        cand.append([n, s["domain"], u, D, cert, p, c, w, "not tested", rep, ai, raw, round(raw * 100 / 85, 1), "keep", s["fit"]])
        feats = s["features"]
        sup.append(dict(name=n, city=s["city"], fit=s["fit"], request=s["request"],
                        features=[f[0] for f in feats], links=[(f[2] if len(f) > 2 else u) for f in feats],
                        scale=s["scale"], work=s["work"], standards=s["standards"],
                        tolerance=s.get("tolerance", ""), lead="", images=images,
                        fact_file=f"knowledge/competitors/sl-{s['domain'].split('.')[0]}.md", lack=s["lack"],
                        specs=[[x[0], x[2] if len(x) > 2 else u] for x in s["specs"]], honest=s.get("honest"), noshot=s.get("noshot")))
    for n, dom, u, p, c, w, why in DROPS:
        x = by_dom.get(dom) or {}
        rep, ai = x.get("reputation", 0), x.get("ai_visibility", 0)  # drops carry the same scan points (agy 31 Dec)
        raw = p + c + w + rep + ai
        cand.append([n, dom, u, D, 0, p, c, w, "not tested", rep, ai, raw, round(raw * 100 / 85, 1), "drop", why])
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
