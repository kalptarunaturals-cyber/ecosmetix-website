# Ecosmetix blog plan (SEO)

Goal: rank first on Google India for third-party / private-label skin care and hair care manufacturing searches,
and turn readers into product briefs (/product-brief/) and WhatsApp enquiries.

## Semrush unit budget (owner, 1 Dec 2026: use Semrush smartly, never burn units unnecessarily)
Hard cap: 16,000 API units per month. Target: under ~6,500. Prices (units): phrase_these / phrase_this / phrase_organic
10 per row; phrase_related / phrase_questions 40 per row; phrase_kdi 50 per row; resource_organic 10 per row;
position tracking reports 100 per request or 100 per tracked keyword (tracking_position_organic on 37 keywords = 3,700).
- Per blog post: max ~150 units. One phrase_these call (primary + up to 4 secondary keywords in ONE call, volume + KD)
  and phrase_organic with display_limit 10. Do NOT call phrase_related / phrase_questions per post: take "People also ask"
  questions and secondary keywords from free WebSearch instead.
- Rankings: rely on the free weekly Semrush Position Tracking email (campaign 32173567_5895529, 37 keywords).
  Do not pull tracking_position_organic through the API. At most once a month: resource_organic for ecosmetix.in,
  database "in", display_limit 50 (max 500 units).
- Queue refill (only when tools/keyword-queue.md has fewer than 5 "todo" rows): one phrase_related call with
  display_limit 15 plus one phrase_these on the shortlist (~900 units), at most twice a month.
- Never re-run a report whose result is already saved in the repo (keyword-queue.md numbers are good for 60 days).
- Always set display_limit; never use historical (display_date) data; no competitor or backlink reports unless the owner asks.

## How each post is chosen (Semrush first)
1. Take the next "todo" keyword from tools/keyword-queue.md (Semrush data). If the Semrush connector is available,
   re-check it with ONE keyword_research → phrase_these call (database "in", columns volume + keyword_difficulty,
   primary + up to 4 secondary keywords together) and phrase_organic (display_limit 10) before writing; get secondary
   keywords and FAQ questions from free WebSearch ("People also ask"), not phrase_related / phrase_questions
   (see the unit budget above). If Semrush is not available, use the queue's numbers and say so to the approver.
2. Never repeat a topic or primary keyword already on /blog/ (check blog/index.html and tools/specs/), and never target
   a keyword that a service page owns (listed at the bottom of keyword-queue.md).
3. Rotate the clusters below so service pages get supporting posts evenly.
4. Check what currently ranks for the keyword (Semrush phrase_organic and/or WebSearch) and write something more
   complete, more specific and more useful than the top results: real process steps, tables, costs as ranges with
   sources, checklists.

## Clusters (pillar page -> supporting topics)
- Third-party manufacturing (/third-party-cosmetic-manufacturer-india/): third party manufacturing vs own plant;
  contract manufacturing agreement checklist; MOQ explained; how long manufacturing takes; quality control and stability
  testing; questions to ask a manufacturer; factory audit checklist.
- Private label (/private-label-cosmetics-manufacturer/): private label skin care in India; launching with ready formulas;
  white label vs private label; packaging and labelling; choosing a first range of 3-5 SKUs.
- Custom formulation (/custom-cosmetic-formulation/): writing a brief; formulation costs; actives and percentages;
  claims substantiation; sample rounds; delivery systems (liposomes, encapsulation).
- Skin care (/skin-care-manufacturer/): serum, face wash, moisturiser, toner, under-eye, acne, pigmentation, vitamin C,
  niacinamide, retinoid, peptide products: how they are made and what to ask for.
- Hair care (/hair-care-manufacturer/): shampoo, conditioner, hair oil, hair serum, anti-dandruff, hair growth serum.
- Sun care (/sunscreen-manufacturer/): mineral vs chemical, SPF and PA testing in India, white cast, tinted sunscreens.
- Regulation and business: cosmetic manufacturing licence in India (CDSCO / state FDA), labelling rules (Legal Metrology,
  BIS), import vs local manufacture, cost to launch a brand, D2C launch checklist, pricing and margins.
- Regional (/cosmetic-manufacturer-north-india/): cosmetic manufacturer near Delhi NCR, Punjab, Haryana, Chandigarh,
  Himachal, Uttarakhand, Rajasthan; why manufacture in Ambala.

## On-page checklist (enforced by tools/blog_tool.py check)
- As long as the question needs, no padding (tool limits 700-2,600 words); primary keyword in SEO title (first), H1, slug, first 100 words, 2+ H2s and the meta description.
- 2+ charts/diagrams/tables made by us (inline SVG or HTML tables). No copied images.
- 6-8 FAQs written from real "People also ask" style questions (FAQPage schema is added automatically).
- 3-6 credible sources (government, standards bodies, peer-reviewed papers, industry bodies).
- 3+ internal links: the cluster's pillar page, /product-brief/, and 1-2 related posts.
- Never name competitors (BO International, Maxnova, Dermat India) or brands that must not appear
  (Cureskin, Curehair, Nature4Nature, Leafon). Clients that may be named: Numour, Just Herbs.
- Never invent numbers, studies, results or testimonials.
- Original writing only: no repeated topics, keywords or passages across posts (enforced by `check`), and no text
  copied from other websites (run `originality` and search its sentences on Google in quotes before emailing).
