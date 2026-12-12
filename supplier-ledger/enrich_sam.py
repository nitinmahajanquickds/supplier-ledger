"""Federal registration data from SAM.gov's public entity extract.

Reads the pipe-delimited SAM_PUBLIC_MONTHLY_V2_<date>.dat file (public, published under FOIA by GSA at
https://sam.gov/data-services/Entity%20Registration/Public%20V2?privacy=Public, no key or account needed)
and matches it to companies already listed in data/companies.json.

A match needs all of: the website domain in SAM.gov equals the company's own domain, the SAM.gov physical
state is one of the company's listed states, and either the legal or DBA name is a near-exact match for the
company name or the SAM.gov city equals one of its listed cities. Anything looser is dropped.

Writes data/sam.json keyed by domain. Each record carries the extract file name, its source URL and the
date it was checked.

Usage: python supplier-ledger/enrich_sam.py /path/to/SAM_PUBLIC_MONTHLY_V2_YYYYMMDD.dat
"""
import datetime as dt, json, os, re, sys

DATA = os.path.join(os.path.dirname(__file__), "data")
TODAY = dt.date.today().isoformat()
SOURCE = "https://sam.gov/data-services/Entity%20Registration/Public%20V2?privacy=Public"

# column positions in the public V2 extract (0-based)
UEI, CAGE, STATUS, INITIAL, EXPIRES, UPDATED = 0, 3, 5, 7, 8, 9
LEGAL, DBA, CITY, STATE, URL, BUS_TYPES, PRIMARY_NAICS, NAICS = 11, 12, 17, 18, 26, 31, 32, 34

# socio-economic self-certifications shown on profiles (SAM.gov business type codes)
FLAGS = {"A2": "Woman-owned business", "8W": "Woman-owned small business", "A5": "Veteran-owned business",
         "QF": "Service-disabled veteran-owned business", "23": "Minority-owned business",
         "27": "Self-certified small disadvantaged business"}

SUFFIX = re.compile(r"\b(inc|incorporated|llc|l l c|ltd|limited|co|corp|corporation|company|the|lp|llp|pc|plc)\b")


def norm_name(s):
    s = (s or "").lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", SUFFIX.sub(" ", s)).strip()


def norm_domain(u):
    u = (u or "").strip().lower()
    u = re.sub(r"^[a-z]+://", "", u)
    u = u.split("/")[0].split("?")[0].split(":")[0]
    return u[4:] if u.startswith("www.") else u


def name_match(a, b):
    a, b = norm_name(a), norm_name(b)
    if not a or not b:
        return False
    if a == b:
        return True
    short, long_ = sorted((a, b), key=len)
    return len(short) >= 6 and (long_.startswith(short + " ") or long_.endswith(" " + short))


def ymd(s):
    return f"{s[:4]}-{s[4:6]}-{s[6:8]}" if s and len(s) == 8 else None


def main(path):
    comps = json.load(open(os.path.join(DATA, "companies.json")))
    by_domain = {c["domain"].lower(): c for c in comps}
    extract = os.path.basename(path)
    matches, candidates = {}, 0
    with open(path, encoding="latin-1") as fh:
        for line in fh:
            r = line.rstrip("\n").split("|")
            if len(r) < 35 or r[0].startswith("BOF") or r[0].startswith("EOF"):
                continue
            d = norm_domain(r[URL])
            c = by_domain.get(d)
            if not c:
                continue
            candidates += 1
            states = {l["state"] for l in c["locations"]}
            cities = {(l["city"] or "").lower() for l in c["locations"]}
            if r[STATE] not in states:
                continue
            nm = name_match(r[LEGAL], c["name"]) or name_match(r[DBA], c["name"])
            city = r[CITY].lower() in cities
            if not (nm or city):
                continue
            naics = []
            for x in filter(None, r[NAICS].split("~")):
                code, flag = x[:6], x[6:7]
                naics.append({"code": code, "small": flag == "Y"})
            prim = next((n for n in naics if n["code"] == r[PRIMARY_NAICS]), None)
            rec = {"uei": r[UEI], "cage": r[CAGE] or None, "legal_name": r[LEGAL].strip(), "dba": r[DBA].strip() or None,
                   "city": r[CITY].title(), "state": r[STATE],
                   "status": "Active" if r[STATUS] == "A" else "Expired" if r[STATUS] == "E" else r[STATUS],
                   "registered": ymd(r[INITIAL]), "expires": ymd(r[EXPIRES]), "updated": ymd(r[UPDATED]),
                   "primary_naics": r[PRIMARY_NAICS] or None, "naics": [n["code"] for n in naics],
                   "small_business_primary": prim["small"] if prim else None,
                   "flags": [FLAGS[t] for t in r[BUS_TYPES].split("~") if t in FLAGS],
                   "match": "domain+state+" + ("name" if nm else "city"),
                   "source": SOURCE, "source_file": extract, "checked": TODAY}
            prev = matches.get(c["domain"])
            # several registrations on one domain: keep the active one, then the most recently updated
            if prev is None or (rec["status"] == "Active", rec["updated"] or "") > (prev["status"] == "Active", prev["updated"] or ""):
                matches[c["domain"]] = rec
    out = os.path.join(DATA, "sam.json")
    json.dump(dict(sorted(matches.items())), open(out, "w"), indent=1)
    prof = {c["domain"] for c in comps if c["profile"]}
    stats = {"checked": TODAY, "extract": extract, "domain_candidates": candidates, "matched": len(matches),
             "matched_profiles": len(prof & set(matches)), "active": sum(m["status"] == "Active" for m in matches.values()),
             "with_cage": sum(bool(m["cage"]) for m in matches.values())}
    json.dump(stats, open(os.path.join(DATA, "enrich-sam-stats.json"), "w"), indent=1)
    print(json.dumps(stats))


if __name__ == "__main__":
    main(sys.argv[1])
