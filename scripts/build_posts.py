from html import escape
import json
from pathlib import Path


def get_catalog(ctx):
    lc = ctx["latte_city"]
    series = ctx["series"]
    cdn = ctx["cdn"]
    t_lc = lc["by_tokyo_name"]
    b_lc = lc["by_bangkok_name"]
    return [
        {
            "num": 1,
            "slug": "tokyo-walking-loops",
            "title": "Tokyo Café Route Planner: 5 Walking Loops",
            "short_title": "Tokyo Walking Loops",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Route Tabs",
            "hook": "5 half-day loops with station exits and cash flags.",
            "thumb": cdn.get("hero/tokyo-map.jpg", ""),
            "featured": False,
        },
        {
            "num": 2,
            "slug": "viral-tokyo-cafes",
            "title": "Are Viral Tokyo Cafés Worth the Queue?",
            "short_title": "Viral Cafés Worth It?",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Comparator",
            "hook": "Leaves (¥1,800) vs. Glitch (¥7,500) vs. Kakeru (¥10,000).",
            "thumb": t_lc["Glitch Coffee & Roasters"]["photo"],
            "featured": False,
        },
        {
            "num": 3,
            "slug": "tokyo-cafe-mistakes",
            "title": "7 Tokyo Coffee Mistakes to Avoid",
            "short_title": "7 Tokyo Café Mistakes",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Checklist",
            "hook": "Seating limits, hours, perfume, and bean questions.",
            "thumb": t_lc["Up to You Coffee"]["photo"],
            "featured": False,
        },
        {
            "num": 4,
            "slug": "tokyo-vs-bangkok-coffee",
            "title": "Tokyo vs. Bangkok: 51-Cup Data Breakdown",
            "short_title": "Tokyo vs. Bangkok Data",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Data Switcher",
            "hook": "Prices, top-pick rates, and laptop seats across 59 stops.",
            "thumb": t_lc["Leaves Coffee Roasters"]["photo"],
            "featured": False,
        },
        {
            "num": 5,
            "slug": "bangkok-dirty-lattes",
            "title": "Bangkok's Best Dirty Lattes & Light Roasts",
            "short_title": "Bangkok Dirty Lattes",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Filter Grid",
            "hook": "Filter 27 Bangkok stops by dirty latte, price, and tier.",
            "thumb": b_lc["WWAPORTAL"]["photo"],
            "featured": False,
        },
        {
            "num": 6,
            "slug": "laptop-cafes-asia",
            "title": "Where to Actually Work With a Laptop in Bangkok & Tokyo",
            "short_title": "Laptop-Friendly Cafés",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Filter List",
            "hook": "Rooms with tables, Wi-Fi, and no 60-minute clock.",
            "thumb": b_lc["Ceresia Coffee Roasters"]["photo"],
            "featured": False,
        },
        {
            "num": 7,
            "slug": "how-to-order-coffee-tokyo",
            "title": "How to Order Light-Roast Coffee in Tokyo",
            "short_title": "Ordering in Tokyo",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "Phrase Builder",
            "hook": "Tap your roast, milk, and temp for counter phrases.",
            "thumb": t_lc["Philocoffea Omotesando"]["photo"],
            "featured": False,
        },
        {
            "num": 8,
            "slug": "tokyo-coffee-at-home",
            "title": "How Tokyo Changed How I Make Coffee at Home",
            "short_title": "Tokyo Coffee at Home",
            "category": "Coffee",
            "category_key": "coffee",
            "tag": "4:6 Calculator",
            "hook": "Interactive 5-pour recipe calculator + 9 lessons.",
            "thumb": t_lc["Nadoya no Katte"]["photo"],
            "featured": False,
        },
        {
            "num": 9,
            "slug": "tokyo-in-the-rain",
            "title": "Tokyo in the Rain",
            "short_title": "Tokyo in the Rain",
            "category": "Photo Essays",
            "category_key": "photo",
            "tag": "Lightbox",
            "hook": "6 rainy evening frames from Tokyo on Nikon Z50 II.",
            "thumb": series["rain"][0],
            "featured": True,
        },
        {
            "num": 10,
            "slug": "on-their-way",
            "title": "On Their Way: Tokyo Commuters",
            "short_title": "Tokyo Commuters",
            "category": "Photo Essays",
            "category_key": "photo",
            "tag": "Contact Sheet",
            "hook": "8 quiet commuter frames across stations and crossings.",
            "thumb": series["commuters"][0],
            "featured": False,
        },
        {
            "num": 11,
            "slug": "quiet-tokyo",
            "title": "Quiet Tokyo: Before 9 AM",
            "short_title": "Quiet Tokyo",
            "category": "Photo Essays",
            "category_key": "photo",
            "tag": "Gallery",
            "hook": "5 misty morning diptychs before the rush starts.",
            "thumb": series["quiet"][0],
            "featured": False,
        },
        {
            "num": 12,
            "slug": "bangkok-between-showers",
            "title": "Bangkok Between Showers",
            "short_title": "Bangkok Photo Set",
            "category": "Photo Essays",
            "category_key": "photo",
            "tag": "Photo Set",
            "hook": "Rainy streets, warm wood roasteries, and stainless trays.",
            "thumb": cdn.get("hero/bangkok-rain.jpg", ""),
            "featured": False,
        },
        {
            "num": 13,
            "slug": "one-lens-z50ii",
            "title": "12 Frames on the Nikon Z50 II",
            "short_title": "12 Frames on Z50 II",
            "category": "Photo Essays",
            "category_key": "photo",
            "tag": "Frame Inspector",
            "hook": "Click any frame for neighborhood and shooting notes.",
            "thumb": t_lc["Fuglen Tokyo"]["photo"],
            "featured": False,
        },
        {
            "num": 14,
            "slug": "tokyo-night-edit",
            "title": "How I Edit a Tokyo Night Street Photo in 6 Steps",
            "short_title": "6-Step Photo Edit",
            "category": "Editing & Gear",
            "category_key": "craft",
            "tag": "6-Step Scrubber",
            "hook": "Scrub from straight-off-camera RAW to final film look.",
            "thumb": series["edit_steps"][-1],
            "featured": True,
        },
        {
            "num": 15,
            "slug": "z50ii-vs-pocket4p",
            "title": "Nikon Z50 II vs. DJI Osmo Pocket 4 Pro",
            "short_title": "Z50 II vs. Pocket 4P",
            "category": "Editing & Gear",
            "category_key": "craft",
            "tag": "Scenario Toggle",
            "hook": "Which camera I reach for in 4 real travel situations.",
            "thumb": cdn.get("luts/pocket4p_after.jpg", ""),
            "featured": False,
        },
        {
            "num": 16,
            "slug": "white-balancing-lattes",
            "title": "White-Balancing 58 Overhead Lattes Without a Gray Card",
            "short_title": "White-Balancing Lattes",
            "category": "Editing & Gear",
            "category_key": "craft",
            "tag": "Cutout Toggle",
            "hook": "Toggle full wooden table shots vs. clean circular cups.",
            "thumb": b_lc["Hacking Coffee Flagship"]["photo"],
            "featured": False,
        },
        {
            "num": 17,
            "slug": "one-backpack-packing",
            "title": "One-Backpack Packing List (15 Days)",
            "short_title": "One-Backpack Checklist",
            "category": "Editing & Gear",
            "category_key": "craft",
            "tag": "Pack Checklist",
            "hook": "Interactive packing list for 3 m² capsule hotels.",
            "thumb": cdn.get("hero/gear-kit.jpg", ""),
            "featured": False,
        },
        {
            "num": 18,
            "slug": "filming-solo-quietly",
            "title": "How I Film Quiet Travel Videos Alone",
            "short_title": "Filming Solo Quietly",
            "category": "Editing & Gear",
            "category_key": "craft",
            "tag": "Shot List",
            "hook": "The 6-shot minimum-viable café sequence.",
            "thumb": cdn.get("luts/01_Kissaten_Warm_after.jpg", ""),
            "featured": False,
        },
        {
            "num": 19,
            "slug": "tokyo-capsule-hotels",
            "title": "3 Tokyo Capsule Hotels Ranked After 15 Nights",
            "short_title": "3 Capsule Hotels",
            "category": "Trip & Cost",
            "category_key": "trip",
            "tag": "Matcher",
            "hook": "Resol Asakusa vs. First Cabin Ichigaya vs. Millennials.",
            "thumb": cdn.get("hero/tokyo-night.jpg", ""),
            "featured": False,
        },
        {
            "num": 20,
            "slug": "japan-budget-calculator",
            "title": "2 Weeks in Japan Budget Estimator",
            "short_title": "Japan Cost Calculator",
            "category": "Trip & Cost",
            "category_key": "trip",
            "tag": "Calculator",
            "hook": "Adjust nights, hotel tier, and cafés from my $2,300 trip.",
            "thumb": cdn.get("hero/japan-cost.jpg", ""),
            "featured": False,
        },
        {
            "num": 21,
            "slug": "tokyo-15-day-log",
            "title": "15 Days in Tokyo: Day-by-Day Trip Log",
            "short_title": "15-Day Tokyo Log",
            "category": "Trip & Cost",
            "category_key": "trip",
            "tag": "Timeline",
            "hook": "Aug 28 to Sep 11: stops, transfers, and what went wrong.",
            "thumb": series["commuters"][1],
            "featured": False,
        },
        {
            "num": 22,
            "slug": "tokyo-solo-survival",
            "title": "First Time in Tokyo Solo: 1-Page Checklist",
            "short_title": "Tokyo Solo Survival",
            "category": "Trip & Cost",
            "category_key": "trip",
            "tag": "Checklist",
            "hook": "eSIM, Mobile Suica, 7-Bank cash, capsules, and cafés.",
            "thumb": series["rain"][2],
            "featured": False,
        },
        {
            "num": 23,
            "slug": "tokyo-vs-bangkok-solo",
            "title": "Tokyo vs. Bangkok for a 2-Week Solo Trip",
            "short_title": "Tokyo vs. Bangkok Trip",
            "category": "Trip & Cost",
            "category_key": "trip",
            "tag": "Scorecard",
            "hook": "Cost, pace, transit, coffee, and working remotely.",
            "thumb": b_lc["The First Espresso Roaster"]["photo"],
            "featured": False,
        },
        {
            "num": 24,
            "slug": "tokyo-cafe-finder",
            "title": "Which Tokyo Café Should You Visit?",
            "short_title": "Tokyo Café Finder",
            "category": "Interactive",
            "category_key": "play",
            "tag": "3-Tap Finder",
            "hook": "Pick your style, budget, and area for 3 instant matches.",
            "thumb": t_lc["Leaves Coffee Roasters"]["card"],
            "featured": True,
        },
        {
            "num": 25,
            "slug": "guess-the-price",
            "title": "Guess the Latte Price: Tokyo vs. Bangkok",
            "short_title": "Guess the Latte Price",
            "category": "Interactive",
            "category_key": "play",
            "tag": "Mini-Game",
            "hook": "12 real overhead cups. Guess the receipt price.",
            "thumb": b_lc["WWAPORTAL"]["card"],
            "featured": True,
        },
        {
            "num": 26,
            "slug": "saigon-2027-notebook",
            "title": "Saigon 2027 Research Notebook",
            "short_title": "Saigon 2027 Notebook",
            "category": "Interactive",
            "category_key": "play",
            "tag": "Draft Board",
            "hook": "Pre-trip working list for January 2027.",
            "thumb": series["quiet"][2],
            "featured": False,
        },
    ]


def post_shell(meta, prev_meta, next_meta, inner_html, script_html, page_shell_fn, links):
    body = f"""
<div class="post-crumb">
  <a href="/">&larr; All 26 Posts</a>
  <div class="post-crumb-mid">
    <span class="zone-tag free">{escape(meta['category'])}</span>
    <span class="mono" style="font-size:12px;color:var(--muted);">{meta['num']:02d} / 26</span>
  </div>
  <a href="/p/{escape(next_meta['slug'])}">Next &rarr;</a>
</div>

<article class="post-wrap">
  <header class="post-head">
    <span class="mono" style="font-size:11.5px;color:var(--accent);text-transform:uppercase;letter-spacing:0.08em;">{escape(meta['tag'])}</span>
    <h1>{escape(meta['title'])}</h1>
    <p class="lead" style="margin:0;">{escape(meta['hook'])}</p>
  </header>
  {inner_html}
</article>

<nav class="post-pager" aria-label="Post navigation">
  <a class="pager-link" href="/p/{escape(prev_meta['slug'])}">
    <span class="mono" style="font-size:11px;color:var(--muted);">&larr; PREVIOUS</span>
    <strong>{escape(prev_meta['short_title'])}</strong>
  </a>
  <a class="pager-all" href="/">All 26</a>
  <a class="pager-link right" href="/p/{escape(next_meta['slug'])}">
    <span class="mono" style="font-size:11px;color:var(--muted);">NEXT &rarr;</span>
    <strong>{escape(next_meta['short_title'])}</strong>
  </a>
</nav>
"""
    return page_shell_fn(f"{meta['title']} · Justin", meta["hook"], "home", body, links, script_html=script_html)


def render_gallery_module(images, captions, gallery_id):
    items = []
    for idx, (src, cap) in enumerate(zip(images, captions)):
        items.append(
            f'<button class="gal-btn" type="button" data-idx="{idx}" data-src="{escape(src)}" data-cap="{escape(cap)}">'
            f'<img src="{escape(src)}" alt="{escape(cap)}" loading="lazy">'
            f'<span class="gal-num">{idx + 1:02d}</span>'
            f'</button>'
        )
    html = f"""
<div class="gal-bar">
  <span class="mono" style="font-size:12px;color:var(--muted);">{len(images)} FRAMES · CLICK ANY FRAME FOR LIGHTBOX</span>
  <div class="view-switch" role="group" aria-label="Layout">
    <button class="vbtn active" type="button" data-gmode="grid">Contact Sheet</button>
    <button class="vbtn" type="button" data-gmode="plate">Large Plates</button>
  </div>
</div>
<div class="gallery-grid" id="{gallery_id}">
  {"".join(items)}
</div>
<div class="lightbox" id="lightbox" hidden>
  <button class="lb-close" id="lbClose" type="button" aria-label="Close">&times;</button>
  <button class="lb-nav lb-prev" id="lbPrev" type="button" aria-label="Previous">&larr;</button>
  <figure class="lb-fig">
    <img id="lbImg" src="" alt="">
    <figcaption id="lbCap" class="mono"></figcaption>
  </figure>
  <button class="lb-nav lb-next" id="lbNext" type="button" aria-label="Next">&rarr;</button>
</div>
"""
    script = f"""<script>
(function(){{
  var grid = document.getElementById('{gallery_id}');
  var btns = Array.from(grid.querySelectorAll('.gal-btn'));
  var lb = document.getElementById('lightbox');
  var lbImg = document.getElementById('lbImg');
  var lbCap = document.getElementById('lbCap');
  var cur = 0;
  function show(i){{
    cur = (i + btns.length) % btns.length;
    var b = btns[cur];
    lbImg.src = b.dataset.src;
    lbImg.alt = b.dataset.cap;
    lbCap.textContent = (cur + 1) + ' / ' + btns.length + ' · ' + b.dataset.cap;
    lb.hidden = false;
  }}
  btns.forEach(function(b, i){{ b.addEventListener('click', function(){{ show(i); }}); }});
  document.getElementById('lbClose').addEventListener('click', function(){{ lb.hidden = true; }});
  document.getElementById('lbPrev').addEventListener('click', function(){{ show(cur - 1); }});
  document.getElementById('lbNext').addEventListener('click', function(){{ show(cur + 1); }});
  lb.addEventListener('click', function(e){{ if (e.target === lb) lb.hidden = true; }});
  document.addEventListener('keydown', function(e){{
    if (lb.hidden) return;
    if (e.key === 'Escape') lb.hidden = true;
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  }});
  Array.from(document.querySelectorAll('[data-gmode]')).forEach(function(v){{
    v.addEventListener('click', function(){{
      Array.from(document.querySelectorAll('[data-gmode]')).forEach(function(x){{ x.classList.toggle('active', x === v); }});
      grid.classList.toggle('plate', v.dataset.gmode === 'plate');
    }});
  }});
}})();
</script>"""
    return html, script


def render_checklist_module(items, storage_key, title_label="Progress"):
    rows = []
    for idx, (group, label, detail) in enumerate(items):
        rows.append(f"""
  <label class="chk-row" data-group="{escape(group)}">
    <input type="checkbox" data-chk="{idx}">
    <span><strong>{escape(label)}</strong><small>{escape(detail)}</small></span>
    <span class="fmt">{escape(group)}</span>
  </label>
""")
    html = f"""
<div class="chk-head">
  <span class="mono" style="font-size:12px;" id="chkStatus">0 / {len(items)} {escape(title_label)}</span>
  <button class="fbtn" type="button" id="chkReset">Reset</button>
</div>
<div class="chk-track"><div class="chk-fill" id="chkFill" style="width:0%;"></div></div>
<div class="check-list" id="chkList">
  {"".join(rows)}
</div>
"""
    script = f"""<script>
(function(){{
  var key = '{storage_key}';
  var boxes = Array.from(document.querySelectorAll('#chkList input[type="checkbox"]'));
  var status = document.getElementById('chkStatus');
  var fill = document.getElementById('chkFill');
  var saved = {{}};
  try {{ saved = JSON.parse(localStorage.getItem(key) || '{{}}'); }} catch(e) {{}}
  boxes.forEach(function(b){{ if (saved[b.dataset.chk]) b.checked = true; }});
  function update(){{
    var done = 0;
    var state = {{}};
    boxes.forEach(function(b){{
      b.closest('.chk-row').classList.toggle('done', b.checked);
      if (b.checked) {{ done++; state[b.dataset.chk] = 1; }}
    }});
    status.textContent = done + ' / ' + boxes.length + ' {title_label}';
    fill.style.width = Math.round((done / boxes.length) * 100) + '%';
    try {{ localStorage.setItem(key, JSON.stringify(state)); }} catch(e) {{}}
  }}
  boxes.forEach(function(b){{ b.addEventListener('change', update); }});
  document.getElementById('chkReset').addEventListener('click', function(){{
    boxes.forEach(function(b){{ b.checked = false; }});
    update();
  }});
  update();
}})();
</script>"""
    return html, script


def render_p01_walking_loops(ctx):
    tokyo = ctx["tokyo"]
    lc = ctx["latte_city"]["by_tokyo_name"]
    loops = sorted({c["loop"] for c in tokyo})
    tabs = "".join(
        f'<button class="fbtn{" active" if i == 0 else ""}" data-lpick="{escape(lp)}">{escape(lp)}</button>'
        for i, lp in enumerate(loops)
    )
    rows = []
    for c in tokyo:
        m = lc.get(c["name"])
        cup = f'<img class="row-cup" src="{escape(m["thumb"])}" alt="" width="48" height="48" loading="lazy">' if m else '<span class="row-cup-empty">·</span>'
        lc_a = f'<a class="text-link" style="font-size:12px;color:var(--accent);" href="{escape(m["url"])}" target="_blank" rel="noopener">Cup &#8599;</a>' if m else ""
        cash = '<span class="stamp cash">CASH</span>' if c.get("cash_only") else ""
        top = '<span class="stamp top">TOP</span>' if c.get("tier") == "top" else ""
        rows.append(f"""
  <div class="loop-row" data-loop="{escape(c['loop'])}">
    {cup}
    <div>
      <strong>{escape(c['name'])}</strong> {top} {cash}
      <div class="mono" style="font-size:12px;color:var(--muted);margin-top:2px;"><span class="st-code">{escape(c.get('station_code',''))}</span>{escape(c.get('station', c['neighborhood']))}</div>
      <div style="font-size:13.5px;color:var(--muted);margin-top:4px;">{escape(c['order'])} · ¥{c['price_jpy']:,}</div>
    </div>
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:4px;">
      {lc_a}
      <a class="text-link" style="font-size:12px;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Maps &rarr;</a>
    </div>
  </div>
""")
    html = f"""
<div class="pill-bar" id="loopTabs">{tabs}</div>
<div class="loop-list" id="loopList">{"".join(rows)}</div>
"""
    script = """<script>
(function(){
  var tabs = Array.from(document.querySelectorAll('#loopTabs .fbtn'));
  var rows = Array.from(document.querySelectorAll('#loopList .loop-row'));
  function pick(lp){
    tabs.forEach(function(t){ t.classList.toggle('active', t.dataset.lpick === lp); });
    rows.forEach(function(r){ r.style.display = r.dataset.loop === lp ? '' : 'none'; });
  }
  tabs.forEach(function(t){ t.addEventListener('click', function(){ pick(t.dataset.lpick); }); });
  if (tabs[0]) pick(tabs[0].dataset.lpick);
})();
</script>"""
    return html, script


def render_p02_viral_cafes(ctx):
    lc = ctx["latte_city"]["by_tokyo_name"]
    spots = [
        ("Leaves Coffee Roasters", "Honjo", "¥1,800 (~$11)", "Short to 20 min", "Best value & cleanest milk drink of the trip. Go early.", lc["Leaves Coffee Roasters"]["url"], lc["Leaves Coffee Roasters"]["card"], 98, 25),
        ("Nadoya no Katte", "Yoyogi-Uehara", "¥5,000 (~$33)", "Calm (Fri to Sun)", "Glitch beans in a quiet 60-year-old house and garden. Worth it for the room.", lc["Nadoya no Katte"]["url"], lc["Nadoya no Katte"]["card"], 94, 40),
        ("Glitch Coffee & Roasters", "Jimbocho", "¥7,500 (~$48)", "30 to 60 min", "The melon Milan latte really tasted like melon. Worth it once if you love light roast.", lc["Glitch Coffee & Roasters"]["url"], lc["Glitch Coffee & Roasters"]["card"], 88, 85),
        ("Koffee Mameya Kakeru", "Kiyosumi", "¥10,000 (~$64)", "Booked course", "Full seated coffee omakase. Memorable theater, not an everyday stop.", "/tokyo", "", 78, 95),
        ("Acid Coffee Tokyo", "Shibuya", "¥1,500 (~$10)", "Short", "Bright, experimental cups without the Jimbocho queue.", "/tokyo", "", 84, 30),
    ]
    cards = []
    for name, area, price, queue, verdict, url, card, val_score, wait_score in spots:
        img = f'<img class="row-cup" src="{escape(card)}" alt="" width="52" height="52">' if card else '<span class="row-cup-empty">¥</span>'
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        cards.append(f"""
  <div class="cmp-card" data-val="{val_score}" data-wait="{wait_score}">
    <div style="display:flex;gap:12px;align-items:center;">
      {img}
      <div><strong>{escape(name)}</strong><div class="mono" style="font-size:12px;color:var(--muted);">{escape(area)} · {escape(price)}</div></div>
    </div>
    <div class="mono" style="font-size:12px;margin-top:8px;">Queue: <strong>{escape(queue)}</strong></div>
    <p style="margin:6px 0 10px;font-size:14px;color:var(--muted);">{escape(verdict)}</p>
    <div class="bar-track"><div class="bar-fill acc cmp-bar" style="width:{val_score}%;"></div></div>
    <div style="margin-top:10px;"><a class="text-link" style="font-size:12.5px;" href="{escape(url)}"{ext}>Inspect stop &rarr;</a></div>
  </div>
""")
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-cmode="val">Sort by Value</button>
  <button class="fbtn" data-cmode="wait">Sort by Queue / Cost Intensity</button>
</div>
<div class="cmp-grid" id="cmpGrid">{"".join(cards)}</div>
"""
    script = """<script>
(function(){
  var grid = document.getElementById('cmpGrid');
  var btns = Array.from(document.querySelectorAll('[data-cmode]'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var k = b.dataset.cmode;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      var cards = Array.from(grid.children);
      cards.sort(function(a, c){ return Number(c.dataset[k]) - Number(a.dataset[k]); });
      cards.forEach(function(el){
        el.querySelector('.cmp-bar').style.width = el.dataset[k] + '%';
        grid.appendChild(el);
      });
    });
  });
})();
</script>"""
    return html, script


def render_p03_mistakes(ctx):
    items = [
        ("Seating", "7. Expecting a seat", "Many top Tokyo shops are standing counters or enforce 60-minute limits (Up to You)."),
        ("Hours", "6. Trusting listed map hours", "Check Instagram stories the morning of; Nadoya is Fri to Sun only and Acid has midday breaks."),
        ("Timing", "5. Arriving at the mid-morning rush", "Hit Glitch and Leaves near opening; queues double after 10:30 AM."),
        ("Etiquette", "4. Filming without asking", "Always ask before filming baristas or counters, and keep strangers' faces out of frame."),
        ("Booking", "3. Mixing up booked vs. walk-in shops", "Koffee Mameya Kakeru and Omotesando need reservations; Glitch and Leaves are walk-in."),
        ("Tasting", "2. Wearing perfume to a tasting", "Skipped KURO MAME because fragrance ruins delicate single-origin filter aromas."),
        ("Ordering", "1. Ordering a latte without asking the roast", "Specify light roast if you dislike bitter espresso; Tokyo spans very dark kissaten to Nordic light."),
    ]
    return render_checklist_module(items, "th_tokyo_mistakes_v1", "Reviewed")


def render_p04_tokyo_vs_bkk_coffee(ctx):
    tokyo = ctx["tokyo"]
    bkk = ctx["bangkok"]
    t_prices = sorted(c["price_jpy"] for c in tokyo if c.get("price_jpy"))
    b_prices = sorted(c["price_thb"] for c in bkk if c.get("price_thb"))
    t_med = t_prices[len(t_prices) // 2]
    b_med = b_prices[len(b_prices) // 2]
    t_usd = round(t_med / 150, 2)
    b_usd = round(b_med / 34, 2)
    b_work = sum(1 for c in bkk if c.get("work_friendly"))
    t_cash = sum(1 for c in tokyo if c.get("cash_only"))
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-curr="local">Local Currency</button>
  <button class="fbtn" data-curr="usd">USD Equivalent</button>
</div>
<div class="vs-grid">
  <div class="note-card">
    <p class="kicker">Tokyo · {len(tokyo)} Stops</p>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val" id="tMed" data-local="¥{t_med:,}" data-usd="${t_usd:.2f}">¥{t_med:,}</span><span class="stat-lbl">Median Drink</span></div>
      <div class="stat-item"><span class="stat-val">{t_cash}</span><span class="stat-lbl">Cash Only</span></div>
      <div class="stat-item"><span class="stat-val">28</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
    <p style="margin:12px 0 0;font-size:14px;color:var(--muted);">Precision pour-overs, tiny counters, world-class milk drinks at Leaves and Nadoya.</p>
  </div>
  <div class="note-card">
    <p class="kicker">Bangkok · {len(bkk)} Stops</p>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val" id="bMed" data-local="฿{b_med:,}" data-usd="${b_usd:.2f}">฿{b_med:,}</span><span class="stat-lbl">Median Drink</span></div>
      <div class="stat-item"><span class="stat-val">{b_work}</span><span class="stat-lbl">Laptop OK</span></div>
      <div class="stat-item"><span class="stat-val">23</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
    <p style="margin:12px 0 0;font-size:14px;color:var(--muted);">Standout dirty lattes, spacious roasteries, and ฿80 to ฿85 hidden gems in Lat Phrao and Din Daeng.</p>
  </div>
</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-curr]'));
  var t = document.getElementById('tMed');
  var b = document.getElementById('bMed');
  btns.forEach(function(btn){
    btn.addEventListener('click', function(){
      var m = btn.dataset.curr;
      btns.forEach(function(x){ x.classList.toggle('active', x === btn); });
      t.textContent = t.dataset[m];
      b.textContent = b.dataset[m];
    });
  });
})();
</script>"""
    return html, script


def render_p05_bkk_dirty(ctx):
    bkk = ctx["bangkok"]
    lc = ctx["latte_city"]["by_bangkok_name"]
    cards = []
    for c in bkk:
        m = lc.get(c["name"])
        is_dirty = "dirty" in (c["order"] + " " + c["verdict"]).lower()
        price = c.get("price_thb") or 0
        cheap = 1 if (0 < price <= 100) else 0
        img = f'<img class="row-cup" src="{escape(m["thumb"])}" alt="" width="48" height="48" loading="lazy">' if m else '<span class="row-cup-empty">฿</span>'
        link = f'<a class="text-link" style="font-size:12px;color:var(--accent);" href="{escape(m["url"])}" target="_blank" rel="noopener">Cup &#8599;</a>' if m else ""
        cards.append(f"""
  <div class="loop-row bkk-f" data-dirty="{'1' if is_dirty else '0'}" data-top="{'1' if c.get('tier')=='top' else '0'}" data-cheap="{cheap}">
    {img}
    <div>
      <strong>{escape(c['name'])}</strong> <span class="mono" style="font-size:12px;color:var(--muted);">฿{price if price else '·'}</span>
      <div class="mono" style="font-size:12px;color:var(--muted);">{escape(c['neighborhood'])}</div>
      <div style="font-size:13.5px;margin-top:3px;">{escape(c['order'])}</div>
    </div>
    <div>{link}</div>
  </div>
""")
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-bf="dirty">Dirty Lattes</button>
  <button class="fbtn" data-bf="top">Top Picks</button>
  <button class="fbtn" data-bf="cheap">Under ฿100</button>
  <button class="fbtn" data-bf="all">All ({len(bkk)})</button>
</div>
<div class="loop-list" id="bkkDirtyList">{"".join(cards)}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-bf]'));
  var rows = Array.from(document.querySelectorAll('.bkk-f'));
  function run(m){
    btns.forEach(function(b){ b.classList.toggle('active', b.dataset.bf === m); });
    rows.forEach(function(r){
      var ok = m === 'all' || r.dataset[m] === '1';
      r.style.display = ok ? '' : 'none';
    });
  }
  btns.forEach(function(b){ b.addEventListener('click', function(){ run(b.dataset.bf); }); });
  run('dirty');
})();
</script>"""
    return html, script


def render_p06_laptop_cafes(ctx):
    spots = [
        ("Bangkok", "Ceresia Coffee Roasters", "Phrom Phong", "Big communal table, welcoming house layout, nutty oat latte.", "https://cafe.ejmercado.com/cafe/ceresia-coffee-roasters/"),
        ("Bangkok", "Hacking Coffee Flagship", "Lat Phrao", "Huge brutalist room, ฿85 lattes, easy to settle in.", "https://cafe.ejmercado.com/cafe/hacking-coffee/"),
        ("Bangkok", "Poony Poony Coffee", "Huai Khwang", "Cozy couches, fast Wi-Fi, great dirty latte and ham sandwich.", "https://cafe.ejmercado.com/cafe/poonypoonypoony/"),
        ("Bangkok", "The First Espresso Roaster", "Din Daeng", "Student-packed local roastery, ฿80 light-roast latte.", "https://cafe.ejmercado.com/cafe/the-first-coffee-roasters/"),
        ("Tokyo", "Connel Coffee", "Akasaka", "Discreet 2nd-floor room designed for quiet laptop work.", "https://cafe.ejmercado.com/cafe/connel-coffee/"),
        ("Tokyo", "Verve Coffee Roasters", "Yoyogi / Shibuya", "Generous tables and free pour-over samples.", "https://cafe.ejmercado.com/cafe/verve-coffee-shibuya/"),
        ("Tokyo", "Geshary Coffee", "Hibiya / Ginza", "Three floors of seating; easy to find a corner desk.", "https://cafe.ejmercado.com/cafe/geshary-ginza/"),
    ]
    rows = []
    for city, name, area, note, url in spots:
        rows.append(f"""
  <div class="loop-row lap-r" data-city="{escape(city)}">
    <span class="fmt">{escape(city)}</span>
    <div>
      <strong>{escape(name)}</strong> <span class="mono" style="font-size:12px;color:var(--muted);">· {escape(area)}</span>
      <div style="font-size:13.5px;color:var(--muted);margin-top:3px;">{escape(note)}</div>
    </div>
    <a class="text-link" style="font-size:12px;color:var(--accent);" href="{escape(url)}" target="_blank" rel="noopener">Cup &#8599;</a>
  </div>
""")
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-lc="all">All ({len(spots)})</button>
  <button class="fbtn" data-lc="Bangkok">Bangkok</button>
  <button class="fbtn" data-lc="Tokyo">Tokyo</button>
</div>
<div class="loop-list">{"".join(rows)}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-lc]'));
  var rows = Array.from(document.querySelectorAll('.lap-r'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var c = b.dataset.lc;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      rows.forEach(function(r){ r.style.display = (c === 'all' || r.dataset.city === c) ? '' : 'none'; });
    });
  });
})();
</script>"""
    return html, script


def render_p07_how_to_order(ctx):
    html = """
<div class="note-card">
  <p class="kicker">Tap Your Order</p>
  <div class="pill-bar">
    <button class="fbtn active" data-og="temp" data-val="hot">Hot</button>
    <button class="fbtn" data-og="temp" data-val="iced">Iced</button>
  </div>
  <div class="pill-bar">
    <button class="fbtn active" data-og="milk" data-val="regular">Regular Milk</button>
    <button class="fbtn" data-og="milk" data-val="oat">Oat Milk</button>
  </div>
  <div class="pill-bar">
    <button class="fbtn active" data-og="roast" data-val="light">Light Roast</button>
    <button class="fbtn" data-og="roast" data-val="medium">Medium Roast</button>
  </div>
  <div class="phrase-out" id="phraseOut"></div>
</div>
"""
    script = """<script>
(function(){
  var st = {temp:'hot', milk:'regular', roast:'light'};
  var out = document.getElementById('phraseOut');
  function draw(){
    var jpT = st.temp === 'hot' ? 'ホット' : 'アイス';
    var rmT = st.temp === 'hot' ? 'Hotto' : 'Aisu';
    var jpM = st.milk === 'oat' ? 'オーツミルクのラテ' : 'カフェラテ';
    var rmM = st.milk === 'oat' ? 'ootsu miruku no rate' : 'kafe rate';
    var jpR = st.roast === 'light' ? '浅煎りの豆でお願いします。' : '中煎りの豆でお願いします。';
    var rmR = st.roast === 'light' ? 'Asairi no mame de onegaishimasu.' : 'Chuiri no mame de onegaishimasu.';
    var en = (st.temp === 'hot' ? 'Hot' : 'Iced') + ' ' + (st.milk === 'oat' ? 'oat latte' : 'latte') + ' with ' + st.roast + '-roast beans, please.';
    out.innerHTML = '<div style="font-size:22px;font-weight:600;margin-bottom:6px;">' + jpT + 'の' + jpM + '、' + jpR + '</div>'
      + '<div class="mono" style="font-size:13px;color:var(--accent);margin-bottom:6px;">' + rmT + ' no ' + rmM + ', ' + rmR + '</div>'
      + '<div style="font-size:14px;color:var(--muted);">' + en + '</div>';
  }
  Array.from(document.querySelectorAll('[data-og]')).forEach(function(b){
    b.addEventListener('click', function(){
      var g = b.dataset.og;
      st[g] = b.dataset.val;
      Array.from(document.querySelectorAll('[data-og="' + g + '"]')).forEach(function(x){ x.classList.toggle('active', x === b); });
      draw();
    });
  });
  draw();
})();
</script>"""
    return html, script


def render_p08_coffee_at_home(ctx):
    lessons = [
        ("01", "Turn the kettle down", "Glitch brews light roasts cooler than boiling to keep fruit notes clean."),
        ("02", "Let it cool", "Flavors open up 3 to 5 minutes off-brew (Glitch, Twomaru)."),
        ("03", "Five pours (4:6 method)", "Philocoffea's 4:6 method splits sweetness and strength cleanly."),
        ("04", "Know what you don't like", "Tracking bitter dark cups (Fuglen Asakusa) sharpened what I order."),
        ("05", "Rest the beans", "Light roasts peak 10 to 21 days off roast, not day 2."),
        ("06", "Milk is half the drink", "Leaves proved cold-steeped milk and texture matter as much as espresso."),
        ("07", "Ask, then write it down", "Logging bean, milk, and price immediately built Latte City."),
    ]
    lesson_html = "".join(
        f'<div class="loop-row"><span class="mono" style="color:var(--accent);">{n}</span><div><strong>{escape(t)}</strong><div style="font-size:13.5px;color:var(--muted);">{escape(d)}</div></div><span></span></div>'
        for n, t, d in lessons
    )
    html = f"""
<div class="note-card">
  <p class="kicker">Philocoffea 4:6 Pour-Over Calculator</p>
  <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:10px 0;">
    <label class="mono" style="font-size:13px;">Dose: <strong id="doseVal">20g</strong>
      <input type="range" id="doseRange" min="14" max="30" value="20" style="vertical-align:middle;margin-left:8px;">
    </label>
    <div class="pill-bar" style="margin:0;">
      <button class="fbtn active" data-bal="sweet">Sweeter</button>
      <button class="fbtn" data-bal="bright">Brighter</button>
    </div>
  </div>
  <div class="stat-strip" id="pourOut"></div>
</div>
<div class="loop-list" style="margin-top:20px;">{lesson_html}</div>
"""
    script = """<script>
(function(){
  var rng = document.getElementById('doseRange');
  var dVal = document.getElementById('doseVal');
  var out = document.getElementById('pourOut');
  var bal = 'sweet';
  function calc(){
    var g = Number(rng.value);
    dVal.textContent = g + 'g';
    var tot = g * 15;
    var p40 = Math.round(tot * 0.4);
    var p1 = bal === 'sweet' ? Math.round(p40 * 0.42) : Math.round(p40 * 0.58);
    var p2 = p40 - p1;
    var p345 = Math.round((tot - p40) / 3);
    out.innerHTML =
      '<div class="stat-item"><span class="stat-val">' + tot + 'g</span><span class="stat-lbl">Total Water (90°C)</span></div>' +
      '<div class="stat-item"><span class="stat-val">' + p1 + 'g</span><span class="stat-lbl">Pour 1 (0:00)</span></div>' +
      '<div class="stat-item"><span class="stat-val">' + (p1 + p2) + 'g</span><span class="stat-lbl">Pour 2 (0:45)</span></div>' +
      '<div class="stat-item"><span class="stat-val">' + (p40 + p345) + 'g</span><span class="stat-lbl">Pour 3 (1:30)</span></div>' +
      '<div class="stat-item"><span class="stat-val">' + (p40 + p345 * 2) + 'g</span><span class="stat-lbl">Pour 4 (2:15)</span></div>' +
      '<div class="stat-item"><span class="stat-val">' + tot + 'g</span><span class="stat-lbl">Pour 5 (3:00)</span></div>';
  }
  rng.addEventListener('input', calc);
  Array.from(document.querySelectorAll('[data-bal]')).forEach(function(b){
    b.addEventListener('click', function(){
      bal = b.dataset.bal;
      Array.from(document.querySelectorAll('[data-bal]')).forEach(function(x){ x.classList.toggle('active', x === b); });
      calc();
    });
  });
  calc();
})();
</script>"""
    return html, script


def render_p09_rain(ctx):
    imgs = ctx["series"]["rain"]
    caps = [f"Tokyo Rain · Frame {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galRain")


def render_p10_commuters(ctx):
    imgs = ctx["series"]["commuters"]
    caps = [f"On Their Way · Frame {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galCommuters")


def render_p11_quiet(ctx):
    imgs = ctx["series"]["quiet"]
    caps = [f"Quiet Tokyo · Diptych {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galQuiet")


def render_p12_bkk_showers(ctx):
    b = ctx["latte_city"]["by_bangkok_name"]
    imgs = [
        ctx["cdn"].get("hero/bangkok-rain.jpg", ""),
        ctx["cdn"].get("luts/01_Kissaten_Warm_after.jpg", ""),
        b["WWAPORTAL"]["photo"],
        b["Hacking Coffee Flagship"]["photo"],
        b["The First Espresso Roaster"]["photo"],
        b["Ceresia Coffee Roasters"]["photo"],
        b["Piccolo Vicolo"]["photo"],
        b["Song Wat Coffee Roasters"]["photo"],
    ]
    caps = [
        "Sarnies Bangkok in the rain",
        "Ceresia Coffee Roasters interior",
        "WWAPORTAL · Stainless tray & Dirty Patagonia",
        "Hacking Coffee Flagship · Lat Phrao",
        "The First Espresso Roaster · Din Daeng",
        "Ceresia Coffee Roasters · Phrom Phong",
        "Piccolo Vicolo · Ratchathewi",
        "Song Wat Coffee Roasters · Chinatown",
    ]
    return render_gallery_module(imgs, caps, "galBkk")


def render_p13_one_lens(ctx):
    t = ctx["latte_city"]["by_tokyo_name"]
    picks = [
        "Leaves Coffee Roasters",
        "Nadoya no Katte",
        "Glitch Coffee & Roasters",
        "Philocoffea Omotesando",
        "Fuglen Tokyo",
        "Light Up Coffee",
        "Porta Coffee Stand",
        "MAME Tokyo",
        "Little Nap Coffee Stand",
        "Up to You Coffee",
        "Geshary Coffee",
        "Roar Coffee",
    ]
    imgs = [t[n]["photo"] for n in picks]
    caps = [f"{n} · {t[n]['area']}, Tokyo · {t[n]['order']}" for n in picks]
    return render_gallery_module(imgs, caps, "galZ50")


def render_p14_night_edit(ctx):
    steps = ctx["series"]["edit_steps"]
    labels = [
        ("00 Raw", "Straight off Nikon Z50 II before cropping or balancing."),
        ("01 Crop", "Straightened verticals and tightened framing on the street corner."),
        ("02 White Balance", "Cooled warm sodium streetlights to clean neutral night tones."),
        ("03 Sky & Road Mask", "Isolated sky and wet asphalt for controlled contrast."),
        ("04 Darker Sky & Road", "Pulled down sky and road exposure so lit windows pop."),
        ("05 Film Look", "Added subtle film curve, muted greens, and gentle highlight roll-off."),
        ("06 Final", "Final micro-contrast and grain pass for export."),
    ]
    btns = "".join(
        f'<button class="fbtn{" active" if i == 6 else ""}" data-es="{i}">{escape(lbl)}</button>'
        for i, (lbl, _) in enumerate(labels)
    )
    imgs = "".join(
        f'<img class="es-img{" active" if i == 6 else ""}" data-esimg="{i}" src="{escape(src)}" alt="{escape(labels[i][0])}">'
        for i, src in enumerate(steps)
    )
    notes_json = json.dumps([d for _, d in labels])
    html = f"""
<div class="pill-bar" id="esBtns">{btns}</div>
<div class="scrubber-stage" id="esStage">{imgs}</div>
<div class="stage-controls" style="background:var(--surface);border-color:var(--line);color:var(--ink);">
  <p id="esDesc" style="margin:0;font-size:14px;color:var(--muted);">{escape(labels[6][1])}</p>
  <div style="display:flex;gap:10px;align-items:center;">
    <input type="range" id="esRange" min="0" max="6" value="6" aria-label="Edit step">
    <button class="btn subtle" type="button" id="esHold" style="padding:7px 12px;font-size:12.5px;">Hold for Raw</button>
  </div>
</div>
"""
    script = f"""<script>
(function(){{
  var notes = {notes_json};
  var btns = Array.from(document.querySelectorAll('#esBtns [data-es]'));
  var imgs = Array.from(document.querySelectorAll('#esStage [data-esimg]'));
  var desc = document.getElementById('esDesc');
  var rng = document.getElementById('esRange');
  var hold = document.getElementById('esHold');
  var cur = 6;
  function go(i){{
    cur = Math.max(0, Math.min(6, i));
    btns.forEach(function(b){{ b.classList.toggle('active', Number(b.dataset.es) === cur); }});
    imgs.forEach(function(im){{ im.classList.toggle('active', Number(im.dataset.esimg) === cur); }});
    desc.textContent = notes[cur];
    rng.value = cur;
  }}
  btns.forEach(function(b){{ b.addEventListener('click', function(){{ go(Number(b.dataset.es)); }}); }});
  rng.addEventListener('input', function(){{ go(Number(rng.value)); }});
  hold.addEventListener('pointerdown', function(){{ imgs.forEach(function(im){{ im.classList.toggle('active', im.dataset.esimg === '0'); }}); }});
  ['pointerup','pointerleave','pointercancel'].forEach(function(ev){{
    hold.addEventListener(ev, function(){{ go(cur); }});
  }});
}})();
</script>"""
    return html, script


def render_p15_cameras(ctx):
    z50 = ctx["cdn"].get("luts/01_Kissaten_Warm_after.jpg", "")
    p4p = ctx["cdn"].get("luts/pocket4p_after.jpg", "")
    scenarios = [
        ("counter", "Tight Café Counter", "DJI Osmo Pocket 4 Pro", "Tiny footprint, silent gimbal, zero awkwardness at small 6-seat Tokyo bars.", p4p),
        ("stills", "Overhead Latte Stills", "Nikon Z50 II", "14-bit RAW files make white-balancing warm wooden tables effortless.", z50),
        ("rain", "Rainy Night Streets", "Nikon Z50 II", "Larger APS-C sensor holds clean shadows and neon highlights.", ctx["cdn"].get("hero/tokyo-night.jpg", "")),
        ("walk", "Walking B-Roll", "DJI Osmo Pocket 4 Pro", "Built-in 3-axis stabilization without carrying a heavy rig.", p4p),
    ]
    tabs = "".join(
        f'<button class="fbtn{" active" if i == 0 else ""}" data-sc="{k}">{escape(lbl)}</button>'
        for i, (k, lbl, _, _, _) in enumerate(scenarios)
    )
    data = json.dumps({k: {"winner": w, "why": why, "img": img} for k, _, w, why, img in scenarios})
    html = f"""
<div class="pill-bar">{tabs}</div>
<div class="gear-hero" style="margin-top:12px;">
  <div class="gear-hero-in">
    <span class="kicker">Winner For This Shot</span>
    <h2 id="scWin" style="margin:4px 0 8px;">DJI Osmo Pocket 4 Pro</h2>
    <p id="scWhy" style="margin:0;color:var(--muted);">Tiny footprint, silent gimbal, zero awkwardness at small 6-seat Tokyo bars.</p>
  </div>
  <img id="scImg" src="{escape(p4p)}" alt="Camera comparison frame">
</div>
"""
    script = f"""<script>
(function(){{
  var d = {data};
  var btns = Array.from(document.querySelectorAll('[data-sc]'));
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      var item = d[b.dataset.sc];
      btns.forEach(function(x){{ x.classList.toggle('active', x === b); }});
      document.getElementById('scWin').textContent = item.winner;
      document.getElementById('scWhy').textContent = item.why;
      document.getElementById('scImg').src = item.img;
    }});
  }});
}})();
</script>"""
    return html, script


def render_p16_wb_lattes(ctx):
    lc = ctx["latte_city"]
    picks = [
        lc["by_tokyo_name"]["Leaves Coffee Roasters"],
        lc["by_tokyo_name"]["Glitch Coffee & Roasters"],
        lc["by_tokyo_name"]["Nadoya no Katte"],
        lc["by_bangkok_name"]["WWAPORTAL"],
        lc["by_bangkok_name"]["Hacking Coffee Flagship"],
        lc["by_bangkok_name"]["The First Espresso Roaster"],
    ]
    cards = []
    for c in picks:
        cards.append(f"""
  <div class="wb-card">
    <div class="lc-tile wb-stage" style="padding:8%;">
      <img class="wb-img" src="{escape(c['card'])}" data-cut="{escape(c['card'])}" data-full="{escape(c['photo'])}" alt="{escape(c['name'])}" loading="lazy">
    </div>
    <div style="margin-top:8px;"><strong>{escape(c['name'])}</strong><div class="mono" style="font-size:12px;color:var(--muted);">{escape(c['city'])}</div></div>
  </div>
""")
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-wbm="cut">Overhead Cutouts (Neutral)</button>
  <button class="fbtn" data-wbm="full">Full Table Photos (RAW Balanced)</button>
</div>
<div class="wb-grid">{"".join(cards)}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-wbm]'));
  var imgs = Array.from(document.querySelectorAll('.wb-img'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var m = b.dataset.wbm;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      imgs.forEach(function(im){
        im.src = im.dataset[m];
        im.style.objectFit = m === 'full' ? 'cover' : 'contain';
        im.closest('.wb-stage').style.padding = m === 'full' ? '0' : '8%';
      });
    });
  });
})();
</script>"""
    return html, script


def render_p17_packing(ctx):
    items = [
        ("Camera", "Nikon Z50 II + prime lens", "Main 10-bit N-Log camera and overhead latte RAW stills."),
        ("Camera", "DJI Osmo Pocket 4 Pro", "Compact gimbal for tight café bars and walking B-roll."),
        ("Storage", "Samsung T9 Portable SSD", "Nightly card offload inside capsule pods."),
        ("Audio", "Maono PD200W Mic", "Clean voiceover recording back at base."),
        ("Carry", "One minimalist travel backpack", "Fits underbed capsule storage without checking a bag."),
        ("Connectivity", "Japan / Thailand eSIM", "Activated before landing for Google Maps and Mobile Suica."),
        ("Finance", "Wise card + ¥10,000 cash", "Covers 90% card shops plus cash-only gems like Leaves."),
        ("Capsule", "Earplugs + compact cable pouch", "Essential for accordion-curtain cabins like First Cabin."),
    ]
    return render_checklist_module(items, "th_packing_v1", "Packed")


def render_p18_filming_solo(ctx):
    items = [
        ("Shot 01", "Approach & Exterior", "Hold 8 seconds outside the sign or doorway before stepping in."),
        ("Shot 02", "Interior & Counter", "Wide frame of the room and menu board; keep strangers' faces out."),
        ("Shot 03", "Grind & Pour", "Ask permission first; 4 seconds of extraction or milk steaming."),
        ("Shot 04", "Overhead Cup Still", "Straight down on the Nikon Z50 II for Latte City archive."),
        ("Shot 05", "First Sip", "Quiet reaction clip at the counter, no talking-head performance."),
        ("Shot 06", "10-Second Note", "Write bean, milk, price, and verdict on phone immediately after leaving."),
    ]
    return render_checklist_module(items, "th_filming_v1", "Shots Captured")


def render_p19_capsules(ctx):
    stays = [
        ("millennials", "The Millennials Shibuya", "$75/night · 8 nights", "3 m² SmartPod, 120 cm Serta bed, best lounge and Shibuya walkability.", "overall,lounge", "/go/millennials-shibuya"),
        ("firstcabin", "First Cabin Ichigaya", "$47/night · 4 nights", "Standing business-class cabin, 4 subway lines, nightly indoor onsen. Accordion curtain lets sound in.", "onsen,central", "/go/first-cabin-ichigaya"),
        ("resol", "Resol Poshtel Asakusa", "$41/night · 3 nights", "Clean East Tokyo base 5 min from Tawaramachi; great for Allpress and Kuramae mornings.", "budget", "/go/resol-asakusa"),
    ]
    cards = "".join(f"""
  <div class="note-card cap-c" data-tags="{tags}">
    <div class="product-top"><h3>{escape(name)}</h3><span class="mono" style="font-size:13px;font-weight:600;">{escape(price)}</span></div>
    <p style="margin:8px 0 12px;font-size:14px;color:var(--muted);">{escape(desc)}</p>
    <a class="btn subtle" href="{escape(url)}" target="_blank" rel="noopener">Check Agoda &#8599;</a>
  </div>
""" for _, name, price, desc, tags, url in stays)
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-cp="all">All 3 Capsules</button>
  <button class="fbtn" data-cp="overall">Best Overall</button>
  <button class="fbtn" data-cp="budget">Best Budget ($41/n)</button>
  <button class="fbtn" data-cp="onsen">Indoor Onsen</button>
</div>
<div id="capList">{cards}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-cp]'));
  var cards = Array.from(document.querySelectorAll('.cap-c'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var k = b.dataset.cp;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      cards.forEach(function(c){
        var hit = k === 'all' || c.dataset.tags.indexOf(k) !== -1;
        c.style.opacity = hit ? '1' : '0.38';
        c.style.borderColor = (hit && k !== 'all') ? 'var(--ink)' : 'var(--line)';
      });
    });
  });
})();
</script>"""
    return html, script


def render_p20_budget_calc(ctx):
    html = """
<div class="calc-grid">
  <div class="note-card">
    <p class="kicker">Adjust Your Trip</p>
    <div style="display:flex;flex-direction:column;gap:14px;margin-top:12px;">
      <label class="mono" style="font-size:13px;">Nights: <strong id="cNightsVal">15</strong>
        <input type="range" id="cNights" min="5" max="21" value="15" style="width:100%;margin-top:4px;">
      </label>
      <div>
        <div class="mono" style="font-size:12px;color:var(--muted);margin-bottom:6px;">STAY STYLE</div>
        <div class="pill-bar" style="margin:0;">
          <button class="fbtn" data-stay="41">Budget Pod ($41/n)</button>
          <button class="fbtn active" data-stay="60">My 3-Capsule Mix ($60/n)</button>
          <button class="fbtn" data-stay="125">Business Hotel ($125/n)</button>
        </div>
      </div>
      <label class="mono" style="font-size:13px;">Specialty Cafés / Day: <strong id="cCafesVal">2</strong>
        <input type="range" id="cCafes" min="1" max="4" value="2" style="width:100%;margin-top:4px;">
      </label>
      <label style="display:flex;gap:8px;align-items:center;font-size:14px;cursor:pointer;">
        <input type="checkbox" id="cExempt"> Visa-exempt passport (save $67)
      </label>
    </div>
  </div>
  <div class="receipt-paper">
    <div class="rc-head"><strong>ESTIMATED TOKYO TRIP</strong></div>
    <div class="rc-row"><span>Lodging</span><span id="eStay">$900</span></div>
    <div class="rc-row"><span>Specialty Cafés</span><span id="eCoffee">$360</span></div>
    <div class="rc-row"><span>Meals &amp; Snacks</span><span id="eFood">$360</span></div>
    <div class="rc-row"><span>Trains, eSIM &amp; Transfers</span><span id="eTrans">$377</span></div>
    <div class="rc-row"><span>Flights + Visa</span><span id="eFly">$301</span></div>
    <div class="rc-row total"><span>ESTIMATED TOTAL</span><span id="eTot">$2,298</span></div>
    <div class="mono" style="font-size:12px;color:var(--muted);margin-top:8px;" id="eDay">~$153 / day</div>
  </div>
</div>
"""
    script = """<script>
(function(){
  var nEl = document.getElementById('cNights');
  var cEl = document.getElementById('cCafes');
  var exEl = document.getElementById('cExempt');
  var stayRate = 60;
  function calc(){
    var n = Number(nEl.value);
    var c = Number(cEl.value);
    document.getElementById('cNightsVal').textContent = n;
    document.getElementById('cCafesVal').textContent = c;
    var stay = n * stayRate;
    var coffee = n * c * 12;
    var food = n * 24;
    var trans = Math.round(160 + n * 14.5);
    var fly = exEl.checked ? 234 : 301;
    var tot = stay + coffee + food + trans + fly;
    document.getElementById('eStay').textContent = '$' + stay.toLocaleString();
    document.getElementById('eCoffee').textContent = '$' + coffee.toLocaleString();
    document.getElementById('eFood').textContent = '$' + food.toLocaleString();
    document.getElementById('eTrans').textContent = '$' + trans.toLocaleString();
    document.getElementById('eFly').textContent = '$' + fly.toLocaleString();
    document.getElementById('eTot').textContent = '$' + tot.toLocaleString();
    document.getElementById('eDay').textContent = '~$' + Math.round(tot / n) + ' / day';
  }
  [nEl, cEl, exEl].forEach(function(el){ el.addEventListener('input', calc); el.addEventListener('change', calc); });
  Array.from(document.querySelectorAll('[data-stay]')).forEach(function(b){
    b.addEventListener('click', function(){
      stayRate = Number(b.dataset.stay);
      Array.from(document.querySelectorAll('[data-stay]')).forEach(function(x){ x.classList.toggle('active', x === b); });
      calc();
    });
  });
  calc();
})();
</script>"""
    return html, script


def render_p21_trip_log(ctx):
    days = [
        ("Aug 28", "Resol Asakusa", "Up to You Coffee", "Arrival day. Dropped backpack at Resol and caught a 1-hour counter seat in Kappabashi."),
        ("Aug 29", "Resol Asakusa", "Allpress Kiyosumi, ARiSE", "Caught Allpress on its final weekend before relocating to Nagano."),
        ("Aug 30", "Resol Asakusa", "Koffee Mameya Kakeru, Leaves Coffee Roasters", "¥10,000 coffee omakase and my favorite ¥800 latte on the very same day."),
        ("Aug 31", "First Cabin Ichigaya", "Akha Ama Kagurazaka", "Transferred from Asakusa to Ichigaya; quiet Thai-bean spot 10 min from the station."),
        ("Sep 01", "First Cabin Ichigaya", "Glitch Jimbocho, Paddlers Hatagaya", "Melon Milan latte at Glitch; crisp hot dog at Paddlers."),
        ("Sep 02", "First Cabin Ichigaya", "MAME Sendagaya, Single O, Apollon's Gold", "Pivoted route mid-day after On a Slow Boat To turned out closed."),
        ("Sep 03", "First Cabin Ichigaya", "Vannelli, Connel, Philocoffea, Nozy", "Skipped KURO MAME due to perfume; lunch at AFURI, dinner at Tsunahachi annex."),
        ("Sep 04", "Millennials Shibuya", "Acid Coffee, Nadoya no Katte", "Checked out 10:00, walked West Shibuya (no Uber), cherry latte in Nadoya's garden."),
        ("Sep 05", "Millennials Shibuya", "Fuglen Tokyo, Little Nap, Verve", "Tomigaya and Yoyogi Park walking morning."),
        ("Sep 06", "Millennials Shibuya", "Geshary, ROAR Ginza, TWOMARU", "Ginza walking loop; skipped dark-roast l'Ambre by choice."),
        ("Sep 07", "Millennials Shibuya", "Onibus Nakameguro, Daikanyama", "Nakameguro walk and stationery stop at Traveler's Factory."),
        ("Sep 08", "Millennials Shibuya", "Coffee AMP, Porta Coffee Stand", "Off-list Koenji finds plus vintage shopping."),
        ("Sep 09", "Millennials Shibuya", "About Life Coffee Brewers, Light Up", "West Tokyo wrap-up near Shibuya and Kichijoji."),
    ]
    rows = "".join(f"""
  <div class="loop-row tl-r" data-base="{escape(base)}">
    <span class="mono" style="font-size:12px;color:var(--accent);white-space:nowrap;">{escape(dt)}</span>
    <div>
      <strong>{escape(stops)}</strong>
      <div style="font-size:13.5px;color:var(--muted);margin-top:3px;">{escape(note)}</div>
    </div>
    <span class="fmt">{escape(base)}</span>
  </div>
""" for dt, base, stops, note in days)
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-tb="all">All Days</button>
  <button class="fbtn" data-tb="Resol Asakusa">Resol Asakusa</button>
  <button class="fbtn" data-tb="First Cabin Ichigaya">First Cabin Ichigaya</button>
  <button class="fbtn" data-tb="Millennials Shibuya">Millennials Shibuya</button>
</div>
<div class="loop-list">{rows}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-tb]'));
  var rows = Array.from(document.querySelectorAll('.tl-r'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var k = b.dataset.tb;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      rows.forEach(function(r){ r.style.display = (k === 'all' || r.dataset.base === k) ? '' : 'none'; });
    });
  });
})();
</script>"""
    return html, script


def render_p22_solo_survival(ctx):
    items = [
        ("Before Flight", "Install eSIM before boarding", "Land at Narita online in two minutes for Maps and transit."),
        ("Transit", "Add Mobile Suica to Apple Wallet", "Load ¥5,000 upfront; skip paper tickets and rail passes for Tokyo."),
        ("Money", "Pull ¥10,000 to ¥20,000 at 7-Bank ATM", "Needed for cash-only cafés like Leaves and Philocoffea."),
        ("Luggage", "Confirm early bag drop", "The Millennials holds bags from 07:00 on check-in day."),
        ("Transit", "Skip Ubers across central Tokyo", "My Ichigaya to Shibuya Uber cost ¥3,579 ($24) and took longer than the train."),
        ("Cafés", "Check Instagram stories before walking", "Hours shift and small shops close without updating Google Maps."),
    ]
    return render_checklist_module(items, "th_solo_survival_v1", "Ready")


def render_p23_tokyo_vs_bkk_solo(ctx):
    cats = [
        ("cost", "Daily Cost", "~$153 / day (capsules + 32 cafés)", "~$65 to $95 / day (hotels + ฿80–฿175 cafés)"),
        ("coffee", "Coffee Culture", "Ultra-precise light roasts, tiny counters, rare Geisha flights.", "Creative dirty lattes, huge design-forward roasteries, great value."),
        ("transit", "Getting Around", "Flawless trains and walkable loops; zero need for taxis.", "BTS for Sukhumvit/Ari; Grab bikes or cars for Lat Phrao and Chinatown."),
        ("work", "Working Remotely", "Strict seating limits; best at Connel, Verve, or capsule lounges.", "Effortless; spacious tables and fast Wi-Fi at Ceresia, Hacking, Poony Poony."),
        ("pace", "Solo Pace", "Quiet, orderly, meditative early mornings.", "Warm, energetic, late-night street food and afternoon café refuge."),
    ]
    tabs = "".join(
        f'<button class="fbtn{" active" if i == 0 else ""}" data-vs="{k}">{escape(lbl)}</button>'
        for i, (k, lbl, _, _) in enumerate(cats)
    )
    data = json.dumps({k: {"t": t, "b": b} for k, _, t, b in cats})
    html = f"""
<div class="pill-bar">{tabs}</div>
<div class="vs-grid">
  <div class="note-card"><p class="kicker">Tokyo</p><p id="vsT" style="margin:6px 0 0;font-size:15px;">{escape(cats[0][2])}</p></div>
  <div class="note-card"><p class="kicker">Bangkok</p><p id="vsB" style="margin:6px 0 0;font-size:15px;">{escape(cats[0][3])}</p></div>
</div>
"""
    script = f"""<script>
(function(){{
  var d = {data};
  var btns = Array.from(document.querySelectorAll('[data-vs]'));
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      var item = d[b.dataset.vs];
      btns.forEach(function(x){{ x.classList.toggle('active', x === b); }});
      document.getElementById('vsT').textContent = item.t;
      document.getElementById('vsB').textContent = item.b;
    }});
  }});
}})();
</script>"""
    return html, script


def render_p24_cafe_finder(ctx):
    tokyo = ctx["tokyo"]
    lc = ctx["latte_city"]["by_tokyo_name"]
    payload = []
    for c in tokyo:
        m = lc.get(c["name"])
        payload.append({
            "name": c["name"],
            "loop": c["loop"],
            "station": c.get("station_code", "") + " " + c["neighborhood"],
            "price": c["price_jpy"],
            "tier": c.get("tier", ""),
            "cash": bool(c.get("cash_only")),
            "order": c["order"],
            "verdict": c["verdict"],
            "maps": c["maps_url"],
            "url": m["url"] if m else "",
            "card": m["card"] if m else "",
        })
    html = """
<div class="note-card">
  <div style="display:flex;flex-direction:column;gap:14px;">
    <div>
      <div class="mono" style="font-size:11.5px;color:var(--muted);margin-bottom:6px;">1 · WHAT MATTERS MOST?</div>
      <div class="pill-bar" style="margin:0;">
        <button class="fbtn active" data-fg="vibe" data-fv="top">Top Picks Only</button>
        <button class="fbtn" data-fg="vibe" data-fv="any">Hidden Gems Too</button>
      </div>
    </div>
    <div>
      <div class="mono" style="font-size:11.5px;color:var(--muted);margin-bottom:6px;">2 · BUDGET PER STOP</div>
      <div class="pill-bar" style="margin:0;">
        <button class="fbtn active" data-fg="bud" data-fv="all">Any Price</button>
        <button class="fbtn" data-fg="bud" data-fv="under1200">Under ¥1,200</button>
        <button class="fbtn" data-fg="bud" data-fv="splurge">Splurge Worthy</button>
      </div>
    </div>
    <div>
      <div class="mono" style="font-size:11.5px;color:var(--muted);margin-bottom:6px;">3 · CARD OR CASH</div>
      <div class="pill-bar" style="margin:0;">
        <button class="fbtn active" data-fg="pay" data-fv="any">Either</button>
        <button class="fbtn" data-fg="pay" data-fv="card">Card Only (No Cash)</button>
      </div>
    </div>
  </div>
</div>
<div class="cmp-grid" id="finderOut" style="margin-top:18px;"></div>
"""
    script = f"""<script>
(function(){{
  var cafes = {json.dumps(payload)};
  var st = {{vibe:'top', bud:'all', pay:'any'}};
  var out = document.getElementById('finderOut');
  function run(){{
    var list = cafes.filter(function(c){{
      if (st.vibe === 'top' && c.tier !== 'top') return false;
      if (st.bud === 'under1200' && c.price > 1200) return false;
      if (st.bud === 'splurge' && c.price < 1800) return false;
      if (st.pay === 'card' && c.cash) return false;
      return true;
    }});
    if (!list.length) list = cafes.slice(0, 3);
    out.innerHTML = list.slice(0, 3).map(function(c){{
      var img = c.card ? '<img class="row-cup" src="' + c.card + '" alt="" width="56" height="56">' : '<span class="row-cup-empty">¥</span>';
      var lcA = c.url ? '<a class="text-link" style="font-size:12.5px;color:var(--accent);" href="' + c.url + '" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>' : '';
      return '<div class="note-card" style="margin:0;">' +
        '<div style="display:flex;gap:12px;align-items:center;">' + img +
        '<div><strong>' + c.name + '</strong><div class="mono" style="font-size:12px;color:var(--muted);">' + c.station + ' · ¥' + c.price.toLocaleString() + '</div></div></div>' +
        '<p style="margin:10px 0 8px;font-size:14px;"><strong>Order:</strong> ' + c.order + '</p>' +
        '<p style="margin:0 0 12px;font-size:13.5px;color:var(--muted);">' + c.verdict + '</p>' +
        '<div style="display:flex;gap:14px;">' + lcA + '<a class="text-link" style="font-size:12.5px;" href="' + c.maps + '" target="_blank" rel="noopener">Maps &rarr;</a></div>' +
        '</div>';
    }}).join('');
  }}
  Array.from(document.querySelectorAll('[data-fg]')).forEach(function(b){{
    b.addEventListener('click', function(){{
      var g = b.dataset.fg;
      st[g] = b.dataset.fv;
      Array.from(document.querySelectorAll('[data-fg="' + g + '"]')).forEach(function(x){{ x.classList.toggle('active', x === b); }});
      run();
    }});
  }});
  run();
}})();
</script>"""
    return html, script


def render_p25_guess_price(ctx):
    lc = ctx["latte_city"]
    rounds = []
    picks = [
        ("tokyo", "Leaves Coffee Roasters", 800, "¥", [600, 800, 1200, 1600]),
        ("bangkok", "The First Espresso Roaster", 80, "฿", [80, 120, 160, 210]),
        ("tokyo", "Glitch Coffee & Roasters", 1200, "¥", [700, 950, 1200, 1800]),
        ("bangkok", "WWAPORTAL", 175, "฿", [100, 140, 175, 240]),
        ("bangkok", "Hacking Coffee Flagship", 85, "฿", [85, 130, 170, 220]),
        ("tokyo", "Philocoffea Omotesando", 1150, "¥", [750, 950, 1150, 1500]),
        ("tokyo", "Nadoya no Katte", 1300, "¥", [800, 1050, 1300, 1900]),
        ("bangkok", "Ceresia Coffee Roasters", 160, "฿", [95, 130, 160, 210]),
        ("tokyo", "Fuglen Tokyo", 860, "¥", [650, 860, 1100, 1400]),
        ("bangkok", "Poony Poony Coffee", 100, "฿", [100, 145, 180, 230]),
        ("tokyo", "Light Up Coffee", 680, "¥", [680, 900, 1200, 1500]),
        ("bangkok", "La Cabra", 170, "฿", [110, 140, 170, 220]),
    ]
    for city, name, ans, sym, opts in picks:
        item = lc["by_tokyo_name"][name] if city == "tokyo" else lc["by_bangkok_name"][name]
        rounds.append({
            "name": item["name"],
            "city": item["city"],
            "order": item["order"],
            "card": item["card"],
            "url": item["url"],
            "ans": ans,
            "sym": sym,
            "opts": opts,
        })
    html = """
<div class="game-box" id="gameBox">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
    <span class="mono" style="font-size:12px;color:var(--muted);" id="gRound">CUP 1 / 12</span>
    <span class="mono" style="font-size:13px;font-weight:600;" id="gScore">SCORE: 0</span>
  </div>
  <div class="game-stage">
    <div class="lc-tile" style="max-width:240px;margin:0 auto;padding:12%;">
      <img id="gImg" src="" alt="" width="480" height="480">
    </div>
    <h2 id="gName" style="margin:14px 0 4px;font-size:28px;"></h2>
    <div id="gMeta" class="mono" style="font-size:12.5px;color:var(--muted);"></div>
    <div class="pill-bar" id="gOpts" style="justify-content:center;margin:18px 0 12px;"></div>
    <div id="gResult" class="mono" style="font-size:13px;min-height:22px;"></div>
    <div style="margin-top:14px;display:flex;justify-content:center;gap:12px;">
      <a class="text-link" id="gLink" href="#" target="_blank" rel="noopener">View on Latte City &#8599;</a>
      <button class="btn ink" type="button" id="gNext" hidden>Next Cup &rarr;</button>
    </div>
  </div>
</div>
"""
    script = f"""<script>
(function(){{
  var rounds = {json.dumps(rounds)};
  var idx = 0, score = 0, locked = false;
  var gRound = document.getElementById('gRound');
  var gScore = document.getElementById('gScore');
  var gImg = document.getElementById('gImg');
  var gName = document.getElementById('gName');
  var gMeta = document.getElementById('gMeta');
  var gOpts = document.getElementById('gOpts');
  var gRes = document.getElementById('gResult');
  var gLink = document.getElementById('gLink');
  var gNext = document.getElementById('gNext');

  function show(){{
    if (idx >= rounds.length) {{
      gRound.textContent = 'FINISHED';
      gName.textContent = 'You scored ' + score + ' / ' + rounds.length;
      gMeta.textContent = 'Every price comes from real Tokyo & Bangkok café receipts.';
      gOpts.innerHTML = '';
      gRes.textContent = '';
      gLink.href = 'https://cafe.ejmercado.com';
      gLink.textContent = 'Explore all 51 cups on Latte City ↗';
      gNext.textContent = 'Play Again';
      gNext.hidden = false;
      return;
    }}
    locked = false;
    var r = rounds[idx];
    gRound.textContent = 'CUP ' + (idx + 1) + ' / ' + rounds.length;
    gScore.textContent = 'SCORE: ' + score;
    gImg.src = r.card;
    gImg.alt = r.order + ' at ' + r.name;
    gName.textContent = r.name;
    gMeta.textContent = r.city + ' · ' + r.order;
    gRes.textContent = '';
    gLink.href = r.url;
    gLink.textContent = 'View on Latte City ↗';
    gNext.textContent = idx === rounds.length - 1 ? 'See Final Score' : 'Next Cup →';
    gNext.hidden = true;
    gOpts.innerHTML = r.opts.map(function(v){{
      return '<button class="btn subtle" type="button" data-pick="' + v + '">' + r.sym + v.toLocaleString() + '</button>';
    }}).join('');
    Array.from(gOpts.querySelectorAll('button')).forEach(function(b){{
      b.addEventListener('click', function(){{
        if (locked) return;
        locked = true;
        var val = Number(b.dataset.pick);
        if (val === r.ans) {{
          score++;
          gScore.textContent = 'SCORE: ' + score;
          gRes.textContent = 'Spot on! Real receipt: ' + r.sym + r.ans.toLocaleString();
          gRes.style.color = 'var(--accent)';
        }} else {{
          gRes.textContent = 'Actual price: ' + r.sym + r.ans.toLocaleString();
          gRes.style.color = 'var(--ink)';
        }}
        gNext.hidden = false;
      }});
    }});
  }}
  gNext.addEventListener('click', function(){{
    if (idx >= rounds.length) {{ idx = 0; score = 0; }}
    else idx++;
    show();
  }});
  show();
}})();
</script>"""
    return html, script


def render_p26_saigon(ctx):
    items = [
        ("Roasteries", "District 1 & 3 Specialty Shortlist", "Tracking light-roast Vietnamese Arabica and Liberica roasters before Jan 2027."),
        ("Phin & Egg", "Traditional Phin & Ca Phe Trung", "Testing classic alleys alongside modern specialty bars."),
        ("Work Spots", "Quiet Morning Work Cafés", "Looking for natural-light rooms with power and good milk drinks."),
        ("Logistics", "Ho Chi Minh City Transit & Stays", "Comparing District 1, District 3, and Thao Dien as solo bases."),
    ]
    rows = "".join(f"""
  <div class="loop-row sg-r" data-cat="{escape(cat)}">
    <span class="fmt">{escape(cat)}</span>
    <div><strong>{escape(title)}</strong><div style="font-size:13.5px;color:var(--muted);margin-top:3px;">{escape(note)}</div></div>
    <span class="mono" style="font-size:11.5px;color:var(--muted);">JAN 2027</span>
  </div>
""" for cat, title, note in items)
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" data-sg="all">All Notes</button>
  <button class="fbtn" data-sg="Roasteries">Roasteries</button>
  <button class="fbtn" data-sg="Phin &amp; Egg">Phin &amp; Egg</button>
  <button class="fbtn" data-sg="Work Spots">Work Spots</button>
  <button class="fbtn" data-sg="Logistics">Logistics</button>
</div>
<div class="loop-list">{rows}</div>
"""
    script = """<script>
(function(){
  var btns = Array.from(document.querySelectorAll('[data-sg]'));
  var rows = Array.from(document.querySelectorAll('.sg-r'));
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var k = b.dataset.sg;
      btns.forEach(function(x){ x.classList.toggle('active', x === b); });
      rows.forEach(function(r){ r.style.display = (k === 'all' || r.dataset.cat === k) ? '' : 'none'; });
    });
  });
})();
</script>"""
    return html, script


RENDERERS = {
    "tokyo-walking-loops": render_p01_walking_loops,
    "viral-tokyo-cafes": render_p02_viral_cafes,
    "tokyo-cafe-mistakes": render_p03_mistakes,
    "tokyo-vs-bangkok-coffee": render_p04_tokyo_vs_bkk_coffee,
    "bangkok-dirty-lattes": render_p05_bkk_dirty,
    "laptop-cafes-asia": render_p06_laptop_cafes,
    "how-to-order-coffee-tokyo": render_p07_how_to_order,
    "tokyo-coffee-at-home": render_p08_coffee_at_home,
    "tokyo-in-the-rain": render_p09_rain,
    "on-their-way": render_p10_commuters,
    "quiet-tokyo": render_p11_quiet,
    "bangkok-between-showers": render_p12_bkk_showers,
    "one-lens-z50ii": render_p13_one_lens,
    "tokyo-night-edit": render_p14_night_edit,
    "z50ii-vs-pocket4p": render_p15_cameras,
    "white-balancing-lattes": render_p16_wb_lattes,
    "one-backpack-packing": render_p17_packing,
    "filming-solo-quietly": render_p18_filming_solo,
    "tokyo-capsule-hotels": render_p19_capsules,
    "japan-budget-calculator": render_p20_budget_calc,
    "tokyo-15-day-log": render_p21_trip_log,
    "tokyo-solo-survival": render_p22_solo_survival,
    "tokyo-vs-bangkok-solo": render_p23_tokyo_vs_bkk_solo,
    "tokyo-cafe-finder": render_p24_cafe_finder,
    "guess-the-price": render_p25_guess_price,
    "saigon-2027-notebook": render_p26_saigon,
}


def render_all_posts(dist_dir, page_shell_fn, ctx):
    catalog = get_catalog(ctx)
    p_dir = Path(dist_dir) / "p"
    p_dir.mkdir(parents=True, exist_ok=True)
    n = len(catalog)
    for idx, meta in enumerate(catalog):
        prev_meta = catalog[(idx - 1) % n]
        next_meta = catalog[(idx + 1) % n]
        inner_html, script_html = RENDERERS[meta["slug"]](ctx)
        html = post_shell(meta, prev_meta, next_meta, inner_html, script_html, page_shell_fn, ctx["links"])
        (p_dir / f"{meta['slug']}.html").write_text(html, encoding="utf-8")
    return catalog
