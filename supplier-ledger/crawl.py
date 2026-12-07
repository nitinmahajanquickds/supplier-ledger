"""Fetch each candidate's own website and record evidence (with source URL and date).

Usage: python crawl.py [--max-age-days 60] [--workers 12]
Reads data/places.json, writes data/crawl/<domain>.json.
Only the company's own site is fetched. No directories are scraped.
"""
import argparse, concurrent.futures as cf, datetime as dt, glob, json, os, re, sys, time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(__file__))
import config as C

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CRAWL = os.path.join(DATA, "crawl")
UA = "SupplierLedgerBot/1.0 (+https://suppliers.rankcitations.com/methodology/)"
LINK_HINT = re.compile(r"capabilit|quality|certif|about|service|industr|equipment|iso|what-we-do|manufactur|machin|mold|forg|assembl|fabricat|stamp|coat|process", re.I)
TODAY = dt.date.today().isoformat()


def domain_of(url):
    try:
        d = urlparse(url if "://" in url else "http://" + url).netloc.lower()
    except Exception:
        return ""
    return d[4:] if d.startswith("www.") else d


def fetch(session, url, timeout=15):
    try:
        r = session.get(url, timeout=timeout, headers={"User-Agent": UA, "Accept": "text/html"}, allow_redirects=True)
    except Exception as e:
        return None, str(e)[:120]
    ctype = r.headers.get("content-type", "")
    if r.status_code != 200 or "html" not in ctype:
        return None, f"HTTP {r.status_code} {ctype[:30]}"
    if not r.encoding or r.encoding.lower() == "iso-8859-1":
        r.encoding = r.apparent_encoding or "utf-8"
    return r, None


BLOCK_TAGS = ["p", "li", "h1", "h2", "h3", "h4", "td", "dd", "blockquote", "div", "span", "section"]


def page_text(html):
    """Returns title, meta description, links and a list of text blocks (paragraph-level)."""
    soup = BeautifulSoup(html, "lxml")
    title = (soup.title.get_text(" ", strip=True) if soup.title else "")[:200]
    md = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    desc = (md.get("content") or "").strip()[:400] if md else ""
    links = [a.get("href") for a in soup.find_all("a", href=True)]
    for t in soup(["script", "style", "noscript", "svg", "nav", "footer", "form", "header", "button", "select"]):
        t.decompose()
    blocks, seen = [], set()
    for el in soup.find_all(BLOCK_TAGS):
        if el.name in ("div", "span", "section") and el.find(BLOCK_TAGS):
            continue  # only leaf-level containers
        t = re.sub(r"\s+", " ", el.get_text(" ", strip=True))
        if len(t) >= 25 and t not in seen:
            seen.add(t)
            blocks.append(t)
    return title, desc, links, blocks


def good_sentence(s):
    words = s.split()
    if len(words) < 6 or len(s) > 400 or s[:1] in "\"\u201c'" or re.search(r"\bI (?:recently|would|highly|have|had|was)\b", s):
        return False
    caps = sum(1 for w in words if w[:1].isupper())
    if caps / len(words) > 0.6:  # menus, headings strung together
        return False
    if re.search(r"(?:\b[A-Z][A-Za-z&]+\b\s+){8,}", s):
        return False
    return True


def sentences(blocks):
    for b in blocks:
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“])", b):
            s = s.strip()
            if good_sentence(s):
                yield s


FIRST_PERSON = re.compile(r"\b(?:we|our|us)\b", re.I)


def fix_mojibake(s):
    if re.search("[\u00c2\u00c3\u00e2][\u0080-\u00bf]", s):
        try:
            return s.encode("latin-1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return s
    return s


def clip(s, n=240):
    s = fix_mojibake(s)
    s = s.strip().lstrip("\u2014\u2013-\u2022\u00b7|:;,. ").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def analyse(pages):
    """pages: list of (url, title, desc, text). Returns evidence dict, every item sourced."""
    ev = {"categories": {}, "certifications": {}, "industries": {}, "equipment": [], "founded": None,
          "category_hits": {}, "category_in_title": []}
    for url, title, desc, text in pages:
        for slug, cat in C.CATEGORIES.items():
            if re.search(cat["evidence"], f"{title} {desc}", re.I) and slug not in ev["category_in_title"]:
                ev["category_in_title"].append(slug)
        for s in sentences(text):
            for slug, cat in C.CATEGORIES.items():
                if re.search(cat["evidence"], s, re.I):
                    ev["category_hits"][slug] = ev["category_hits"].get(slug, 0) + 1
                    cur = ev["categories"].get(slug)
                    if not cur or (not FIRST_PERSON.search(cur["quote"]) and FIRST_PERSON.search(s)):
                        ev["categories"][slug] = {"quote": clip(s), "source": url}
            for name, pat in C.CERTS.items():
                if name not in ev["certifications"] and re.search(pat, s) and not C.CERT_NEGATIVE.search(s):
                    ev["certifications"][name] = {"quote": clip(s), "source": url}
            if C.INDUSTRY_CONTEXT.search(s):
                for name, pat in C.INDUSTRIES.items():
                    if name not in ev["industries"] and re.search(pat, s, re.I):
                        ev["industries"][name] = {"quote": clip(s), "source": url}
            if len(ev["equipment"]) < 3 and re.search(C.EQUIPMENT, s, re.I):
                if not any(e["quote"] == clip(s) for e in ev["equipment"]):
                    ev["equipment"].append({"quote": clip(s), "source": url})
            if not ev["founded"]:
                m = re.search(C.FOUNDED, s, re.I)
                if m and 1850 <= int(m.group(1)) <= dt.date.today().year:
                    ev["founded"] = {"value": int(m.group(1)), "quote": clip(s), "source": url}
    return ev


def crawl_site(website, max_pages=5):
    s = requests.Session()
    home, err = fetch(s, website)
    if not home:
        # retry https/http swap
        alt = website.replace("http://", "https://") if website.startswith("http://") else website.replace("https://", "http://")
        home, err2 = fetch(s, alt)
        if not home:
            return {"website": website, "checked": TODAY, "live": False, "error": err}
    final = home.url
    base_dom = domain_of(final)
    title, desc, links, text = page_text(home.text)
    pages = [(final, title, desc, text)]
    seen = {final.rstrip("/")}
    cand = []
    for h in links:
        u = urljoin(final, h).split("#")[0]
        if domain_of(u) != base_dom or u.rstrip("/") in seen:
            continue
        if re.search(r"\.(pdf|jpe?g|png|gif|zip|docx?|xlsx?)$", u, re.I):
            continue
        path = urlparse(u).path
        if LINK_HINT.search(path):
            seen.add(u.rstrip("/"))
            cand.append(u)
    for u in cand[: max_pages - 1]:
        r, e = fetch(s, u, timeout=12)
        if r:
            t, d, _, tx = page_text(r.text)
            pages.append((r.url, t, d, tx))
        time.sleep(0.3)
    ev = analyse(pages)
    os.makedirs(os.path.join(DATA, "raw"), exist_ok=True)
    json.dump([{"url": p[0], "title": p[1], "desc": p[2], "blocks": p[3]} for p in pages],
              open(os.path.join(DATA, "raw", base_dom + ".json"), "w"))
    return {"website": website, "final_url": final, "domain": base_dom, "checked": TODAY, "live": True,
            "home_title": title, "home_description": desc, "pages_read": [p[0] for p in pages], "evidence": ev}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-age-days", type=int, default=C.STALE_DAYS)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--reanalyse", action="store_true", help="recompute evidence from data/raw without fetching")
    a = ap.parse_args()
    if a.reanalyse:
        for fn in glob.glob(os.path.join(CRAWL, "*.json")):
            res = json.load(open(fn))
            raw = os.path.join(DATA, "raw", (res.get("domain") or "") + ".json")
            if res.get("live") and os.path.exists(raw):
                pages = [(p["url"], p["title"], p["desc"], p["blocks"]) for p in json.load(open(raw))]
                res["evidence"] = analyse(pages)
                json.dump(res, open(fn, "w"), separators=(",", ":"))
        print("reanalysed")
        return
    os.makedirs(CRAWL, exist_ok=True)
    places = json.load(open(os.path.join(DATA, "places.json")))
    todo = {}
    for p in places:
        d = domain_of(p.get("website") or "")
        if not d or any(b in d for b in C.BLOCKED_DOMAINS):
            continue
        fn = os.path.join(CRAWL, d + ".json")
        if os.path.exists(fn):
            old = json.load(open(fn))
            age = (dt.date.today() - dt.date.fromisoformat(old["checked"])).days
            if age < a.max_age_days:
                continue
        todo.setdefault(d, p["website"])
    items = list(todo.items())[: a.limit or None]
    print(f"crawling {len(items)} domains", flush=True)
    done = 0
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(crawl_site, w): d for d, w in items}
        for f in cf.as_completed(futs):
            d = futs[f]
            try:
                res = f.result()
            except Exception as e:
                res = {"website": todo[d], "checked": TODAY, "live": False, "error": str(e)[:200]}
            json.dump(res, open(os.path.join(CRAWL, d + ".json"), "w"), separators=(",", ":"))
            done += 1
            if done % 50 == 0:
                print(done, flush=True)
    print("done", done)


if __name__ == "__main__":
    main()
