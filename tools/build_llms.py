#!/usr/bin/env python3
"""Rebuild llms.txt from sitemap.xml so AI assistants (ChatGPT, Perplexity, Claude,
Gemini, Copilot) get a clean map of every page. Run from the repo root:

    python3 tools/build_llms.py

The GitHub Action .github/workflows/indexnow.yml runs this on every push to main,
so new blog posts appear in llms.txt automatically.
"""
import html
import os
import re

SITE = "https://www.ecosmetix.in/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEADER = """# Ecosmetix

> Ecosmetix is an R&D-led third party cosmetic manufacturer in Ambala, Haryana, India (established 2020). It develops, manufactures, fills and packs skin care, hair care, body care, baby and kids care, lip care and sun care products for brands across India, through third party manufacturing, private label and custom formulation. Every formulation is customised to the brand's brief rather than copied from a stock formula.

Key facts: MOQ starts from 500 pieces per product (the exact minimum depends on product, pack and customisation); lab samples typically within 14 days, at Rs 10,000 per sample; typically 4 to 6 weeks from brief to dispatch; cosmetic manufacturing licence in Form COS-8; GMP and ISO 9001 certified; mixing capacity 16,000 kg/day; filling capacity 60,000 tubes/day; delivery systems include liposomal, microsponge, encapsulation and Z-Pods. Anti-dandruff shampoos are offered in Grade 1 to Grade 4 (Grade 4 is selenium-based). Ayurvedic and herbal products are made as cosmetics under Ecosmetix's cosmetic manufacturing licence. Address: Plot No. 171, Sector 2, HSIIDC Saha, Ambala, Haryana 133104. Working hours: 8:30 AM to 5:30 PM, Monday to Saturday. Contact: info@ecosmetix.in, +91 98774 04384.
"""

COMPANY = {"about", "contact", "faq", "innovations", "results", "brochure",
           "certifications", "product-brief", "product-ranges", "blog", "privacy-policy"}
SKIP = {"privacy-policy"}


def page_info(url):
    path = url.replace(SITE, "")
    f = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    if not os.path.exists(f):
        return None
    h = open(f, encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    d = re.search(r"<meta\s+name=['\"]description['\"]\s+content=(['\"])(.*?)\1", h, re.S)
    title = html.unescape(t.group(1).strip()) if t else path
    title = re.sub(r"\s*\|\s*Ecosmetix\s*$", "", title)
    desc = html.unescape(d.group(2).strip()) if d else ""
    return title, desc


def line(url):
    info = page_info(url)
    if not info:
        return None
    title, desc = info
    return f"- [{title}]({url})" + (f": {desc}" if desc else "")


def main():
    locs = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
    services, company, guides, ingredients = [], [], [], []
    for u in locs:
        slug = u.replace(SITE, "").strip("/")
        if not slug or slug in SKIP:
            continue
        if slug.startswith("blog/"):
            bucket = guides
        elif slug.startswith("ingredients"):
            bucket = ingredients
        elif slug in COMPANY:
            bucket = company
        else:
            bucket = services
        ln = line(u)
        if ln:
            bucket.append(ln)
    out = [HEADER,
           "## Manufacturing services and product categories", *services, "",
           "## Company, ranges and enquiries", *company, "",
           "## Ingredient guides (actives we formulate with)", *ingredients, "",
           "## Guides for brand founders", *guides, "",
           "## Full text",
           f"- [llms-full.txt]({SITE}llms-full.txt): the main text of every page in one file", "",
           "## Contact",
           f"- [Share a product brief]({SITE}product-brief/)",
           f"- [Contact Ecosmetix]({SITE}contact/)",
           "- Email: info@ecosmetix.in | Phone: +91 98774 04384",
           "- IndiaMART: https://www.indiamart.com/ecosmetix/",
           "- Instagram: https://www.instagram.com/ecosmetix.in/",
           "- LinkedIn: https://www.linkedin.com/company/ecosmetix/",
           "- Facebook: https://www.facebook.com/thecosmetix/",
           ""]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(out))
    full = [HEADER, ""]
    for u in locs:
        slug = u.replace(SITE, "").strip("/")
        if slug in SKIP:
            continue
        fp = os.path.join(ROOT, slug, "index.html") if slug else os.path.join(ROOT, "index.html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        if "http-equiv" in h[:3000]:
            continue
        title = html.unescape(re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", h, re.S).group(1))).strip()
        body = h[h.find("<main"):h.find("<footer")]
        body = re.sub(r"<script.*?</script>|<style.*?</style>|<nav class='crumbs'.*?</nav>", "", body, flags=re.S)
        body = re.sub(r"</(p|li|h[1-6]|tr|summary|details)>", "\n", body)
        body = re.sub(r"</t[dh]>", " | ", body)
        text = html.unescape(re.sub(r"<[^>]+>", " ", body))
        text = "\n".join(re.sub(r"[ \t]+", " ", l).strip(" |") for l in text.splitlines())
        text = re.sub(r"\n{2,}", "\n", text).strip()
        full += [f"# {title}", f"URL: {u}", "", text, "", "---", ""]
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(full))
    print(f"llms.txt: {len(services)} service pages, {len(company)} company pages, {len(guides)} guides")


if __name__ == "__main__":
    main()
