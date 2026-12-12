"""Capability depth from each company's own website.

Re-reads the pages already recorded in data/crawl/<domain>.json for companies with a profile page and
stores quoted capability details (tolerances, materials, maximum part size, lead times, order quantities)
under evidence["capability_detail"], each with the source URL and the date it was checked.
Nothing here comes from a directory: only the company's own pages.

Usage: python supplier-ledger/enrich_capability.py --workers 16 [--limit N] [--max-age-days 60]
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
import requests
import crawl as CR

DATA = os.path.join(os.path.dirname(__file__), "data")
TODAY = dt.date.today().isoformat()

NUM = r"\d*\.?\d+"
MATERIALS = ["aluminum", "stainless steel", "carbon steel", "tool steel", "alloy steel", "titanium", "brass", "bronze",
             "copper", "inconel", "hastelloy", "magnesium", "nickel", "peek", "abs", "nylon", "polycarbonate",
             "polypropylene", "polyethylene", "delrin", "acetal", "ultem", "ptfe", "teflon", "hdpe", "pvc", "tpe",
             "epdm", "silicone", "neoprene", "viton", "nitrile", "buna", "fr-4", "fr4", "rogers", "kovar", "zinc"]
MAT_RE = re.compile(r"\b(" + "|".join(re.escape(m) for m in MATERIALS) + r")\b", re.I)

FIELDS = {
    "tolerances": lambda s: re.search(r"toleranc", s, re.I) and re.search(
        r"(?:±|\+/-|\+/−|\+-)\s*" + NUM + r"|" + NUM + r"\s*(?:\"|in\b|inch|mm|microns?|µm|thou)", s, re.I),
    "materials": lambda s: re.search(r"\bmaterials?\b|\bmetals\b|\bresins?\b|\balloys\b", s, re.I)
        and len({m.lower() for m in MAT_RE.findall(s)}) >= 3,
    "max_part_size": lambda s: re.search(r"\b(?:up to|maximum|max\.?|as large as)\b", s, re.I) and re.search(
        r"\b(?:part|parts|envelope|travel|bed|table|work(?:ing)? area|swing|diameter|length|sheet size)\b", s, re.I)
        and re.search(NUM + r"\s*(?:\"|”|in\b|inch(?:es)?|ft\b|feet|foot|mm\b|meters?)", s, re.I),
    "lead_times": lambda s: re.search(r"\blead[- ]times?\b|\bturnaround\b|\bships? in\b", s, re.I)
        and re.search(r"\b(?:our|we|typical(?:ly)?|standard|average)\b", s, re.I)
        and not re.search(r"\b(?:OEM|competitors?|other shops|industry average|waiting)\b", s, re.I) and re.search(
        r"\b\d+\s*(?:-|to|–)?\s*\d*\s*(?:business\s+)?(?:days?|weeks?|hours?)\b", s, re.I),
    "order_quantities": lambda s: re.search(
        r"\bno minimums?\b|\bno minimum order|\bour minimum|\bminimum order (?:quantity|quantities|of|is|size)\b|\bMOQs?\b"
        r"|\bfrom (?:one|1|a single) (?:part|piece|unit)|\border quantities (?:from|of|as low)", s, re.I)
        and not re.search(r"\b(?:foreign|other (?:companies|suppliers|shops|manufacturers)|competitors?|oftentimes|many suppliers|often require)\b", s, re.I),
}
LABELS = {"tolerances": "Tolerances", "materials": "Materials", "max_part_size": "Maximum part size",
          "lead_times": "Lead times", "order_quantities": "Order quantities"}


def extract(pages):
    out = {}
    for url, text_blocks in pages:
        for s in CR.sentences(text_blocks):
            if len(s) > 320:
                continue
            for k, test in FIELDS.items():
                if k in out:
                    continue
                if s.rstrip().endswith("?"):
                    continue  # FAQ questions are not statements of capability
                if k == "order_quantities" and re.search(r"\bevery \d+\s*seconds?\b|bill of materials", s, re.I):
                    continue
                if test(s):
                    item = {"quote": CR.clip(s), "source": url, "checked": TODAY}
                    if k == "materials":
                        seen = []
                        for m in MAT_RE.findall(s):
                            if m.lower() not in [x.lower() for x in seen]:
                                seen.append(m)
                        item["names"] = seen
                    out[k] = item
    return out


def work(domain):
    fn = os.path.join(DATA, "crawl", domain + ".json")
    rec = json.load(open(fn))
    urls = rec.get("pages_read") or []
    sess = requests.Session()
    pages = []
    for u in urls[:5]:
        if "forgotpassword" in u or "/account" in u or "/cart" in u:
            continue
        r, _ = CR.fetch(sess, u, timeout=12)
        if r:
            _, _, _, tx = CR.page_text(r.text)
            pages.append((r.url, tx))
    return domain, len(pages), extract(pages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--max-age-days", type=int, default=60, help="skip domains enriched more recently than this")
    a = ap.parse_args()
    comps = json.load(open(os.path.join(DATA, "companies.json")))
    todo = []
    for c in comps:
        if not c.get("profile"):
            continue
        fn = os.path.join(DATA, "crawl", c["domain"] + ".json")
        if not os.path.exists(fn):
            continue
        ev = json.load(open(fn)).get("evidence", {})
        last = ev.get("capability_detail_checked")
        if last and (dt.date.today() - dt.date.fromisoformat(last)).days < a.max_age_days:
            continue
        todo.append(c["domain"])
    todo = todo[: a.limit or None]
    print(f"enriching {len(todo)} profile domains", flush=True)
    stats = {"domains": 0, "reached": 0, "with_detail": 0, **{k: 0 for k in FIELDS}}
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(work, d) for d in todo]
        for i, f in enumerate(cf.as_completed(futs), 1):
            try:
                d, n, det = f.result()
            except Exception as e:
                continue
            stats["domains"] += 1
            if not n:
                continue  # pages did not load this time; keep the record as it was
            stats["reached"] += 1
            fn = os.path.join(DATA, "crawl", d + ".json")
            rec = json.load(open(fn))
            rec["evidence"]["capability_detail"] = det
            rec["evidence"]["capability_detail_checked"] = TODAY
            json.dump(rec, open(fn, "w"), separators=(",", ":"))
            if det:
                stats["with_detail"] += 1
            for k in det:
                stats[k] += 1
            if i % 100 == 0:
                print(i, flush=True)
    print(json.dumps(stats))
    json.dump(stats, open(os.path.join(DATA, "enrich-capability-stats.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
