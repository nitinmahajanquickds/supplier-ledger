"""Merge Google Maps candidate data (Apify compass/crawler-google-places datasets) into data/places.json.

Usage: python fetch_places.py <datasetId> [<datasetId> ...]
Each dataset id is logged in data/sources.json with the date pulled.
Google ratings and reviews are deliberately NOT kept.
"""
import datetime as dt, json, os, sys
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
KEEP = ["title", "categoryName", "categories", "address", "street", "city", "state", "postalCode", "countryCode",
        "website", "phone", "placeId", "url", "searchString", "permanentlyClosed", "temporarilyClosed", "location"]


def pull(ds):
    out, off = [], 0
    while True:
        r = requests.get(f"https://api.apify.com/v2/datasets/{ds}/items",
                         params={"clean": "true", "limit": 1000, "offset": off, "fields": ",".join(KEEP)}, timeout=60)
        r.raise_for_status()
        rows = r.json()
        out += rows
        if len(rows) < 1000:
            return out
        off += 1000


def main(ids):
    os.makedirs(DATA, exist_ok=True)
    pf, sf = os.path.join(DATA, "places.json"), os.path.join(DATA, "sources.json")
    places = json.load(open(pf)) if os.path.exists(pf) else []
    sources = json.load(open(sf)) if os.path.exists(sf) else []
    have = {p["placeId"] for p in places}
    today = dt.date.today().isoformat()
    for ds in ids:
        rows = pull(ds)
        n = 0
        for r in rows:
            if not r.get("placeId") or r["placeId"] in have or r.get("permanentlyClosed") or r.get("countryCode") != "US":
                continue
            r["maps_checked"] = today
            r["maps_dataset"] = ds
            places.append(r)
            have.add(r["placeId"])
            n += 1
        sources.append({"dataset": ds, "actor": "compass/crawler-google-places", "pulled": today, "rows": len(rows), "new": n})
        print(ds, len(rows), "rows", n, "new")
    json.dump(places, open(pf, "w"), separators=(",", ":"))
    json.dump(sources, open(sf, "w"), indent=1)
    print("total places", len(places))


if __name__ == "__main__":
    main(sys.argv[1:])
