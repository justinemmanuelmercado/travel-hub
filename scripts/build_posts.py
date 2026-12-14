from html import escape
import json
from pathlib import Path

RETIRED_POST_REDIRECTS = {
    "tokyo-walking-loops": "/tokyo",
    "viral-tokyo-cafes": "/tokyo",
    "tokyo-cafe-mistakes": "/tokyo",
    "tokyo-vs-bangkok-coffee": "/tokyo",
    "how-to-order-coffee-tokyo": "/tokyo",
    "tokyo-coffee-at-home": "/tokyo",
    "white-balancing-lattes": "/tokyo",
    "filming-solo-quietly": "/tokyo",
    "tokyo-cafe-finder": "/tokyo",
    "bangkok-dirty-lattes": "/bangkok",
    "laptop-cafes-asia": "/bangkok",
    "tokyo-capsule-hotels": "/japan-cost",
    "japan-budget-calculator": "/japan-cost",
    "tokyo-solo-survival": "/japan-cost",
    "tokyo-vs-bangkok-solo": "/japan-cost",
    "one-lens-z50ii": "/gear",
    "z50ii-vs-pocket4p": "/gear",
    "one-backpack-packing": "/gear",
    "guess-the-price": "/",
    "saigon-2027-notebook": "/",
}


def get_catalog(ctx):
    series = ctx["series"]
    cdn = ctx["cdn"]
    return [
        {
            "num": 1,
            "slug": "tokyo-15-day-log",
            "title": "15 Days in Tokyo: Day-by-Day Log",
            "short_title": "15-Day Tokyo Log",
            "category": "Trip Notes",
            "category_key": "trip",
            "tag": "Aug 28 – Sep 11",
            "hook": "Neighborhood walks, capsule hotel transfers, and thirty-two coffee counters.",
            "thumb": series["commuters"][1],
            "wide": True,
        },
        {
            "num": 2,
            "slug": "tokyo-in-the-rain",
            "title": "Tokyo in the Rain",
            "short_title": "Tokyo in the Rain",
            "category": "Photo Essay",
            "category_key": "photo",
            "tag": "6 Frames · Z50 II",
            "hook": "Wet asphalt, convenience-store awnings, and late evening trains.",
            "thumb": series["rain"][3],
            "wide": True,
        },
        {
            "num": 3,
            "slug": "on-their-way",
            "title": "On Their Way: Tokyo Commuters",
            "short_title": "Tokyo Commuters",
            "category": "Photo Essay",
            "category_key": "photo",
            "tag": "8 Frames · Z50 II",
            "hook": "Quiet crossings and station platforms between morning showers.",
            "thumb": series["commuters"][3],
            "wide": False,
        },
        {
            "num": 4,
            "slug": "quiet-tokyo",
            "title": "Quiet Tokyo: Before 9 AM",
            "short_title": "Quiet Tokyo",
            "category": "Photo Essay",
            "category_key": "photo",
            "tag": "5 Diptychs · Z50 II",
            "hook": "Empty side streets and misty mornings before the city opens up.",
            "thumb": series["commuters"][2],
            "wide": False,
        },
        {
            "num": 5,
            "slug": "bangkok-between-showers",
            "title": "Bangkok Between Showers",
            "short_title": "Bangkok Between Showers",
            "category": "Photo Essay",
            "category_key": "photo",
            "tag": "8 Frames · Z50 II",
            "hook": "Monsoon sidewalks, warm wood roasteries, and brushed stainless trays.",
            "thumb": cdn.get("hero/bangkok-rain.jpg", ""),
            "wide": False,
        },
        {
            "num": 6,
            "slug": "tokyo-night-edit",
            "title": "Editing a Tokyo Night Street Photo in 6 Steps",
            "short_title": "Tokyo Night Edit",
            "category": "Process",
            "category_key": "craft",
            "tag": "6-Step Scrubber",
            "hook": "Scrub from straight-off-camera RAW through white balance, masks, and final film grain.",
            "thumb": series["edit_steps"][-1],
            "wide": False,
        },
    ]


def post_shell(meta, total, prev_meta, next_meta, inner_html, script_html, page_shell_fn, links):
    body = f"""
<div class="post-shell">
  <div class="post-crumb">
    <a class="crumb-link" href="/">&larr; All Notes</a>
    <div class="crumb-mid">
      <span class="badge">{escape(meta['category'])}</span>
      <span class="mono-meta">{meta['num']:02d} / {total:02d}</span>
    </div>
    <a class="crumb-link" href="/p/{escape(next_meta['slug'])}">Next &rarr;</a>
  </div>

  <header class="post-header">
    <div class="post-kicker">{escape(meta['tag'])}</div>
    <h1>{escape(meta['title'])}</h1>
    <p class="post-lead">{escape(meta['hook'])}</p>
  </header>

  <div class="post-body">
    {inner_html}
  </div>

  <nav class="post-pager" aria-label="Post navigation">
    <a class="pager-link" href="/p/{escape(prev_meta['slug'])}">
      <span class="pager-dir">&larr; Previous</span>
      <strong>{escape(prev_meta['short_title'])}</strong>
    </a>
    <a class="pager-all" href="/">Index</a>
    <a class="pager-link right" href="/p/{escape(next_meta['slug'])}">
      <span class="pager-dir">Next &rarr;</span>
      <strong>{escape(next_meta['short_title'])}</strong>
    </a>
  </nav>
</div>
"""
    return page_shell_fn(
        f"{meta['title']} — ejmercado",
        meta["hook"],
        "home",
        body,
        links,
        script_html=script_html,
    )


def render_gallery_module(images, captions, gallery_id):
    items = []
    for idx, (src, cap) in enumerate(zip(images, captions)):
        items.append(
            f'<button class="gal-btn" type="button" data-idx="{idx}" data-src="{escape(src)}" data-cap="{escape(cap)}">'
            f'<img src="{escape(src)}" alt="{escape(cap)}" loading="lazy" decoding="async">'
            f'<span class="gal-num">{idx + 1:02d}</span>'
            f'</button>'
        )
    html = f"""
<div class="gal-bar">
  <span class="mono-meta">{len(images)} FRAMES &middot; CLICK ANY FRAME FOR LIGHTBOX</span>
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
    <figcaption id="lbCap" class="mono-meta"></figcaption>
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


def render_rain(ctx):
    imgs = ctx["series"]["rain"]
    caps = [f"Tokyo Rain · Frame {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galRain")


def render_commuters(ctx):
    imgs = ctx["series"]["commuters"]
    caps = [f"On Their Way · Frame {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galCommuters")


def render_quiet(ctx):
    imgs = ctx["series"]["quiet"]
    caps = [f"Quiet Tokyo · Diptych {i:02d} · Nikon Z50 II" for i in range(1, len(imgs) + 1)]
    return render_gallery_module(imgs, caps, "galQuiet")


def render_bkk_showers(ctx):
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


def render_night_edit(ctx):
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
        f'<button class="fbtn{" active" if i == 6 else ""}" type="button" data-es="{i}">{escape(lbl)}</button>'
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
<div class="stage-controls">
  <p id="esDesc" class="stage-desc">{escape(labels[6][1])}</p>
  <div class="stage-actions">
    <input type="range" id="esRange" min="0" max="6" value="6" aria-label="Edit step">
    <button class="fbtn" type="button" id="esHold">Hold for Raw</button>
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


def render_trip_log(ctx):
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
  <div class="log-row tl-r" data-base="{escape(base)}">
    <span class="log-date">{escape(dt)}</span>
    <div class="log-main">
      <strong>{escape(stops)}</strong>
      <p>{escape(note)}</p>
    </div>
    <span class="badge">{escape(base)}</span>
  </div>
""" for dt, base, stops, note in days)
    html = f"""
<div class="pill-bar">
  <button class="fbtn active" type="button" data-tb="all">All Days</button>
  <button class="fbtn" type="button" data-tb="Resol Asakusa">Resol Asakusa</button>
  <button class="fbtn" type="button" data-tb="First Cabin Ichigaya">First Cabin Ichigaya</button>
  <button class="fbtn" type="button" data-tb="Millennials Shibuya">Millennials Shibuya</button>
</div>
<div class="log-list">{rows}</div>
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


RENDERERS = {
    "tokyo-15-day-log": render_trip_log,
    "tokyo-in-the-rain": render_rain,
    "on-their-way": render_commuters,
    "quiet-tokyo": render_quiet,
    "bangkok-between-showers": render_bkk_showers,
    "tokyo-night-edit": render_night_edit,
}


def render_all_posts(dist_dir, page_shell_fn, ctx):
    catalog = get_catalog(ctx)
    p_dir = Path(dist_dir) / "p"
    p_dir.mkdir(parents=True, exist_ok=True)
    for old_file in p_dir.glob("*.html"):
        old_file.unlink()
    total = len(catalog)
    for idx, meta in enumerate(catalog):
        prev_meta = catalog[(idx - 1) % total]
        next_meta = catalog[(idx + 1) % total]
        inner_html, script_html = RENDERERS[meta["slug"]](ctx)
        full_html = post_shell(meta, total, prev_meta, next_meta, inner_html, script_html, page_shell_fn, ctx["links"])
        (p_dir / f"{meta['slug']}.html").write_text(full_html, encoding="utf-8")
    return catalog
