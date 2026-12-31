"""Dated reputation and AI-visibility scan for one Supplier Ledger list.

Usage: python3 scan_signals.py <batch folder> <slug> "<question>" "<maps location_name>" '<json [[name, domain, city], ...]>'

Writes <batch>/<slug>/signals.json. Scoring (supplier-list-method.md):
- Buyer reputation (10): Google rating on the supplier's own Maps listing, matched by website domain.
  4.5+ with 20+ reviews = 10; 4.0+ with 10+ reviews = 7; 3.5+ with 5+ reviews = 4; else 0. No listing found = 0.
- AI visibility (5): named in the ChatGPT answer and in Google AI Mode for the list question = 5; in one = 3; neither = 0.
Needs DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD. Cost is a few US cents per list.
"""
import base64
import datetime
import json
import os
import re
import sys
import urllib.request


def d4s(path, body):
    auth = base64.b64encode(f"{os.environ['DATAFORSEO_LOGIN']}:{os.environ['DATAFORSEO_PASSWORD']}".encode()).decode()
    req = urllib.request.Request("https://api.dataforseo.com/v3/" + path, data=json.dumps([body]).encode(),
                                 headers={"Authorization": f"Basic {auth}", "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    task = (d.get("tasks") or [{}])[0]
    if task.get("status_code") != 20000:
        raise RuntimeError(f"{path}: {task.get('status_message')}")
    return (task.get("result") or [None])[0] or {}, float(task.get("cost") or 0)


def root(u):
    u = re.sub(r"^https?://", "", (u or "").lower()).split("/")[0]
    return u[4:] if u.startswith("www.") else u


def key(name):
    s = re.sub(r"\(.*?\)", " ", name.lower())
    s = re.sub(r"\b(inc|llc|co|corp|ltd|s\.?a\.? de c\.?v\.?|de|mexico|méxico|the)\b", " ", s)
    return [w for w in re.findall(r"[a-z0-9áéíóú]+", s) if len(w) > 2]


def named(text, name, domain):
    """Named = the supplier's website appears in the answer, or its full name (minus legal suffixes) as a phrase."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text or "").lower()  # image alt text is not a recommendation (agy 31 Dec)
    if domain.split("/")[0].lower() in t:
        return True
    flat = " " + " ".join(re.findall(r"[a-z0-9áéíóú]+", t)) + " "
    phrase = " ".join(re.findall(r"[a-z0-9áéíóú]+", re.sub(r"\(.*?\)", " ", name.lower())))
    phrase = re.sub(r"\b(inc|llc|corp|ltd|de mexico|mexico|méxico)\b", " ", phrase)
    phrase = " ".join(phrase.split())
    return len(phrase) > 3 and f" {phrase} " in flat


def rep_points(rating, votes):
    if rating is None:
        return 0
    if rating >= 4.5 and votes >= 20:
        return 10
    if rating >= 4.0 and votes >= 10:
        return 7
    if rating >= 3.5 and votes >= 5:
        return 4
    return 0


def main():
    batch, slug, question, loc, sup = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5])
    today = datetime.date.today().isoformat()
    cost = 0.0
    path = os.path.join(batch, slug, "signals.json")
    old = json.load(open(path)) if os.path.exists(path) else None
    if old and old["checked"] == today and "--maps-only" in sys.argv:
        gpt, aim = old["chatgpt_answer"], old["ai_mode_answer"]
    else:
        gpt, aim, cost = ai_answers(question)
    out = []
    for name, domain, city in sup:
        out.append(lookup(name, domain, city, loc, gpt, aim))
        cost += out[-1].pop("cost")
    res = dict(checked=today, question=question, maps_location=loc, cost_usd=round(cost, 4),
               chatgpt_answer=gpt, ai_mode_answer=aim, suppliers=out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    for s in out:
        print(f"{s['name'][:34]:34} rating={s['rating']} ({s['reviews']}) rep={s['reputation']} gpt={s['chatgpt']} aim={s['ai_mode']} ai={s['ai_visibility']} {s['maps_url']}")
    print("cost", round(cost, 4))


def ai_answers(question):
    cost = 0.0
    r, c = d4s("ai_optimization/chat_gpt/llm_scraper/live/advanced", {"keyword": question, "location_code": 2840, "language_code": "en"})
    cost += c
    gpt = r.get("markdown") or "".join(i.get("markdown") or "" for i in r.get("items") or [])
    r, c = d4s("serp/google/ai_mode/live/advanced", {"keyword": question, "location_code": 2840, "language_code": "en"})
    cost += c
    aim = "\n".join(i.get("markdown") or "" for i in r.get("items") or [])
    return gpt, aim, cost


def lookup(name, domain, city, loc, gpt, aim):
    r, cost = d4s("serp/google/maps/live/advanced", {"keyword": f"{name} {city}", "location_name": loc, "language_code": "en", "depth": 10})
    hit = None
    for it in r.get("items") or []:
        if it.get("type") == "maps_search" and root(it.get("domain") or it.get("url")).endswith(domain.split("/")[0]):
            hit = it
            break
    rt = (hit or {}).get("rating") or {}
    rating, votes = rt.get("value"), rt.get("votes_count") or 0
    cid = (hit or {}).get("cid")
    in_gpt, in_aim = named(gpt, name, domain), named(aim, name, domain)
    return dict(name=name, domain=domain, maps_title=(hit or {}).get("title"),
                maps_url=f"https://www.google.com/maps?cid={cid}" if cid else None,
                rating=rating, reviews=votes, reputation=rep_points(rating, votes),
                chatgpt=in_gpt, ai_mode=in_aim, ai_visibility=5 if in_gpt and in_aim else 3 if in_gpt or in_aim else 0, cost=cost)


if __name__ == "__main__":
    main()
