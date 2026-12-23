"""Tell IndexNow engines (Bing, Yandex, Seznam, Naver) about Supplier Ledger pages.

Run after a deploy, once the live site serves /<INDEXNOW_KEY>.txt:
    python3 supplier-ledger/indexnow_ping.py              # every URL in the live sitemap
    python3 supplier-ledger/indexnow_ping.py --dry-run    # print what would be sent
It reads the live sitemap, so it only sends pages that are actually published.
"""
import argparse
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    ua = {"User-Agent": "supplier-ledger-indexnow/1.0"}
    key_url = f"{C.SITE_URL}/{C.INDEXNOW_KEY}.txt"
    live_key = urllib.request.urlopen(urllib.request.Request(key_url, headers=ua), timeout=30).read().decode().strip()
    if live_key != C.INDEXNOW_KEY:
        sys.exit(f"key file at {key_url} does not match; deploy first")
    xml = urllib.request.urlopen(urllib.request.Request(C.SITE_URL + "/sitemap.xml", headers=ua), timeout=60).read().decode()
    urls = re.findall(r"<loc>\s*([^<\s]+)", xml)
    print(f"{len(urls)} urls in sitemap")
    if a.dry_run:
        print("\n".join(urls[:10]))
        return
    host = C.SITE_URL.split("//", 1)[1].strip("/")
    for i in range(0, len(urls), 10000):
        body = json.dumps({"host": host, "key": C.INDEXNOW_KEY, "keyLocation": key_url, "urlList": urls[i:i + 10000]}).encode()
        r = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                   headers={"Content-Type": "application/json; charset=utf-8"}), timeout=60)
        print(f"sent {len(urls[i:i + 10000])}: HTTP {r.status}")


if __name__ == "__main__":
    main()
