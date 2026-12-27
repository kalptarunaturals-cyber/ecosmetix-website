# Publishing to www.ecosmetix.in (GitHub Pages)

This repository is a copy of the live ecosmetix.in site, served by GitHub Pages from
the `main` branch. Every push to `main` goes live in about 1–2 minutes once the domain
points to GitHub. Until the GoDaddy DNS is switched, the live site is still the GoDaddy copy.

## Publishing a blog post
1. Write the spec JSON at `tools/specs/<date>-<slug>.json` (fields are listed at the top of `tools/blog_tool.py`).
2. Check it: `python3 tools/blog_tool.py check tools/specs/<date>-<slug>.json`
3. Preview: `python3 tools/blog_tool.py preview tools/specs/<date>-<slug>.json preview.html`
   (absolute links to https://www.ecosmetix.in so it renders standalone; do not commit it).
4. Build in place: `python3 tools/blog_tool.py build tools/specs/<date>-<slug>.json`
   This writes `blog/<slug>/index.html`, adds the card to the top of `blog/index.html` and adds the URL to `sitemap.xml`.
5. Commit ("Publish blog: <title>") and push to `main`.

## Automatic flow: two posts a week, Tuesday and Friday (Claude scheduled tasks, no PC needed)
Pace changed from daily on 15 Dec 2026: Google's spam policy covers pages produced at scale, so fewer, better posts.
Every post needs something other sites do not have: Ecosmetix test data, trial results, plant practice or photos
already on the site or supplied by the owner. Never invent it.
**No approval needed (owner, 16 Dec 2026): posts publish automatically.** `check` and `originality` must both pass first.
1. ~9:15 AM IST, Tue and Fri: the writing task researches a topic (tools/blog-plan.md), writes `drafts/<YYYY-MM-DD>/spec.json`
   on the `drafts` branch (not public), sets `"auto_publish": true` in `state.json` and emails a copy from
   kalptarunaturals@gmail.com (Gmail connector) to info@ecosmetix.in, subject
   "[Publishing at 1 PM] Ecosmetix blog: <title> [EBX <date>]".
2. ~11:40 AM: the check task applies any changes the owner replied with. A STOP reply sets `"hold": true`.
3. ~1 PM (retries 3 PM and 6 PM): unless on hold, the publish task builds the post with tools/blog_tool.py, pushes to
   main (live in ~2 min) and replies "Published" with the link.
(tools/blog_pipeline.py is an unused alternative that sends from info@ecosmetix.in via GitHub Actions; it needs a
Google app password as the MAIL_APP_PASSWORD secret and its workflow is not installed.)

## Rules for every post
- As long as the question needs and no longer (tool limits: 700–2,600 words); never pad. At least 4 H2s, primary keyword in
  seo_title (≤60 chars, keyword first), H1, slug, first 100 words, two H2s, and the 140–158 char meta description.
- At least 2 charts/diagrams/tables drawn by us (inline SVG or HTML tables). No images copied from other websites.
- 6–8 FAQs, 3–6 credible sources, at least 3 internal links (service pages, /product-brief/, other posts).
- Never name competitors (BO International, Maxnova, Dermat India) or brands we must not show
  (Cureskin, Curehair, Nature4Nature, Leafon). Clients that may be named: Numour, Just Herbs.
- Never invent numbers, studies or results. Use only site facts, cited sources or keyword-tool data.
- Original writing only (no repetition, no plagiarism). `check` and `build` refuse a post that reuses the slug,
  title or primary keyword of any published post or draft, shares more than 3% of its 8-word phrases with one,
  or has an identical run of 16+ words. Before emailing a draft, also run
  `python3 tools/blog_tool.py originality <spec> [folder of saved research pages]` and search each printed
  sentence on Google in quotes; any exact match on another site must be rewritten in our own words. Quote a
  law or standard only inside quotation marks with the source cited.

## Forms
The brief, brochure, contact and sample-status forms post to PHP files under `/api/` that run on GoDaddy
hosting. GitHub Pages cannot run PHP, so these need a new home before the DNS switch.

## Domain
The site's canonical host is `www.ecosmetix.in`. When switching, add a `CNAME` file containing
`www.ecosmetix.in`, never add a `.nojekyll` file (`_config.yml` keeps `tools/` off the public site, and `.nojekyll` would switch that off), and change only the website DNS records at GoDaddy (never MX or email records).

## Search and AI indexing (automatic)
`.github/workflows/indexnow.yml` runs on every push to `main`: it rebuilds `llms.txt` from `sitemap.xml`
(`tools/build_llms.py`), waits for Pages to publish, then submits the changed pages to IndexNow
(`tools/indexnow.py`), which notifies Bing (and through it ChatGPT Search, Copilot, DuckDuckGo) plus Yandex,
Seznam, Naver and Yep. Run it manually from the Actions tab to resubmit every sitemap URL.
The IndexNow key file is `/13936ad0a878465ba000ebd6dca60166.txt`; do not delete it.
`robots.txt` explicitly allows search and AI crawlers (Googlebot, Bingbot, OAI-SearchBot, GPTBot,
PerplexityBot, ClaudeBot, Google-Extended, Applebot and others).

## Share cards (Facebook, LinkedIn, X, WhatsApp)
Every page has its own 1200x630 JPG at `/assets/img/social/<slug>.jpg`, made by `tools/social_cards.py` (needs Pillow)
and set as `og:image` / `twitter:image`. `tools/blog_tool.py build` makes it for each new post: commit
`assets/img/social/` with the post. `assets/img/og-image.jpg` and `assets/img/logo_color.png` (logo in the
Organization schema) must stay in the repo.

## MOQ (owner, 16 Dec 2026)
Our MOQ starts from 500 pieces per product; the exact minimum depends on product, pack and customisation. Use this wording; never say we do not publish an MOQ.

## Links between service pages and guides (16 Dec 2026)
Service pages carry their matching guides in the "Related" list beside the FAQ. These links were added to the built
pages, not to `tools/range_pages.py`: if you rebuild a range page with that script, put its guide links back.
Old PHP addresses (`contractmanufacturing.php/` and others) are folders holding a forwarding page; keep them.
Since 17 Dec 2026 every guide also links to its service page in its first paragraphs. Keep doing this for new posts.

## Plant facts (owner, 17 Dec 2026)
Typically 4 to 6 weeks from brief to dispatch; cosmetic manufacturing licence in Form COS-8; GMP and ISO 9001 certified.
Write "GMP", never "GMP+" (owner, 27 Dec 2026); the facts row says "GMP & ISO 9001".
COS-8 is the form, not a licence number: never print it as the number.
Lab samples cost Rs 10,000 per sample (owner, 17 Dec 2026).
