#!/usr/bin/env python3
"""Make a 1200x630 JPG share card for every page in sitemap.xml and point the page's
og:image / twitter:image at it, so links shared on Facebook, LinkedIn, X, WhatsApp,
Instagram DMs and Telegram show a picture (LinkedIn does not accept WebP).

    python3 tools/social_cards.py              # every page that has no card yet
    python3 tools/social_cards.py --force      # redraw all cards
    python3 tools/social_cards.py /blog/slug/  # one page

tools/blog_tool.py build calls this for each new post. Needs Pillow.
"""
import html
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

SITE = 'https://www.ecosmetix.in'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, PANEL = 1200, 630, 690
NAVY, CYAN, ICE = (18, 28, 77), (44, 216, 255), (234, 244, 250)
DEFAULT_PHOTO = '/assets/img/facility.webp'
# Pages whose own photos are small or generic: slug -> photo in /assets/img/
PHOTOS = {
    'anti-acne-products-manufacturer': 'skin_profile', 'teen-skin-care-manufacturer': 'model_face',
    'anti-ageing-cream-manufacturer': 'model_glow', 'anti-pigmentation-serum-manufacturer': 'serum_teal',
    'face-serum-manufacturer': 'serum_teal', 'face-cream-moisturiser-manufacturer': 'cream_texture',
    'face-wash-manufacturer': 'model_blue', 'body-lotion-manufacturer': 'body',
    'skin-care-manufacturer': 'skin_profile', 'under-eye-cream-manufacturer': 'model_eye',
    'sunscreen-manufacturer': 'spf_apply', 'baby-care-products-manufacturer': 'baby',
    'pregnancy-care-products-manufacturer': 'pregnancy', 'hair-care-manufacturer': 'hair',
    'shampoo-manufacturer': 'hair_waves', 'anti-dandruff-shampoo-manufacturer': 'hair',
    'hair-serum-manufacturer': 'hair_waves', 'liposomal-shampoo-manufacturer': 'molecule',
    'conditioner-hair-mask-manufacturer': 'hair', 'lip-balm-manufacturer': 'cream_texture',
    'ayurvedic-herbal-cosmetics-manufacturer': 'clay_souffle_gommage', 'custom-cosmetic-formulation': 'lab_glass',
    'innovations': 'molecule', 'pimple-patch-manufacturer': 'skin_profile', 'kids-care-products-manufacturer': 'baby', 'private-label-cosmetics-manufacturer': 'flatlay',
    'body-wash-manufacturer': 'body', 'face-toner-manufacturer': 'serum_teal', 'certifications': 'lab_glass', 'cosmetic-contract-manufacturer': 'facility',
    'product-ranges': 'flatlay', 'product-brief': 'lab_glass', 'blog': 'lab_dna', 'ingredients':'lab_glass',
}
# Shows clients' packs: fine on the site, not used for share cards.
NOT_FOR_CARDS = ('logo', '/ranges/', '/results/', 'product_lineup', 'white_tubes', 'dropper')


def font(name, size, weight):
    f = ImageFont.truetype(os.path.join(ROOT, 'assets/fonts', name), size)
    try:
        f.set_variation_by_axes([weight])
    except (OSError, NotImplementedError):
        pass
    return f


def wrap(d, text, f, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, int((im.height - h) * .35)
    return im.crop((x, y, x + w, y + h))


def draw(title, photo, out):
    im = Image.new('RGB', (W, H), NAVY)
    im.paste(cover(load_photo(photo), W - PANEL, H), (PANEL, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((PANEL, 0, PANEL + 5, H), fill=CYAN)
    logo = Image.open(ROOT + '/assets/img/logo_reversed.webp').convert('RGBA')
    logo = logo.crop(logo.getbbox())
    logo = logo.resize((round(logo.width * 72 / logo.height), 72), Image.LANCZOS)
    im.paste(logo, (60, 56), logo)
    for size in range(68, 35, -2):
        f = font('cormorant.woff', size, 600)
        lines = wrap(d, title, f, PANEL - 120)
        lh = round(size * 1.08)
        if len(lines) * lh <= 300 and max(d.textlength(x, font=f) for x in lines) <= PANEL - 120:
            break
    y = 178 + (300 - len(lines) * lh) // 2
    for x in lines:
        d.text((60, y), x, font=f, fill='white')
        y += lh
    d.rectangle((60, 518, 140, 521), fill=CYAN)
    d.text((60, 538), 'R&D-led cosmetic manufacturer, Ambala, India', font=font('montserrat.woff', 21, 500), fill=ICE)
    d.text((60, 568), 'www.ecosmetix.in', font=font('montserrat.woff', 21, 600), fill=CYAN)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, 'JPEG', quality=84, progressive=True)


def load_photo(p):
    im = Image.open(ROOT + p).convert('RGBA')
    im = im.crop(im.getchannel('A').point(lambda a: 255 if a > 250 else 0).getbbox())
    bg = Image.new('RGB', im.size, 'white')
    bg.paste(im, (0, 0), im)
    # some photos have black bars baked in: trim them, plus 4 px for the soft edge
    x0, y0, x1, y1 = bg.convert('L').point(lambda v: 255 if v > 40 else 0).getbbox()
    if (x0, y0, x1, y1) != (0, 0) + bg.size:
        bg = bg.crop((x0 + 4, y0 + 4, x1 - 4, y1 - 4))
    return bg


def photo_for(s, slug):
    """The page's own lead photo (never a logo or a person-results image)."""
    if slug in PHOTOS:
        return '/assets/img/%s.webp' % PHOTOS[slug]
    body = s[s.find('<main'):]
    for p in re.findall(r"<img[^>]*?src=['\"](/assets/img/[^'\"]+)", body):
        if any(x in p for x in NOT_FOR_CARDS):
            continue
        f = ROOT + p
        if os.path.exists(f) and Image.open(f).width >= 500:
            return p
    return '/assets/img/flatlay.webp' if slug.startswith('blog-') else DEFAULT_PHOTO


def card(path, force=False):
    page = os.path.join(ROOT, path.strip('/'), 'index.html')
    s = open(page, encoding='utf-8').read()
    slug = path.strip('/').replace('/', '-') or 'home'
    rel = '/assets/img/social/%s.jpg' % slug
    if os.path.exists(ROOT + rel) and not force and rel in s:
        return False
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))).strip()
    title = re.sub(r'\s+([,.:;?!])', r'\1', title)
    draw(title, photo_for(s, slug), ROOT + rel)
    s = re.sub(r"\s*<meta property='og:image:(?:width|height|alt|type)'[^>]*>", '', s)
    alt = html.escape(title + ' | Ecosmetix', quote=True)
    tag = ("<meta property='og:image' content='%s'><meta property='og:image:type' content='image/jpeg'>"
           "<meta property='og:image:width' content='1200'><meta property='og:image:height' content='630'>"
           "<meta property='og:image:alt' content='%s'>" % (SITE + rel, alt))
    s = re.sub(r"<meta property='og:image' content='[^']*'>", lambda _: tag, s, count=1)
    s = re.sub(r"(<meta name='twitter:image' content=')[^']*", lambda k: k.group(1) + SITE + rel, s, count=1)
    open(page, 'w', encoding='utf-8').write(s)
    return True


def main():
    args = [a for a in sys.argv[1:] if a != '--force']
    paths = args or [u.replace(SITE, '') for u in
                     re.findall(r'<loc>(.*?)</loc>', open(ROOT + '/sitemap.xml', encoding='utf-8').read())]
    n = sum(card(p, '--force' in sys.argv or bool(args)) for p in paths)
    print('social cards: %d made, %d pages checked' % (n, len(paths)))


if __name__ == '__main__':
    main()
