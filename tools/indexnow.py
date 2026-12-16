#!/usr/bin/env python3
"""Tell Bing (and through IndexNow also Yandex, Seznam, Naver and Yep) about new or
changed pages. Bing's index also feeds ChatGPT Search, Microsoft Copilot and
DuckDuckGo, so this is the fastest way to get new pages into those answers.

    python3 tools/indexnow.py --all              # every URL in sitemap.xml, plus moved pages
    python3 tools/indexnow.py --since <commit>   # only pages changed since <commit>

Runs automatically from .github/workflows/indexnow.yml after every push to main.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

HOST = "www.ecosmetix.in"
SITE = f"https://{HOST}/"
KEY = "13936ad0a878465ba000ebd6dca60166"  # key file lives at /<KEY>.txt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sitemap_urls():
    return re.findall(r"<loc>(.*?)</loc>", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())


def moved_urls():
    """Old-site addresses that now redirect. Announcing them makes Yandex and Bing
    re-crawl them and drop the old pages."""
    out = []
    for d in sorted(os.listdir(ROOT)):
        f = os.path.join(ROOT, d, "index.html")
        if os.path.exists(f) and "<title>Moved" in open(f, encoding="utf-8").read(400):
            out.append(SITE + d + "/")
    return out


def changed_urls(since):
    files = subprocess.run(["git", "diff", "--name-only", since, "HEAD"], cwd=ROOT,
                           capture_output=True, text=True, check=True).stdout.split()
    if any(f.startswith(".github/workflows/indexnow") for f in files):
        return None  # first run after setup: submit everything
    known = set(sitemap_urls()) | set(moved_urls())
    urls = []
    for f in files:
        if not f.endswith("index.html"):
            continue
        path = f[: -len("index.html")]
        u = SITE + path
        if u in known:
            urls.append(u)
    return urls


def submit(urls):
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}{KEY}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls)} URL(s)")
    except urllib.error.HTTPError as e:
        print(f"IndexNow: HTTP {e.code} {e.read()[:300]!r}")
        if e.code not in (200, 202):
            sys.exit(1)


def main():
    args = sys.argv[1:]
    urls = None
    if args[:1] == ["--since"] and len(args) > 1 and not set(args[1]) <= {"0"}:
        try:
            urls = changed_urls(args[1])
        except subprocess.CalledProcessError:
            urls = None  # commit not available: fall back to everything
    if urls is None:
        urls = sitemap_urls() + moved_urls()
    if not urls:
        print("No page changes to submit.")
        return
    for u in urls:
        print("  ", u)
    for i in range(0, len(urls), 10000):
        submit(urls[i:i + 10000])


if __name__ == "__main__":
    main()
