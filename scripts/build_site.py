import csv
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONFIG = ROOT / "config"
DIST = ROOT / "dist"

LUT_ITEMS = [
    ("01_Kissaten_Warm", "Kissaten Warm", "Warm coffeehouse tungsten, rich wood and crema tones, gentle highlight roll-off."),
    ("02_Shibuya_Night", "Shibuya Night", "Cool indigo shadows, controlled city neon, natural skin tones under street light."),
    ("03_Rainy_Alley", "Rainy Alley", "Muted greens and slate blues tuned for overcast Tokyo and Bangkok streets."),
    ("04_Morning_Counter", "Morning Counter", "Clean daylight balance with creamy whites for latte art and window counters."),
    ("05_Subtractive_Cinema", "Subtractive Cinema", "Rich subtractive color density with protected highlights and soft contrast."),
    ("06_Quiet_Mono", "Quiet Mono", "High-tonality monochrome with subtle shadow depth for street and architecture."),
]

CSS = """
:root {
  --bg: #faf8f4;
  --surface: #ffffff;
  --surface-alt: #f3efe8;
  --ink: #1c1917;
  --muted: #6b655e;
  --line: #e5dfd5;
  --accent: #7c4a2d;
  --accent-ink: #faf8f4;
  --radius: 14px;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--ink); text-decoration: none; }
a:hover { opacity: 0.78; }
.wrap { max-width: 980px; margin: 0 auto; padding: 0 20px; }
header {
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(250, 248, 244, 0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}
.nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 14px 0;
  flex-wrap: wrap;
}
.brand {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 19px;
  font-weight: 600;
  letter-spacing: -0.01em;
}
.links {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  font-size: 14px;
  color: var(--muted);
}
.links a.active { color: var(--ink); font-weight: 600; }
.hero { padding: 48px 0 32px; }
.kicker {
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--accent);
  font-weight: 600;
  margin: 0 0 10px;
}
h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: clamp(30px, 5vw, 44px);
  line-height: 1.12;
  letter-spacing: -0.02em;
  margin: 0 0 14px;
  font-weight: 600;
}
h2 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 24px;
  line-height: 1.25;
  margin: 40px 0 14px;
  font-weight: 600;
}
h3 { font-size: 17px; margin: 0 0 6px; font-weight: 600; }
.lead { font-size: 17px; color: var(--muted); max-width: 650px; margin: 0 0 22px; }
.btn-row { display: flex; gap: 10px; flex-wrap: wrap; margin: 18px 0 0; }
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 11px 18px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 600;
  border: 1px solid var(--ink);
  transition: transform 0.12s ease, opacity 0.12s ease;
}
.btn.primary { background: var(--ink); color: var(--bg); }
.btn.accent { background: var(--accent); border-color: var(--accent); color: var(--accent-ink); }
.btn.ghost { background: transparent; color: var(--ink); border-color: var(--line); }
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}
.card {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.card img.thumb {
  width: 100%;
  aspect-ratio: 16 / 10;
  object-fit: cover;
  border-radius: 10px;
  margin-bottom: 6px;
}
.meta { font-size: 13px; color: var(--muted); }
.pill-row { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 2px; }
.pill {
  font-size: 11px;
  font-weight: 600;
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--surface-alt);
  color: var(--ink);
}
.pill.top { background: #ede1d6; color: var(--accent); }
.pill.cash { background: #f3e4e1; color: #8c2f23; }
.filters {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 16px 0 20px;
  align-items: center;
}
.fbtn {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 999px;
  padding: 7px 14px;
  font-size: 13px;
  cursor: pointer;
  color: var(--ink);
}
.fbtn.active { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.search {
  padding: 8px 14px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--surface);
  font-size: 13px;
  min-width: 210px;
  color: var(--ink);
}
.banner {
  background: var(--surface-alt);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 22px;
  margin: 24px 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18px;
  flex-wrap: wrap;
}
.compare {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border-radius: 12px;
  border: 1px solid var(--line);
  user-select: none;
  background: #111;
}
.compare img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  pointer-events: none;
}
.compare .after-wrap {
  position: absolute;
  inset: 0;
  overflow: hidden;
  clip-path: inset(0 0 0 50%);
}
.compare input[type="range"] {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  margin: 0;
  opacity: 0;
  cursor: ew-resize;
  z-index: 4;
}
.compare .divider {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 50%;
  width: 2px;
  background: #faf8f4;
  z-index: 3;
  pointer-events: none;
}
.compare .tag {
  position: absolute;
  bottom: 10px;
  padding: 4px 10px;
  border-radius: 999px;
  background: rgba(28, 25, 23, 0.72);
  color: #faf8f4;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.06em;
  z-index: 3;
  pointer-events: none;
}
.compare .tag.left { left: 10px; }
.compare .tag.right { right: 10px; }
table.receipt {
  width: 100%;
  border-collapse: collapse;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  overflow: hidden;
  font-size: 14px;
}
table.receipt th, table.receipt td {
  text-align: left;
  padding: 11px 14px;
  border-bottom: 1px solid var(--line);
}
table.receipt th { background: var(--surface-alt); font-size: 12px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
table.receipt tr.total td { font-weight: 700; background: #f3efe8; }
table.receipt td.num, table.receipt th.num { text-align: right; white-space: nowrap; }
footer {
  margin-top: 64px;
  border-top: 1px solid var(--line);
  padding: 28px 0 44px;
  font-size: 13px;
  color: var(--muted);
}
.foot-row {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  align-items: center;
}
@media (max-width: 640px) {
  .hero { padding: 32px 0 20px; }
  table.receipt { font-size: 13px; }
  table.receipt th, table.receipt td { padding: 9px 10px; }
}
"""


def page_shell(title, desc, active, body_html, links, script_html=""):
    nav_items = [
        ("/", "Home", "home"),
        ("/tokyo", "Tokyo 32", "tokyo"),
        ("/bangkok", "Bangkok 27", "bangkok"),
        ("/japan-cost", "Japan Cost", "japan-cost"),
        ("/luts", "LUTs & Presets", "luts"),
        ("/gear", "Gear", "gear"),
    ]
    nav_html = "".join(
        f'<a href="{href}" class="{"active" if key == active else ""}">{label}</a>'
        for href, label, key in nav_items
    )
    yt = escape(links["socials"]["youtube"])
    tt = escape(links["socials"]["tiktok"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="wrap nav">
    <a class="brand" href="/">Justin · Coffee &amp; Travel</a>
    <nav class="links">{nav_html}</nav>
  </div>
</header>
<main class="wrap">
{body_html}
</main>
<footer>
  <div class="wrap foot-row">
    <div>
      <p style="margin:0 0 6px;">Some links on this site are affiliate links. If you book or buy through them, I may earn a small commission at no extra cost to you.</p>
      <p style="margin:0;">Prices and opening hours change — always double-check before visiting.</p>
    </div>
    <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center;">
      <a class="btn ghost" href="/go/tip-jar" target="_blank" rel="noopener">Buy me a pour-over</a>
      <a href="{yt}" target="_blank" rel="noopener">YouTube</a>
      <a href="{tt}" target="_blank" rel="noopener">TikTok</a>
    </div>
  </div>
</footer>
{script_html}
</body>
</html>
"""


def render_home(cdn, links):
    hero_tokyo = cdn.get("hero/tokyo-lattes.jpg", "")
    hero_luts = cdn.get("luts/01_Kissaten_Warm_after.jpg", "")
    hero_rain = cdn.get("hero/tokyo-rain.jpg", "")
    body = f"""
<section class="hero">
  <p class="kicker">Field Notes, Maps &amp; Color Grades</p>
  <h1>Calm café-led travel across Asia.</h1>
  <p class="lead">Every coffee shop I actually visited, exact receipts from my trips, and the film LUTs I grade my videos with.</p>
  <div class="btn-row">
    <a class="btn primary" href="/luts">Film LUTs &amp; Presets</a>
    <a class="btn ghost" href="/tokyo">Tokyo 32 Cafés</a>
    <a class="btn ghost" href="/bangkok">Bangkok 27 Cafés</a>
    <a class="btn ghost" href="/japan-cost">Japan $2,300 Receipt</a>
  </div>
</section>

<div class="grid">
  <a class="card" href="/luts">
    <img class="thumb" src="{escape(hero_luts)}" alt="Asia Cafe Film LUT grade preview" loading="lazy">
    <p class="kicker" style="margin:0;">Digital Pack · $19 Launch</p>
    <h3>Asia Café Film — 18 LUTs + 6 Presets</h3>
    <p class="meta">6 original looks for Nikon N-Log, DJI D-Log M, Rec.709, plus Lightroom Desktop &amp; Mobile .xmp presets. Free sample included.</p>
  </a>
  <a class="card" href="/tokyo">
    <img class="thumb" src="{escape(hero_tokyo)}" alt="Tokyo specialty coffee grid" loading="lazy">
    <p class="kicker" style="margin:0;">32 Stops · Free Preview + $12 Map</p>
    <h3>Tokyo Specialty Coffee Atlas</h3>
    <p class="meta">Every café from 15 days in Tokyo with station exits, cash-only flags, what I ordered, and offline KML map pack.</p>
  </a>
  <a class="card" href="/japan-cost">
    <img class="thumb" src="{escape(hero_rain)}" alt="Tokyo rainy street" loading="lazy">
    <p class="kicker" style="margin:0;">Real Ledger · 15 Days</p>
    <h3>How Much 2 Weeks in Japan Cost Me</h3>
    <p class="meta">Exact $2,300 breakdown: 3 capsule hotels, 32 cafés, trains, eSIM, flights, and what I would book again.</p>
  </a>
</div>

<section class="banner">
  <div>
    <p class="kicker" style="margin:0 0 4px;">Next Stop · Dec 24 – Jan 12</p>
    <h3 style="margin:0 0 4px;">Saigon 25 Cafés Atlas (Coming January 2027)</h3>
    <p class="meta" style="margin:0;">Included automatically for everyone who picks up the $29 All-Asia Café Atlas Pass.</p>
  </div>
  <div class="btn-row" style="margin:0;">
    <a class="btn accent" href="{escape(links["products"]["all-asia-pass"])}" target="_blank" rel="noopener">Get All-Asia Pass ($29)</a>
    <a class="btn ghost" href="/go/tip-jar" target="_blank" rel="noopener">Buy me a pour-over</a>
  </div>
</section>
"""
    return page_shell("Justin · Asia Coffee Atlas, Film LUTs & Travel Notes", "Tokyo 32 cafés, Bangkok 27 cafés, film LUTs for Nikon N-Log and DJI D-Log M, and real Japan trip costs.", "home", body, links)


def render_luts(cdn, links):
    cards = []
    for slug, name, desc in LUT_ITEMS:
        before = cdn.get(f"luts/{slug}_before.jpg", "")
        after = cdn.get(f"luts/{slug}_after.jpg", "")
        cards.append(f"""
  <article class="card">
    <div class="compare" data-compare>
      <img src="{escape(before)}" alt="{escape(name)} neutral conversion" loading="lazy">
      <div class="after-wrap"><img src="{escape(after)}" alt="{escape(name)} graded look" loading="lazy"></div>
      <div class="divider"></div>
      <span class="tag left">NEUTRAL</span>
      <span class="tag right">{escape(name.upper())}</span>
      <input type="range" min="0" max="100" value="50" aria-label="Compare {escape(name)} before and after">
    </div>
    <h3 style="margin-top:8px;">{escape(name)}</h3>
    <p class="meta" style="margin:0;">{escape(desc)}</p>
  </article>
""")
    p4p_b = cdn.get("luts/pocket4p_before.jpg", "")
    p4p_a = cdn.get("luts/pocket4p_after.jpg", "")
    p4p_block = ""
    if p4p_b and p4p_a:
        p4p_block = f"""
<h2>DJI Osmo Pocket D-Log M Sample</h2>
<div class="card" style="max-width:720px;">
  <div class="compare" data-compare>
    <img src="{escape(p4p_b)}" alt="DJI D-Log M neutral" loading="lazy">
    <div class="after-wrap"><img src="{escape(p4p_a)}" alt="DJI D-Log M Kissaten Warm" loading="lazy"></div>
    <div class="divider"></div>
    <span class="tag left">NEUTRAL</span>
    <span class="tag right">KISSATEN WARM (D-LOG M)</span>
    <input type="range" min="0" max="100" value="50" aria-label="Compare DJI D-Log M before and after">
  </div>
  <p class="meta" style="margin:6px 0 0;">Dedicated D-Log M LUTs included alongside Nikon N-Log and standard Rec.709.</p>
</div>
"""

    body = f"""
<section class="hero">
  <p class="kicker">Video LUTs + Lightroom Presets</p>
  <h1>Asia Café Film Pack</h1>
  <p class="lead">6 original film-inspired color grades built from scratch for Nikon N-Log, DJI D-Log M, and standard Rec.709 footage — plus 6 matching Lightroom Desktop &amp; Mobile .xmp presets.</p>
  <div class="btn-row">
    <a class="btn primary" href="{escape(links["products"]["luts-pack"])}" target="_blank" rel="noopener">Get Full Pack ($19 Launch · Regular $29)</a>
    <a class="btn ghost" id="sample" href="{escape(links["products"]["luts-sample"])}" target="_blank" rel="noopener">Download Free Sample (Kissaten Warm)</a>
  </div>
</section>

<div class="banner">
  <div>
    <h3>What is inside the ZIP</h3>
    <p class="meta" style="margin:0;">18 video LUTs (.cube, 33×33×33) across Nikon N-Log, DJI D-Log M, and Rec.709 · 6 Lightroom .xmp presets (Desktop &amp; Mobile) · 2-page PDF install &amp; exposure guide · Personal &amp; commercial creator license.</p>
  </div>
</div>

<h2>Drag to Compare All 6 Looks</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(380px,1fr));">
{"".join(cards)}
</div>

{p4p_block}
"""
    script = """<script>
document.querySelectorAll('[data-compare]').forEach(function(el){
  var range = el.querySelector('input');
  var after = el.querySelector('.after-wrap');
  var div = el.querySelector('.divider');
  function update(){
    var v = range.value;
    after.style.clipPath = 'inset(0 0 0 ' + v + '%)';
    div.style.left = v + '%';
  }
  range.addEventListener('input', update);
  update();
});
</script>"""
    return page_shell("Asia Café Film — LUTs & Presets", "18 original video LUTs for Nikon N-Log, DJI D-Log M, Rec.709 plus 6 Lightroom presets.", "luts", body, links, script)


def render_city(city_name, slug, cafes, links, pack_key, stays_html):
    loops = sorted({c["loop"] for c in cafes})
    filter_btns = ['<button class="fbtn active" data-filter="all">All (' + str(len(cafes)) + ')</button>',
                   '<button class="fbtn" data-filter="top">Top Picks</button>']
    if slug == "tokyo":
        filter_btns.append('<button class="fbtn" data-filter="cash">Cash Only</button>')
    else:
        filter_btns.append('<button class="fbtn" data-filter="work">Laptop Friendly</button>')
    for lp in loops:
        filter_btns.append(f'<button class="fbtn" data-loop="{escape(lp)}">{escape(lp)}</button>')

    cards = []
    for c in cafes:
        price = f"¥{c['price_jpy']:,}" if "price_jpy" in c else (f"฿{c['price_thb']}" if c.get("price_thb") else "Included")
        pills = []
        if c.get("tier") == "top":
            pills.append('<span class="pill top">Top Pick</span>')
        if c.get("cash_only"):
            pills.append('<span class="pill cash">Cash Only</span>')
        if c.get("reservation"):
            pills.append('<span class="pill">Reservation</span>')
        if c.get("work_friendly"):
            pills.append('<span class="pill">Laptop OK</span>')
        station_line = f" · {escape(c['station'])}" if c.get("station") else ""
        search_blob = f"{c['name']} {c['neighborhood']} {c['loop']} {c['order']} {c['verdict']}".lower()
        cards.append(f"""
  <article class="card cafe-card" data-tier="{escape(c.get('tier',''))}" data-cash="{'1' if c.get('cash_only') else '0'}" data-work="{'1' if c.get('work_friendly') else '0'}" data-loop="{escape(c['loop'])}" data-search="{escape(search_blob)}">
    <div style="display:flex;justify-content:space-between;gap:8px;align-items:flex-start;">
      <h3>{escape(c['name'])}</h3>
      <span class="meta" style="white-space:nowrap;font-weight:600;color:var(--ink);">{escape(price)}</span>
    </div>
    <p class="meta" style="margin:0;">{escape(c['neighborhood'])}{station_line}</p>
    <div class="pill-row">{"".join(pills)}</div>
    <p style="margin:4px 0 0;font-size:14px;"><strong>Order:</strong> {escape(c['order'])}</p>
    <p class="meta" style="margin:0;color:#3d3833;">{escape(c['verdict'])}</p>
    <div style="margin-top:auto;padding-top:8px;">
      <a class="meta" style="text-decoration:underline;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Open in Google Maps &rarr;</a>
    </div>
  </article>
""")

    body = f"""
<section class="hero">
  <p class="kicker">{escape(city_name)} Specialty Coffee Atlas</p>
  <h1>All {len(cafes)} {escape(city_name)} cafés I visited.</h1>
  <p class="lead">Filter by neighborhood loop, top picks, or logistics. Grab the offline KML map + mobile pocket PDF if you are planning a trip.</p>
  <div class="btn-row">
    <a class="btn primary" href="{escape(links["products"][pack_key])}" target="_blank" rel="noopener">Download {escape(city_name)} Map &amp; PDF ($12)</a>
    <a class="btn accent" id="pass" href="{escape(links["products"]["all-asia-pass"])}" target="_blank" rel="noopener">All-Asia Pass: Tokyo + Bangkok + Saigon ($29)</a>
  </div>
</section>

<div class="filters">
  <input class="search" id="cafeSearch" type="search" placeholder="Search café, area, drink...">
  {"".join(filter_btns)}
</div>

<div class="grid" id="cafeGrid">
{"".join(cards)}
</div>

<h2>Where I Stayed &amp; Trip Essentials</h2>
<div class="grid">
{stays_html}
</div>
"""
    script = """<script>
(function(){
  var cards = Array.from(document.querySelectorAll('.cafe-card'));
  var btns = Array.from(document.querySelectorAll('.fbtn'));
  var search = document.getElementById('cafeSearch');
  var mode = 'all';
  var loopVal = '';
  function apply(){
    var q = (search.value || '').trim().toLowerCase();
    cards.forEach(function(c){
      var ok = true;
      if (mode === 'top') ok = c.dataset.tier === 'top';
      else if (mode === 'cash') ok = c.dataset.cash === '1';
      else if (mode === 'work') ok = c.dataset.work === '1';
      else if (mode === 'loop') ok = c.dataset.loop === loopVal;
      if (ok && q) ok = c.dataset.search.indexOf(q) !== -1;
      c.style.display = ok ? '' : 'none';
    });
  }
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){ x.classList.remove('active'); });
      b.classList.add('active');
      if (b.dataset.loop) { mode = 'loop'; loopVal = b.dataset.loop; }
      else { mode = b.dataset.filter; loopVal = ''; }
      apply();
    });
  });
  search.addEventListener('input', apply);
})();
</script>"""
    return page_shell(f"{city_name} {len(cafes)} Cafés — Interactive Atlas", f"All {len(cafes)} specialty cafés visited in {city_name} with prices, orders, and Google Maps links.", slug, body, links, script)


def render_japan_cost(links):
    rows = []
    with (DATA / "japan_budget.csv").open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            cls = ' class="total"' if r["Category"].startswith("TOTAL") else ""
            usd = f"${int(r['USD_Actual']):,}" if r["USD_Actual"].isdigit() else escape(r["USD_Actual"])
            jpy = f"¥{int(r['JPY_Approx']):,}" if r["JPY_Approx"].isdigit() else escape(r["JPY_Approx"])
            rows.append(
                f"<tr{cls}><td><strong>{escape(r['Category'])}</strong><br><span class='meta'>{escape(r['Item'])}</span></td>"
                f"<td>{escape(r['Nights_or_Count'])}</td>"
                f"<td class='num'>{usd}</td><td class='num'>{jpy}</td>"
                f"<td class='meta'>{escape(r['Notes'])}</td></tr>"
            )

    body = f"""
<section class="hero">
  <p class="kicker">Real 15-Day Trip Receipt · Aug 28 – Sep 12, 2026</p>
  <h1>How much 2 weeks in Japan cost me.</h1>
  <p class="lead">One person, 15 nights in Tokyo capsule hotels, 32 cafés, trains, eSIM, flights, and visa: about <strong>$2,300 all-in</strong> (~$153/day, or ~$130/day on the ground excluding flights and visa).</p>
  <div class="btn-row">
    <a class="btn primary" href="{escape(links["products"]["all-asia-pass"])}" target="_blank" rel="noopener">Get Budget Sheet + All-Asia Maps ($29)</a>
    <a class="btn ghost" href="/tokyo">Browse All 32 Tokyo Cafés</a>
  </div>
</section>

<div style="overflow-x:auto;">
<table class="receipt">
  <thead>
    <tr><th>Line Item</th><th>Span</th><th class="num">USD</th><th class="num">JPY (Approx)</th><th>Notes</th></tr>
  </thead>
  <tbody>
    {"".join(rows)}
  </tbody>
</table>
</div>

<h2>Exact Stays &amp; Tools From This Trip</h2>
<div class="grid">
  <div class="card">
    <h3>The Millennials Shibuya (~$75/night)</h3>
    <p class="meta">My favorite of the three capsules — smart pod, great social lounge, right in Shibuya.</p>
    <a class="btn ghost" href="/go/millennials-shibuya" target="_blank" rel="noopener">Check rates on Agoda &rarr;</a>
  </div>
  <div class="card">
    <h3>First Cabin Ichigaya (~$47/night)</h3>
    <p class="meta">Business-class cabin with standing room and a public onsen bath I used every night.</p>
    <a class="btn ghost" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Check rates on Agoda &rarr;</a>
  </div>
  <div class="card">
    <h3>Resol Poshtel Asakusa (~$41/night)</h3>
    <p class="meta">Clean budget pod in Asakusa. Great value if you do not mind a quiet neighborhood after 9 pm.</p>
    <a class="btn ghost" href="/go/resol-asakusa" target="_blank" rel="noopener">Check rates on Agoda &rarr;</a>
  </div>
  <div class="card">
    <h3>Japan eSIM (Saily / Klook)</h3>
    <p class="meta">Landed at Narita connected in under 2 minutes without queuing at airport counters.</p>
    <div class="btn-row" style="margin:4px 0 0;">
      <a class="btn ghost" href="/go/esim-saily" target="_blank" rel="noopener">Saily eSIM &rarr;</a>
      <a class="btn ghost" href="/go/klook-esim" target="_blank" rel="noopener">Klook eSIM &rarr;</a>
    </div>
  </div>
  <div class="card">
    <h3>Wise Multi-Currency Card</h3>
    <p class="meta">Clean JPY exchange rates for Suica top-ups, cafés, and ATM withdrawals without 3% bank markups.</p>
    <a class="btn ghost" href="/go/wise-card" target="_blank" rel="noopener">Open Wise &rarr;</a>
  </div>
  <div class="card">
    <h3>SafetyWing Travel Insurance</h3>
    <p class="meta">Flexible month-to-month medical coverage built for independent travelers.</p>
    <a class="btn ghost" href="/go/safetywing" target="_blank" rel="noopener">View SafetyWing &rarr;</a>
  </div>
</div>
"""
    return page_shell("How Much 2 Weeks in Japan Cost Me ($2,300 Receipt)", "Exact 15-day Tokyo trip receipt: capsule hotels, 32 cafés, food, transit, eSIM, and flights.", "japan-cost", body, links)


def render_gear(gear_items, cdn, links):
    hero_luts = cdn.get("luts/05_Subtractive_Cinema_after.jpg", "")
    cards = []
    for g in gear_items:
        cards.append(f"""
  <article class="card">
    <p class="kicker" style="margin:0;">{escape(g['category'])}</p>
    <h3>{escape(g['name'])}</h3>
    <p class="meta" style="margin:0;color:var(--ink);font-weight:500;">{escape(g['role'])}</p>
    <p class="meta" style="margin:0;">{escape(g['note'])}</p>
    <div style="margin-top:auto;padding-top:8px;">
      <a class="btn ghost" href="/go/{escape(g['slug'])}" target="_blank" rel="noopener">View item &rarr;</a>
    </div>
  </article>
""")
    body = f"""
<section class="hero">
  <p class="kicker">Minimalist Solo Travel Kit</p>
  <h1>Camera, carry &amp; travel essentials.</h1>
  <p class="lead">Everything I actually pack for two-week capsule-hotel trips across Tokyo, Bangkok, and Saigon.</p>
</section>

<div class="banner">
  <div style="max-width:560px;">
    <p class="kicker" style="margin:0 0 4px;">Color Grading</p>
    <h3 style="margin:0 0 4px;">Asia Café Film LUT &amp; Preset Pack</h3>
    <p class="meta" style="margin:0;">The exact 10-bit Nikon N-Log and DJI D-Log M looks I use on my travel footage, plus Lightroom presets.</p>
  </div>
  <a class="btn primary" href="/luts">Preview &amp; Download LUTs &rarr;</a>
</div>

<div class="grid">
{"".join(cards)}
</div>
"""
    return page_shell("Camera, Carry & Travel Gear Kit", "Minimalist solo camera, audio, carry, and connectivity kit for Asia travel.", "gear", body, links)


def build_nginx(links):
    redirects = []
    for slug, target in links["redirects"].items():
        redirects.append(f"    location = /go/{slug} {{ return 302 {target}; }}")
    conf = (
        "server {\n"
        "    listen 8080;\n"
        "    server_name _;\n"
        "    root /usr/share/nginx/html;\n"
        "    index index.html;\n"
        "    gzip on;\n"
        "    gzip_types text/plain text/css application/javascript application/json image/svg+xml;\n"
        "    location /media/ {\n"
        "        add_header Cache-Control \"public, max-age=31536000, immutable\";\n"
        "    }\n"
        + "\n".join(redirects)
        + "\n"
        "    location / {\n"
        "        try_files $uri $uri.html $uri/index.html =404;\n"
        "    }\n"
        "}\n"
    )
    (ROOT / "nginx.conf").write_text(conf, encoding="utf-8")


def main():
    DIST.mkdir(parents=True, exist_ok=True)
    links = json.loads((CONFIG / "links.json").read_text(encoding="utf-8"))
    cdn_path = DATA / "cdn_manifest.json"
    cdn = json.loads(cdn_path.read_text(encoding="utf-8")) if cdn_path.exists() else {}
    tokyo = json.loads((DATA / "tokyo_cafes.json").read_text(encoding="utf-8"))
    bangkok = json.loads((DATA / "bangkok_cafes.json").read_text(encoding="utf-8"))
    gear = json.loads((DATA / "gear.json").read_text(encoding="utf-8"))

    tokyo_stays = """
  <div class="card"><h3>The Millennials Shibuya</h3><p class="meta">~$75/night · SmartPod &amp; best Shibuya base.</p><a class="btn ghost" href="/go/millennials-shibuya" target="_blank" rel="noopener">Check Agoda &rarr;</a></div>
  <div class="card"><h3>First Cabin Ichigaya</h3><p class="meta">~$47/night · Business cabin + onsen bath.</p><a class="btn ghost" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Check Agoda &rarr;</a></div>
  <div class="card"><h3>Japan eSIM &amp; Transfers</h3><p class="meta">Instant arrival data + airport trains.</p><div class="btn-row" style="margin:4px 0 0;"><a class="btn ghost" href="/go/esim-saily" target="_blank" rel="noopener">Saily</a><a class="btn ghost" href="/go/klook-japan" target="_blank" rel="noopener">Klook</a></div></div>
"""
    bangkok_stays = """
  <div class="card"><h3>Bangkok Stays (Agoda)</h3><p class="meta">Browse Phrom Phong, Asok, Ari &amp; Talat Noi stays near the café loops.</p><a class="btn ghost" href="/go/bangkok-hotels" target="_blank" rel="noopener">Browse Agoda &rarr;</a></div>
  <div class="card"><h3>Thailand eSIM (Saily / Airalo)</h3><p class="meta">Land at BKK ready for Grab rides to off-BTS roasters.</p><div class="btn-row" style="margin:4px 0 0;"><a class="btn ghost" href="/go/esim-saily" target="_blank" rel="noopener">Saily</a><a class="btn ghost" href="/go/esim-airalo" target="_blank" rel="noopener">Airalo</a></div></div>
  <div class="card"><h3>Wise Card &amp; SafetyWing</h3><p class="meta">Low-FX baht spend and flexible travel medical cover.</p><div class="btn-row" style="margin:4px 0 0;"><a class="btn ghost" href="/go/wise-card" target="_blank" rel="noopener">Wise</a><a class="btn ghost" href="/go/safetywing" target="_blank" rel="noopener">SafetyWing</a></div></div>
"""

    (DIST / "index.html").write_text(render_home(cdn, links), encoding="utf-8")
    (DIST / "luts.html").write_text(render_luts(cdn, links), encoding="utf-8")
    (DIST / "tokyo.html").write_text(render_city("Tokyo", "tokyo", tokyo, links, "tokyo-pack", tokyo_stays), encoding="utf-8")
    (DIST / "bangkok.html").write_text(render_city("Bangkok", "bangkok", bangkok, links, "bangkok-pack", bangkok_stays), encoding="utf-8")
    (DIST / "japan-cost.html").write_text(render_japan_cost(links), encoding="utf-8")
    (DIST / "gear.html").write_text(render_gear(gear, cdn, links), encoding="utf-8")

    build_nginx(links)
    print("Built dist/ pages and nginx.conf")


if __name__ == "__main__":
    main()
