#!/usr/bin/env python3
# Builds index.html (luxury-black homepage) for veloura-hoodies.github.io
# Reads ASSETS-MAP.txt for the 40 designs, keeps image/name/colors/download/messenger behaviour
# identical to the current site. No JS.

import re, html, os, pathlib

ROOT = pathlib.Path("/downloads/veloura-site")
MAP = (ROOT / "ASSETS-MAP.txt").read_text(encoding="utf-8")

AR = "٠١٢٣٤٥٦٧٨٩"
def arnum(n):
    return "".join(AR[int(c)] for c in str(n))

designs = []
for line in MAP.splitlines():
    parts = [p.strip() for p in line.split("|")]
    if len(parts) != 5 or not parts[3].startswith("./assets/"):
        continue
    label, name, colors, photo, file = parts
    m = re.search(r"تصميم\s+(\d+)", label)
    number = m.group(1) if m else None
    slug = photo.split("/")[-1].replace(".jpg", "")
    designs.append(dict(number=number, name=name, colors=colors,
                        slug=slug, file=file))
COUNT = arnum(len(designs))
assert len(designs) >= 40, len(designs)

MESSENGER = "https://m.me/velourahoodies"

from PIL import Image as _Img
def _dims(slug):
    try:
        with _Img.open(str(ROOT / "assets" / (slug + ".jpg"))) as im:
            return im.size
    except Exception:
        return (640, 800)

LAT = re.compile(r"([A-Za-z][A-Za-z0-9 '&.\-]*)")
def _name_html(name):
    """Arabic on its own line, a Latin phrase moved to a tidy second line."""
    parts = LAT.split(name)
    ar = "".join(p for p in parts if not LAT.fullmatch(p)).strip()
    en = " ".join(p for p in parts if LAT.fullmatch(p)).strip()
    if len(ar) >= 2 and len(en) >= 3 and not name.strip().startswith(en):
        return f'<span>{html.escape(ar)}</span><span class="en">{html.escape(en)}</span>'
    # otherwise keep inline, but never split a Latin word
    out = "".join(f'<span class="lw">{html.escape(p)}</span>' if LAT.fullmatch(p) else html.escape(p) for p in parts)
    return out

def card(d, idx):
    num = f'<span class="num">{arnum(idx)}</span>' 
    alt = f'هوديز كابلز بتصميم {d["name"]} بلون {d["colors"]}'
    h3cls = ' class="en-only"' if not re.search(r"[ء-ي]", d['name']) else ''
    return f"""      <article class="card">
        <div class="ph">
          <picture>
            <source srcset="assets/{d['slug']}.webp" type="image/webp">
            <img src="assets/{d['slug']}.jpg" alt="{html.escape(alt)}" loading="lazy" width="{_dims(d["slug"])[0]}" height="{_dims(d["slug"])[1]}">
          </picture>
          {num}
        </div>
        <h3{h3cls}>{_name_html(d['name'])}</h3>
        <p class="colors">{html.escape(d['colors'])}</p>
        <div class="acts">
          <a class="act dl" href="assets/{d['slug']}.jpg" download="{d['file']}" target="_blank" rel="noreferrer"><span class="lg">حمّل التصميم وابعته لشريكك</span><span class="sm">حمّل وابعته</span></a>
          <a class="act mg" href="{MESSENGER}" target="_blank" rel="noreferrer"><span class="lg">تواصل على ماسنجر للحجز</span><span class="sm">تواصل</span></a>
        </div>
      </article>"""

cards = "\n".join(card(d, i) for i, d in enumerate(designs, 1))

TITLE = "فيلورا | ٧٣ تصميم هودي للثنائيات — القطعتين بـ٩٩٩ جنيه"
DESC = "شوف كل التصميمات واختار اللي يعجبك. الطلب على ماسنجر."

SCHEMA = '{"@context":"https://schema.org","@type":"Product","name":"هودي فيلورا للثنائيات","image":["https://veloura-hoodies.github.io/collage-v8.jpg"],"description":"هودي للثنائيات بتصميم واحد متطبع على قطعتين، شامل الطباعة. ٧٣ تصميم.","brand":{"@type":"Brand","name":"فيلورا VELOURA"},"offers":{"@type":"Offer","url":"https://veloura-hoodies.github.io/","price":"999","priceCurrency":"EGP","availability":"https://schema.org/InStock","itemCondition":"https://schema.org/NewCondition"}}'

HTML = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#0A0A0A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="فيلورا VELOURA">
<meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="https://veloura-hoodies.github.io/">
<meta property="og:image" content="https://veloura-hoodies.github.io/collage-v8.jpg">
<meta property="og:image:secure_url" content="https://veloura-hoodies.github.io/collage-v8.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="فيلورا VELOURA - تصميمات هودي الثنائيات">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://veloura-hoodies.github.io/collage-v8.jpg">
<link rel="canonical" href="https://veloura-hoodies.github.io/">
<link rel="icon" href="favicon-512.png" sizes="512x512" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{SCHEMA}</script>
<link rel="stylesheet" href="lux.css">
</head>
<body>

<header class="bar">
  <div class="mark">VELOURA</div>
  <div class="rule"></div>
</header>

<main>
  <section class="hero">
    <div class="frame"><picture><source srcset="assets/4FLOEEOE.webp" type="image/webp"><img src="assets/4FLOEEOE.jpg" alt="هوديز كابلز بتصميم تيجان ملكية أسود وعنابي" width="900" height="1125"></picture></div>
    <div class="hero-info">
      <div class="kicker">هوديز كابلز · ٢٠٢٦</div>
      <h1>قطعتين. حكاية واحدة.</h1>
      <p class="sub">هودي للثنائيات، تصميم واحد على قطعتين</p>
      <p class="sub2">اختار رقم التصميم وابعتهولنا على ماسنجر</p>
      <div class="price"><b>٩٩٩ <i>جنيه</i></b><span>قطعتين · شامل الطباعة</span></div>
      <div class="ctas">
        <a class="btn" href="{MESSENGER}" target="_blank" rel="noreferrer">تواصل على ماسنجر</a>
        <a class="btn ghost" href="#designs">شوف التصميمات</a>
      </div>
    </div>
  </section>

  <section id="designs" class="catalog">
    <div class="sec-head">
      <div class="kicker">{COUNT} تصميم</div>
      <h2>اختار اللي يعجبك</h2>
      <p>كل تصميم بيتطبع على قطعتين. لو عايز تعديل في التصميم، كلمنا على ماسنجر.</p>
    </div>
    <div class="grid">
{cards}
    </div>
  </section>
</main>

<footer>
  <div class="rule"></div>
  <p class="ft">فيلورا · VELOURA</p>
  <p class="ft2">القطعتين بـ ٩٩٩ جنيه · شامل الطباعة · الطلب على ماسنجر</p>
</footer>

<div class="sticky">
  <span>القطعتين بـ ٩٩٩ جنيه</span>
  <a href="{MESSENGER}" target="_blank" rel="noreferrer">تواصل على ماسنجر</a>
</div>

</body>
</html>
"""

(ROOT / "index.html").write_text(HTML, encoding="utf-8")
print("wrote index.html", len(HTML), "bytes;", len(designs), "designs")
