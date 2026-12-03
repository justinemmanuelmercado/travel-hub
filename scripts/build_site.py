import csv
from html import escape
import json
from pathlib import Path
from build_posts import render_all_posts

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONFIG = ROOT / "config"
DIST = ROOT / "dist"

ICONS = {
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>',
    "receipt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h14v18l-2.5-1.5L14 21l-2-1.5L10 21l-2.5-1.5L5 21V3z"/><path d="M9 8h6M9 12h6M9 16h4"/></svg>',
    "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l2-2h6l2 2h3v11H4V8z"/><circle cx="12" cy="13.5" r="3.2"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l-1 12H7L6 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0l-4-4m4 4l4-4M5 19h14"/></svg>',
}

LUT_ITEMS = [
    ("01_Kissaten_Warm", "01 Kissaten Warm", "Warm coffeehouse tungsten, rich wood and crema tones, gentle highlight roll-off.", "lut_nlog"),
    ("02_Shibuya_Night", "02 Shibuya Night", "Cool indigo shadows, controlled city neon, natural skin tones under street light.", "lut_nlog"),
    ("03_Rainy_Alley", "03 Rainy Alley", "Muted greens and slate blues tuned for overcast Tokyo and Bangkok streets.", "lut_nlog"),
    ("04_Morning_Counter", "04 Morning Counter", "Clean daylight balance with creamy whites for latte art and window counters.", "lut_nlog"),
    ("05_Subtractive_Cinema", "05 Subtractive Cinema", "Rich subtractive color density with protected highlights and soft contrast.", "lut_nlog"),
    ("06_Quiet_Mono", "06 Quiet Mono", "High-tonality monochrome with subtle shadow depth for street and architecture.", "lut_nlog"),
    ("pocket4p", "DJI Pocket 4P D-Log M", "Dedicated D-Log M to Rec.709 Kissaten Warm grade tested on DJI Osmo Pocket 4 Pro footage.", "lut_dlogm"),
]

CSS = """
:root {
  --bg: #f8f7f4;
  --surface: #ffffff;
  --recess: #ece8df;
  --ink: #141210;
  --muted: #4a453e;
  --line: #e2ddd3;
  --accent: #8b4f2b;
  --accent-ink: #faf8f4;
  --cash: #963428;
  --dark-bg: #121214;
  --dark-surface: #1b1b1f;
  --dark-line: #2a2a31;
  --dark-ink: #f4f2ee;
  --dark-muted: #b8b3aa;
  --amber: #e2a45b;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: 16px;
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}
body.dark-page {
  background: var(--dark-bg);
  color: var(--dark-ink);
}
a { color: inherit; text-decoration: none; }
a:hover { opacity: 0.78; }
.mono {
  font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, monospace;
  font-variant-numeric: tabular-nums;
}
.serif { font-family: "Instrument Serif", Georgia, serif; font-weight: 400; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 0 24px; }

header.site-head {
  position: sticky;
  top: 0;
  z-index: 30;
  background: rgba(248, 247, 244, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}
body.dark-page header.site-head, header.site-head.studio-head {
  background: rgba(18, 18, 20, 0.95);
  border-bottom-color: var(--dark-line);
  color: var(--dark-ink);
}
header.site-head.studio-head .nav-links { color: var(--dark-muted); }
header.site-head.studio-head .nav-links a.active { color: var(--dark-ink); }
.nav-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 56px;
  gap: 16px;
}
.brand {
  font-family: "Instrument Serif", Georgia, serif;
  font-size: 24px;
  line-height: 1;
  letter-spacing: -0.01em;
  white-space: nowrap;
}
.nav-links {
  display: flex;
  align-items: center;
  gap: 20px;
  font-size: 14px;
  color: var(--muted);
}
body.dark-page .nav-links { color: var(--dark-muted); }
.nav-links a.active { color: var(--ink); font-weight: 600; }
body.dark-page .nav-links a.active { color: var(--dark-ink); }
.nav-short { display: none; }

.kicker {
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--accent);
  margin: 0 0 8px;
}
body.dark-page .kicker { color: var(--amber); }

h1 {
  font-family: "Instrument Serif", Georgia, serif;
  font-weight: 400;
  font-size: clamp(36px, 5.2vw, 58px);
  line-height: 1.04;
  letter-spacing: -0.02em;
  margin: 0 0 12px;
}
h2 {
  font-family: "Instrument Serif", Georgia, serif;
  font-weight: 400;
  font-size: clamp(28px, 3.6vw, 38px);
  line-height: 1.12;
  margin: 44px 0 16px;
}
h3 {
  font-family: "Plus Jakarta Sans", sans-serif;
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 6px;
  line-height: 1.35;
}
.lead { font-size: 16px; color: var(--muted); max-width: 640px; margin: 0 0 16px; }
body.dark-page .lead { color: var(--dark-muted); }

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 11px 18px;
  font-size: 14px;
  font-weight: 600;
  border-radius: 2px;
  border: 1px solid var(--ink);
  cursor: pointer;
  background: transparent;
  color: var(--ink);
  font-family: inherit;
  transition: opacity 0.12s ease;
}
.btn.ink { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.btn.accent { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.btn.amber { background: var(--amber); color: #0d0d0e; border-color: var(--amber); }
.btn.dark-outline { border-color: #3a3a42; color: var(--dark-ink); }
.btn.subtle { border-color: var(--line); background: var(--surface); }
.text-link {
  display: inline-block;
  font-size: 14px;
  text-decoration: underline;
  text-underline-offset: 4px;
  color: var(--muted);
}
body.dark-page .text-link { color: var(--dark-muted); }

.btn svg {
  width: 15px;
  height: 15px;
  flex-shrink: 0;
  margin-right: 7px;
}
.home-lead {
  padding: 36px 0 12px;
}
.home-lead h1 {
  font-size: clamp(32px, 4.2vw, 46px);
  line-height: 1.06;
  margin: 0;
}
.zone-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  margin: 48px 0 18px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--line);
}
.zone-head.first { margin-top: 12px; }
.zone-head h2 {
  margin: 0;
  font-size: 28px;
}
.zone-tag {
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 3px 8px;
  border-radius: 2px;
}
.zone-tag.free { background: var(--recess); color: var(--muted); }
.zone-tag.shop { background: var(--ink); color: var(--bg); }
.free-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}
.story-card {
  display: block;
  text-decoration: none;
  color: inherit;
}
.story-card:hover { opacity: 1; }
.story-media {
  position: relative;
  aspect-ratio: 4 / 3;
  overflow: hidden;
  background: var(--recess);
  border-radius: 2px;
}
.story-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.5s ease;
}
.story-card:hover .story-media img { transform: scale(1.03); }
.story-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  margin-top: 11px;
}
.story-title {
  font-family: "Instrument Serif", Georgia, serif;
  font-size: 25px;
  font-weight: 400;
  line-height: 1.1;
  margin: 0;
}
.story-card:hover .story-title {
  text-decoration: underline;
  text-underline-offset: 4px;
  text-decoration-thickness: 1px;
}
.story-arrow {
  font-family: "JetBrains Mono", monospace;
  font-size: 14px;
  color: var(--accent);
  transition: transform 0.16s ease;
}
.story-card:hover .story-arrow { transform: translateX(3px); }
.ico-meta {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin-top: 4px;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  color: var(--muted);
}
.ico-meta svg { width: 13px; height: 13px; flex-shrink: 0; }
.shop-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
}
.product-card {
  display: flex;
  flex-direction: column;
  background: var(--surface);
  border: 1px solid var(--ink);
  border-radius: 3px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(20, 18, 16, 0.06);
}
.product-media {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: var(--recess);
  border-bottom: 1px solid var(--line);
  display: block;
}
.product-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.45s ease;
}
.product-media:hover { opacity: 1; }
.product-media:hover img { transform: scale(1.02); }
.product-media.split img {
  position: absolute;
  inset: 0;
}
.product-media.split img.split-after { clip-path: inset(0 0 0 50%); }
.product-media.split .split-line {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 50%;
  width: 1px;
  background: rgba(250, 248, 244, 0.92);
  z-index: 2;
}
.product-body {
  padding: 18px 20px 20px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  flex: 1;
}
.product-top {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
}
.product-top h3 {
  font-family: "Instrument Serif", Georgia, serif;
  font-size: 28px;
  font-weight: 400;
  line-height: 1.1;
  margin: 0;
}
.product-price {
  font-family: "JetBrains Mono", monospace;
  font-size: 20px;
  font-weight: 700;
  color: var(--ink);
  white-space: nowrap;
}
.fmt-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.fmt {
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  padding: 3px 7px;
  border: 1px solid var(--line);
  background: var(--bg);
  color: var(--muted);
  letter-spacing: 0.04em;
}
body.dark-page .fmt {
  border-color: var(--dark-line);
  background: var(--dark-bg);
  color: var(--dark-muted);
}
.product-actions {
  margin-top: auto;
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}
.stat-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 16px 28px;
  margin-top: 14px;
}
.stat-item { display: flex; flex-direction: column; }
.stat-val {
  font-family: "JetBrains Mono", monospace;
  font-size: 20px;
  font-weight: 600;
  line-height: 1.1;
}
.stat-lbl {
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
  margin-top: 3px;
}
body.dark-page .stat-lbl { color: var(--dark-muted); }
.lc-mini-cups {
  display: flex;
  align-items: center;
  gap: 12px;
}
.lc-mini-thumbs { display: flex; align-items: center; }
.lc-mini-thumbs img {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--recess);
  padding: 3px;
  margin-left: -8px;
  border: 2px solid var(--surface);
  object-fit: contain;
}
.lc-mini-thumbs img:first-child { margin-left: 0; }
.lc-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}
.lc-item {
  display: block;
  text-decoration: none;
  color: inherit;
}
.lc-item:hover { opacity: 1; }
.lc-tile {
  aspect-ratio: 1;
  padding: 13%;
  background: var(--recess);
  border-radius: 2px;
  display: grid;
  place-items: center;
  overflow: hidden;
}
.lc-tile img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.45s ease;
}
.lc-item:hover .lc-tile img { transform: rotate(-12deg) scale(0.97); }
.lc-tile.portal {
  background: var(--ink);
  color: var(--bg);
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: flex-start;
}
.lc-name {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  margin-top: 10px;
  font-size: 15px;
  font-weight: 600;
}
.lc-item:hover .lc-name span:first-child {
  text-decoration: underline;
  text-underline-offset: 3px;
}
.lc-sub {
  margin-top: 2px;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  color: var(--muted);
}
.studio-hero {
  background: var(--dark-bg);
  color: var(--dark-ink);
  padding: 22px 0 36px;
  border-bottom: 1px solid var(--dark-line);
}
.studio-hero-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 16px;
}
.studio-hero-head h1 {
  font-size: clamp(28px, 3.8vw, 44px);
  margin: 4px 0 0;
  color: var(--dark-ink);
}
.studio-stage {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 9;
  max-height: 62svh;
  background: #000000;
  overflow: hidden;
  border: 1px solid var(--dark-line);
  border-radius: 4px;
}
.hero-step-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0;
  transition: opacity 0.12s linear;
}
.hero-step-img.active { opacity: 1; }
.studio-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  margin-top: 14px;
}
.studio-pills { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
.studio-pill {
  border: 1px solid #33333b;
  background: var(--dark-surface);
  color: #c7c2b9;
  padding: 7px 12px;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  border-radius: 999px;
  cursor: pointer;
}
.studio-pill.active {
  background: var(--amber);
  color: #121214;
  border-color: var(--amber);
  font-weight: 600;
}
.studio-bar {
  position: sticky;
  top: 56px;
  z-index: 20;
  background: rgba(248, 247, 244, 0.96);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
  padding: 14px 0;
  margin: 18px 0 26px;
}
.studio-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 28px;
}
.studio-card {
  display: flex;
  flex-direction: column;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(18, 18, 20, 0.04);
  text-decoration: none;
  color: inherit;
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
.studio-card:hover {
  opacity: 1;
  transform: translateY(-3px);
  border-color: var(--ink);
  box-shadow: 0 14px 28px -18px rgba(18, 18, 20, 0.32);
}
.studio-card-media {
  position: relative;
  aspect-ratio: 16 / 10;
  overflow: hidden;
  background: var(--recess);
}
.studio-card-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.45s ease;
}
.studio-card:hover .studio-card-media img { transform: scale(1.025); }
.studio-card-media.cup-media {
  display: grid;
  place-items: center;
  padding: 8%;
}
.studio-card-media.cup-media img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}
.studio-card:hover .studio-card-media.cup-media img { transform: rotate(-10deg) scale(0.98); }
.studio-card-body {
  padding: 18px 20px 20px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}
.studio-card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent);
}
.studio-card-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 10px;
}
.studio-card-title {
  font-family: "Instrument Serif", Georgia, serif;
  font-size: 27px;
  font-weight: 400;
  line-height: 1.12;
  margin: 2px 0 0;
}
.studio-card-hook {
  margin: 4px 0 0;
  font-size: 14px;
  color: var(--muted);
}
.studio-card:hover .studio-card-title {
  text-decoration: underline;
  text-underline-offset: 4px;
  text-decoration-thickness: 1px;
}
.studio-card:hover .story-arrow { transform: translateX(3px); }
.quiet-shop {
  margin-top: 56px;
  padding-top: 20px;
  border-top: 1px solid var(--line);
}
.quiet-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  padding: 12px 0;
  border-bottom: 1px solid var(--line);
}
.post-crumb {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding: 14px 0;
  border-bottom: 1px solid var(--line);
  font-size: 13.5px;
}
.post-crumb-mid { display: flex; align-items: center; gap: 10px; }
.post-wrap { padding: 28px 0 40px; }
.post-head { max-width: 720px; margin-bottom: 24px; }
.post-head h1 { margin: 6px 0 8px; font-size: clamp(30px, 4.4vw, 46px); }
.post-pager {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 12px;
  align-items: center;
  padding-top: 22px;
  border-top: 1px solid var(--ink);
  margin-top: 32px;
}
.pager-link { display: flex; flex-direction: column; gap: 3px; }
.pager-link.right { text-align: right; }
.pager-all {
  padding: 8px 14px;
  border: 1px solid var(--line);
  background: var(--surface);
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
}
.pill-bar { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
.loop-list { border-top: 1px solid var(--line); background: var(--surface); }
.loop-row {
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: 14px;
  align-items: center;
  padding: 14px 16px;
  border-bottom: 1px solid var(--line);
  border-left: 1px solid var(--line);
  border-right: 1px solid var(--line);
}
.cmp-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}
.cmp-card {
  background: var(--surface);
  border: 1px solid var(--line);
  padding: 18px;
}
.vs-grid, .calc-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
  align-items: start;
}
.chk-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.chk-track { height: 6px; background: var(--recess); margin-bottom: 16px; }
.chk-fill { height: 100%; background: var(--accent); transition: width 0.2s ease; }
.check-list { border-top: 1px solid var(--line); background: var(--surface); }
.chk-row {
  display: grid;
  grid-template-columns: 22px 1fr auto;
  gap: 12px;
  align-items: start;
  padding: 14px 16px;
  border-bottom: 1px solid var(--line);
  border-left: 1px solid var(--line);
  border-right: 1px solid var(--line);
  cursor: pointer;
}
.chk-row.done { opacity: 0.55; }
.chk-row.done strong { text-decoration: line-through; }
.chk-row small { display: block; color: var(--muted); font-size: 13.5px; margin-top: 2px; }
.gal-bar { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 14px; }
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}
.gallery-grid.plate { grid-template-columns: 1fr; gap: 24px; max-width: 820px; }
.gal-btn {
  position: relative;
  padding: 0;
  border: 0;
  background: var(--recess);
  cursor: pointer;
  overflow: hidden;
  border-radius: 2px;
  display: block;
}
.gal-btn img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block; transition: transform 0.4s ease; }
.gallery-grid.plate .gal-btn img { aspect-ratio: auto; max-height: 75svh; object-fit: contain; background: #141210; }
.gal-btn:hover img { transform: scale(1.02); }
.gal-num {
  position: absolute;
  bottom: 8px;
  right: 8px;
  padding: 2px 6px;
  background: rgba(20, 18, 16, 0.78);
  color: #faf8f4;
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
}
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 90;
  background: rgba(13, 13, 14, 0.94);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.lb-fig { margin: 0; max-width: 90vw; max-height: 86svh; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.lb-fig img { max-width: 100%; max-height: 78svh; object-fit: contain; display: block; }
.lb-fig figcaption { color: #b8b3aa; font-size: 12.5px; text-align: center; }
.lb-close, .lb-nav {
  position: fixed;
  background: rgba(255, 255, 255, 0.12);
  color: #faf8f4;
  border: 0;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  font-size: 20px;
  cursor: pointer;
}
.lb-close { top: 18px; right: 18px; }
.lb-prev { left: 16px; top: 50%; transform: translateY(-50%); }
.lb-next { right: 16px; top: 50%; transform: translateY(-50%); }
.scrubber-stage {
  position: relative;
  aspect-ratio: 3 / 2;
  background: #0d0d0e;
  overflow: hidden;
  border: 1px solid var(--line);
}
.es-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0;
  transition: opacity 0.12s linear;
}
.es-img.active { opacity: 1; }
.wb-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
}
.game-box {
  max-width: 560px;
  margin: 0 auto;
  background: var(--surface);
  border: 1px solid var(--line);
  padding: 24px;
  text-align: center;
}
.phrase-out {
  margin-top: 16px;
  padding: 18px;
  background: var(--bg);
  border: 1px solid var(--line);
}

.split-header {
  display: grid;
  grid-template-columns: 1.35fr 1fr;
  gap: 28px;
  padding: 36px 0 28px;
  border-bottom: 1px solid var(--line);
  align-items: start;
}
.pack-box {
  border: 1px solid var(--ink);
  background: var(--surface);
  padding: 20px;
}
.pack-upgrade {
  margin-top: 14px;
  padding-top: 14px;
  border-top: 1px solid var(--line);
  font-size: 13.5px;
  color: var(--muted);
}
.pack-upgrade a { font-weight: 600; color: var(--ink); text-decoration: underline; text-underline-offset: 3px; }

.filter-bar {
  position: sticky;
  top: 56px;
  z-index: 20;
  background: rgba(245, 242, 235, 0.96);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
  padding: 10px 0;
  margin-bottom: 24px;
}
.filter-inner {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  align-items: center;
}
.search-in {
  padding: 8px 12px;
  border: 1px solid var(--line);
  background: var(--surface);
  font-size: 14px;
  font-family: inherit;
  color: var(--ink);
  min-width: 200px;
  border-radius: 2px;
}
.fbtn {
  padding: 7px 14px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  border-radius: 999px;
  font-family: inherit;
}
.fbtn.active { background: var(--ink); color: var(--bg); border-color: var(--ink); }

.band-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid var(--ink);
  padding-bottom: 8px;
  margin: 28px 0 0;
  gap: 12px;
  flex-wrap: wrap;
}
.band-head h2 { margin: 0; font-size: 28px; }
.photo-band-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-left: 1px solid var(--line);
}
.photo-cell {
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  background: var(--surface);
  display: flex;
  flex-direction: column;
}
.photo-cell img {
  width: 100%;
  aspect-ratio: 4 / 3;
  object-fit: cover;
  display: block;
}
.photo-body {
  padding: 14px 16px 16px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}
.clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  font-size: 14px;
  color: var(--muted);
  margin: 0;
}

.st-code {
  display: inline-block;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  font-weight: 600;
  padding: 1px 6px;
  border: 1px solid var(--accent);
  color: var(--accent);
  margin-right: 6px;
}
.stamp {
  display: inline-block;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  font-weight: 600;
  padding: 1px 6px;
  border: 1px solid var(--line);
  color: var(--muted);
}
.stamp.top { border-color: var(--accent); color: var(--accent); }
.stamp.cash { border-color: var(--cash); color: var(--cash); }

.index-list { border-top: 1px solid var(--line); background: var(--surface); }
.index-row {
  display: grid;
  grid-template-columns: 36px 56px 1.25fr 1fr 1.45fr 116px;
  gap: 14px;
  padding: 14px 16px;
  border-bottom: 1px solid var(--line);
  border-left: 1px solid var(--line);
  border-right: 1px solid var(--line);
  align-items: center;
}
.index-num { font-family: "JetBrains Mono", monospace; font-size: 13px; color: var(--muted); }
.index-price { font-family: "JetBrains Mono", monospace; font-size: 13px; font-weight: 600; text-align: right; white-space: nowrap; }
.row-cup-link { display: inline-flex; align-items: center; justify-content: center; }
.row-cup {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  object-fit: contain;
  background: var(--recess);
  padding: 4px;
  flex-shrink: 0;
  transition: transform 0.35s ease;
}
.index-row:hover .row-cup, .bkk-cell:hover .row-cup { transform: rotate(-14deg); }
.row-cup-empty {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 1px dashed var(--line);
  background: var(--bg);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  color: var(--muted);
  flex-shrink: 0;
}
.lc-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  padding: 14px 18px;
  border: 1px solid var(--line);
  background: var(--surface);
  margin-top: 20px;
}
.lc-banner-links { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
.cup-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  border-left: 1px solid var(--line);
  border-top: 1px solid var(--line);
  background: var(--surface);
}
.cup-card {
  display: flex;
  flex-direction: column;
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  background: var(--surface);
  text-decoration: none;
  color: inherit;
}
.cup-card:hover { opacity: 1; background: var(--bg); }
.cup-card:hover .cup-title { text-decoration: underline; text-underline-offset: 3px; }
.cup-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
}
.cup-ext {
  color: var(--accent);
  font-family: "JetBrains Mono", monospace;
  font-size: 13px;
  flex-shrink: 0;
  transition: transform 0.16s ease;
}
.cup-card:hover .cup-ext { transform: translate(2px, -2px); }
.cup-tile {
  position: relative;
  aspect-ratio: 1;
  padding: 13%;
  background: var(--recess);
  display: grid;
  place-items: center;
  overflow: hidden;
}
.cup-tile img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.45s ease;
}
.cup-card:hover .cup-tile img { transform: rotate(-12deg) scale(0.97); }
.cup-badge {
  position: absolute;
  top: 10px;
  left: 10px;
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 2px 6px;
  border: 1px solid var(--ink);
  background: var(--bg);
  color: var(--ink);
}
.cup-badge.top { background: var(--ink); color: var(--bg); }
.cup-film {
  position: absolute;
  right: 10px;
  bottom: 10px;
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  padding: 2px 6px;
  background: rgba(20, 18, 16, 0.82);
  color: #faf8f4;
}
.cup-meta {
  padding: 14px 16px 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex: 1;
}
.cup-title { font-size: 15px; font-weight: 600; line-height: 1.3; margin: 0; }
.cup-sub { font-family: "JetBrains Mono", monospace; font-size: 12px; color: var(--muted); }
.cup-order { font-size: 13.5px; color: var(--muted); margin: 2px 0 0; }
.cup-cta {
  margin-top: auto;
  padding-top: 8px;
  font-family: "JetBrains Mono", monospace;
  font-size: 11.5px;
  color: var(--accent);
}
.cup-portal {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  padding: 22px;
  background: var(--ink);
  color: var(--bg);
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}
.cup-portal:hover { opacity: 0.96; }
.portal-thumbs { display: flex; align-items: center; }
.portal-thumbs img {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: var(--recess);
  padding: 3px;
  margin-left: -10px;
  border: 2px solid var(--ink);
  object-fit: contain;
}
.portal-thumbs img:first-child { margin-left: 0; }
.view-switch {
  display: inline-flex;
  margin-left: auto;
  border: 1px solid var(--line);
  background: var(--surface);
  border-radius: 2px;
  overflow: hidden;
}
.vbtn {
  padding: 7px 12px;
  font-size: 13px;
  font-weight: 500;
  border: 0;
  background: transparent;
  color: var(--muted);
  cursor: pointer;
  font-family: inherit;
}
.vbtn.active { background: var(--ink); color: var(--bg); }
.card-actions {
  margin-top: auto;
  padding-top: 8px;
  display: flex;
  gap: 14px;
  flex-wrap: wrap;
  align-items: center;
}
.bkk-top {
  display: flex;
  gap: 12px;
  align-items: center;
}
.bkk-top-meta { flex: 1; min-width: 0; }

.bkk-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  border-left: 1px solid var(--line);
  border-top: 1px solid var(--line);
  background: var(--surface);
}
.bkk-cell {
  padding: 18px 20px;
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.stays-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-left: 1px solid var(--line);
  border-top: 1px solid var(--line);
  background: var(--surface);
  margin-top: 16px;
}
.stay-cell {
  padding: 20px;
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}

.lut-hero {
  padding: 36px 0 24px;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 24px;
  flex-wrap: wrap;
  border-bottom: 1px solid var(--dark-line);
}
.lut-tabs {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  margin: 20px 0 14px;
}
.lut-tab {
  border: 1px solid var(--dark-line);
  background: var(--dark-surface);
  color: var(--dark-muted);
  padding: 8px 13px;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  cursor: pointer;
  border-radius: 2px;
}
.lut-tab.active {
  background: var(--amber);
  color: #0d0d0e;
  border-color: var(--amber);
  font-weight: 600;
}
.stage-wrap {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border: 1px solid var(--dark-line);
  background: #000000;
  touch-action: pan-y;
  user-select: none;
}
.stage-layer {
  position: absolute;
  inset: 0;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.08s linear;
}
.stage-layer.active { opacity: 1; }
.stage-layer img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.stage-after {
  position: absolute;
  inset: 0;
  clip-path: inset(0 0 0 50%);
}
.stage-wrap.show-neutral .stage-after { clip-path: inset(0 0 0 100%) !important; }
.stage-divider {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 50%;
  width: 2px;
  background: #faf8f4;
  z-index: 6;
  pointer-events: none;
}
.stage-handle {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: rgba(13, 13, 14, 0.86);
  border: 2px solid #faf8f4;
  color: #faf8f4;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: "JetBrains Mono", monospace;
  font-size: 14px;
  cursor: ew-resize;
  touch-action: none;
  z-index: 8;
}
.stage-badge {
  position: absolute;
  bottom: 12px;
  padding: 4px 10px;
  background: rgba(13, 13, 14, 0.82);
  color: #faf8f4;
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  z-index: 7;
  pointer-events: none;
}
.stage-badge.left { left: 12px; }
.stage-badge.right { right: 12px; }
.stage-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  padding: 14px 16px;
  border: 1px solid var(--dark-line);
  border-top: 0;
  background: var(--dark-surface);
}
.dark-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-left: 1px solid var(--dark-line);
  border-top: 1px solid var(--dark-line);
  margin-top: 24px;
}
.dark-cell {
  padding: 20px;
  border-right: 1px solid var(--dark-line);
  border-bottom: 1px solid var(--dark-line);
  background: var(--dark-surface);
}
.pricing-2 {
  display: grid;
  grid-template-columns: 1.3fr 1fr;
  border-left: 1px solid var(--dark-line);
  border-top: 1px solid var(--dark-line);
  margin-top: 16px;
}
.pricing-cell {
  padding: 24px;
  border-right: 1px solid var(--dark-line);
  border-bottom: 1px solid var(--dark-line);
  background: var(--dark-surface);
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.pricing-cell.featured { border-top: 2px solid var(--amber); background: #191817; }

.cost-spread {
  display: grid;
  grid-template-columns: 1.25fr 1fr;
  gap: 28px;
  margin-top: 28px;
  align-items: start;
}
.receipt-paper {
  background: #ffffff;
  border: 1px dashed #b9b0a0;
  padding: 24px;
  font-family: "JetBrains Mono", monospace;
  font-size: 13px;
}
.rc-head {
  text-align: center;
  border-bottom: 1px solid var(--ink);
  padding-bottom: 12px;
  margin-bottom: 12px;
}
.rc-row {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding: 8px 0;
  border-bottom: 1px dotted #dfd9cd;
}
.rc-row.struck { opacity: 0.45; text-decoration: line-through; }
.rc-row.total {
  border-top: 2px solid var(--ink);
  border-bottom: 0;
  margin-top: 10px;
  padding-top: 12px;
  font-weight: 700;
  font-size: 16px;
}
.toggle-box {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin-top: 16px;
  padding: 12px;
  background: var(--bg);
  border: 1px solid var(--line);
  font-family: "Plus Jakarta Sans", sans-serif;
  font-size: 14px;
  cursor: pointer;
}
.bar-list { margin-top: 20px; display: flex; flex-direction: column; gap: 10px; }
.bar-row { font-size: 13px; }
.bar-top { display: flex; justify-content: space-between; font-family: "JetBrains Mono", monospace; font-size: 12px; margin-bottom: 4px; }
.bar-track { height: 7px; background: var(--recess); width: 100%; }
.bar-fill { height: 100%; background: var(--ink); }
.bar-fill.acc { background: var(--accent); }
.note-card {
  border: 1px solid var(--line);
  background: var(--surface);
  padding: 18px 20px;
  margin-bottom: 14px;
}

.gear-hero {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  border: 1px solid var(--line);
  margin-top: 24px;
  background: var(--surface);
}
.gear-hero img { width: 100%; height: 100%; min-height: 260px; object-fit: cover; display: block; }
.gear-hero-in { padding: 28px; display: flex; flex-direction: column; justify-content: center; }
.spec-group { margin-top: 28px; }
.spec-row {
  display: grid;
  grid-template-columns: 1.1fr 1.6fr auto;
  gap: 16px;
  padding: 16px 18px;
  border: 1px solid var(--line);
  border-top: 0;
  background: var(--surface);
  align-items: center;
}
.spec-row:first-of-type { border-top: 1px solid var(--line); }

.mobile-bar {
  display: none;
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 40;
  padding: 10px 16px;
  background: var(--surface);
  border-top: 1px solid var(--ink);
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
body.dark-page .mobile-bar {
  background: var(--dark-surface);
  border-top-color: var(--dark-line);
}
.mobile-bar.visible { display: flex; }

footer.site-foot {
  margin-top: 64px;
  border-top: 1px solid var(--line);
  padding: 28px 0 56px;
  font-size: 13.5px;
  color: var(--muted);
}
body.dark-page footer.site-foot {
  border-top-color: var(--dark-line);
  color: var(--dark-muted);
}
.foot-row {
  display: flex;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
  align-items: center;
}

@media (max-width: 900px) {
  .split-header, .cost-spread, .gear-hero, .pricing-2, .shop-grid, .vs-grid, .calc-grid, .studio-grid { grid-template-columns: 1fr; }
  .stays-grid, .dark-grid-3, .photo-band-grid { grid-template-columns: 1fr; }
  .free-grid, .wb-grid, .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 16px; }
  .cup-grid, .lc-row { grid-template-columns: repeat(2, 1fr); }
  .bkk-grid { grid-template-columns: 1fr; }
  .index-row { grid-template-columns: 48px 1fr 94px; gap: 10px; }
  .index-row .col-hide, .index-row .index-num { display: none; }
  .spec-row { grid-template-columns: 1fr; gap: 10px; }
}
@media (max-width: 640px) {
  body { font-size: 15px; }
  .wrap { padding: 0 16px; }
  .home-lead { padding: 24px 0 8px; }
  .free-grid { grid-template-columns: repeat(2, 1fr); gap: 18px 14px; }
  .lc-row { gap: 16px; }
  header.site-head { position: static; }
  .studio-bar { top: 0; }
  .studio-stage { aspect-ratio: 4 / 3; }
  .nav-row { flex-direction: column; align-items: stretch; padding: 12px 0; gap: 10px; }
  .nav-links {
    display: grid;
    grid-template-columns: repeat(5, auto);
    justify-content: space-between;
    gap: 6px;
    font-size: 13px;
  }
  .view-switch { margin-left: 0; }
  .nav-full { display: none; }
  .nav-short { display: inline; }
  .filter-bar { top: 0; padding: 8px 0; }
  .search-in { width: 100%; min-width: 0; }
  .stage-wrap { aspect-ratio: 4 / 3; }
  body.has-mobile-bar footer.site-foot { padding-bottom: 92px; }
}
"""


def page_shell(title, desc, active, body_html, links, script_html="", dark=False, mobile_bar_html="", hero_html=""):
    lc_url = escape(links["socials"].get("latte-city", "https://cafe.ejmercado.com"))
    nav_items = [
        ("/", "Studio", "Studio", "home", False),
        ("/tokyo", "Tokyo 32", "Tokyo", "tokyo", False),
        ("/bangkok", "Bangkok 27", "Bangkok", "bangkok", False),
        (lc_url, "Latte City &#8599;", "Cafés &#8599;", "latte-city", True),
        ("/#downloads", "Downloads", "Shop", "luts", False),
    ]
    nav_parts = []
    for href, full, short, key, ext in nav_items:
        cls = "active" if key == active else ""
        ext_attr = ' target="_blank" rel="noopener"' if ext else ""
        nav_parts.append(
            f'<a href="{href}" class="{cls}"{ext_attr}><span class="nav-full">{full}</span><span class="nav-short">{short}</span></a>'
        )
    nav_html = "".join(nav_parts)
    yt = escape(links["socials"]["youtube"])
    tt = escape(links["socials"]["tiktok"])
    body_cls = []
    if dark:
        body_cls.append("dark-page")
    if mobile_bar_html:
        body_cls.append("has-mobile-bar")
    cls_attr = f' class="{" ".join(body_cls)}"' if body_cls else ""
    head_cls = "site-head studio-head" if hero_html else "site-head"
    hero_block = f'<section class="studio-hero"><div class="wrap">{hero_html}</div></section>' if hero_html else ""
    tip_cls = "btn dark-outline" if dark else "btn subtle"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body{cls_attr}>
<header class="{head_cls}">
  <div class="wrap nav-row">
    <a class="brand" href="/">Justin · Field Notes</a>
    <nav class="nav-links">{nav_html}</nav>
  </div>
</header>
{hero_block}
<main class="wrap">
{body_html}
</main>
<footer class="site-foot">
  <div class="wrap foot-row">
    <p style="margin:0;">Contains affiliate links · Check hours &amp; prices before visiting.</p>
    <div style="display:flex;gap:16px;flex-wrap:wrap;align-items:center;">
      <a class="{tip_cls}" href="/go/tip-jar" target="_blank" rel="noopener">Buy me a pour-over</a>
      <a href="{lc_url}" target="_blank" rel="noopener">Latte City</a>
      <a href="{yt}" target="_blank" rel="noopener">YouTube</a>
      <a href="{tt}" target="_blank" rel="noopener">TikTok</a>
    </div>
  </div>
</footer>
{mobile_bar_html}
{script_html}
</body>
</html>
"""


def render_cup_card(lc, subline, attrs="", extra_cls=""):
    badge_html = ""
    if lc.get("rating") == "top_pick":
        badge_html = '<span class="cup-badge top">&#9733; Top pick</span>'
    elif lc.get("rating") == "worth_a_visit":
        badge_html = '<span class="cup-badge">Worth a visit</span>'
    price_part = f" · {escape(lc['price'])}" if lc.get("price") else ""
    cls = f"cup-card {extra_cls}".strip()
    return f"""
  <a class="{cls}" href="{escape(lc['url'])}" target="_blank" rel="noopener" {attrs}>
    <div class="cup-tile">
      <img src="{escape(lc['card'])}" alt="{escape(lc['order'])} at {escape(lc['name'])}" width="480" height="480" loading="lazy" decoding="async">
      {badge_html}
    </div>
    <div class="cup-meta">
      <div class="cup-head">
        <h3 class="cup-title">{escape(lc['name'])}</h3>
        <span class="cup-ext" aria-hidden="true">&#8599;</span>
      </div>
      <div class="cup-sub">{subline}</div>
      <p class="cup-order">{escape(lc['order'])}{price_part}</p>
    </div>
  </a>
"""


def render_home(cdn, links, latte_city, series, posts):
    lc_site = escape(latte_city["site_url"])
    pass_url = escape(links["products"]["all-asia-pass"])

    edit_steps = series["edit_steps"]
    step_meta = [
        ("00 Raw", "Straight off Nikon Z50 II before cropping or balancing."),
        ("01 Crop", "Straightened verticals and tightened framing on the corner."),
        ("02 WB", "Cooled warm sodium streetlights to clean neutral night tones."),
        ("03 Mask", "Isolated sky and wet asphalt for controlled contrast."),
        ("04 Darken", "Pulled down sky and road so lit windows stand out."),
        ("05 Film", "Added film curve, muted greens, and gentle highlight roll-off."),
        ("06 Final", "Final micro-contrast and subtle grain pass."),
    ]
    hero_imgs = "".join(
        f'<img class="hero-step-img{" active" if i == 6 else ""}" data-hsimg="{i}" src="{escape(src)}" alt="{escape(step_meta[i][0])}">'
        for i, src in enumerate(edit_steps)
    )
    hero_pills = "".join(
        f'<button class="studio-pill{" active" if i == 6 else ""}" type="button" data-hs="{i}">{escape(lbl)}</button>'
        for i, (lbl, _) in enumerate(step_meta)
    )
    hero_html = f"""
<div class="studio-hero-head">
  <div>
    <div class="mono" style="font-size:11.5px;color:#e2a45b;text-transform:uppercase;letter-spacing:0.1em;">Live Interactive · 6-Step Photo Edit</div>
    <h1>How I edit a Tokyo night street photo.</h1>
  </div>
  <a class="text-link" style="color:#e2a45b;" href="/p/tokyo-night-edit">Open full post &rarr;</a>
</div>
<div class="studio-stage" id="heroStage">
  {hero_imgs}
</div>
<div class="studio-controls">
  <p id="heroDesc" style="margin:0;font-size:14px;color:#b8b3aa;">{escape(step_meta[6][1])}</p>
  <div class="studio-pills" id="heroPills">
    {hero_pills}
    <button class="studio-pill" type="button" id="heroHold">Hold Raw</button>
  </div>
</div>
"""

    ordered = sorted(posts, key=lambda p: (0 if p["featured"] else 1, p["num"]))
    studio_cards = []
    for p in ordered:
        sblob = f"{p['title']} {p['category']} {p['tag']} {p['hook']}".lower()
        is_cup = p["thumb"].endswith(".webp")
        m_cls = "studio-card-media cup-media" if is_cup else "studio-card-media"
        studio_cards.append(f"""
  <a class="studio-card" href="/p/{escape(p['slug'])}" data-cat="{escape(p['category_key'])}" data-search="{escape(sblob)}">
    <div class="{m_cls}">
      <img src="{escape(p['thumb'])}" alt="{escape(p['title'])}" loading="lazy">
    </div>
    <div class="studio-card-body">
      <div class="studio-card-meta">
        <span>{escape(p['category'])} · {escape(p['tag'])}</span>
        <span style="color:var(--muted);">{p['num']:02d}</span>
      </div>
      <div class="studio-card-head">
        <h3 class="studio-card-title">{escape(p['title'])}</h3>
        <span class="story-arrow">&rarr;</span>
      </div>
      <p class="studio-card-hook">{escape(p['hook'])}</p>
    </div>
  </a>
""")

    featured_cups = [
        latte_city["by_tokyo_name"]["Leaves Coffee Roasters"],
        latte_city["by_tokyo_name"]["Glitch Coffee & Roasters"],
        latte_city["by_bangkok_name"]["WWAPORTAL"],
    ]
    lc_items = []
    for c in featured_cups:
        price_part = f" · {escape(c['price'])}" if c.get("price") else ""
        lc_items.append(f"""
    <a class="lc-item" href="{escape(c['url'])}" target="_blank" rel="noopener">
      <div class="lc-tile">
        <img src="{escape(c['card'])}" alt="{escape(c['order'])} at {escape(c['name'])}" width="480" height="480" loading="lazy" decoding="async">
      </div>
      <div class="lc-name"><span>{escape(c['name'])}</span><span class="cup-ext" aria-hidden="true">&#8599;</span></div>
      <div class="lc-sub">{escape(c['city'])}{price_part}</div>
    </a>
""")

    portal_imgs = "".join(
        f'<img src="{escape(u)}" alt="" width="44" height="44" loading="lazy" decoding="async">'
        for u in latte_city["portal_thumbs"][:3]
    )
    lc_items.append(f"""
    <a class="lc-item" href="{lc_site}" target="_blank" rel="noopener">
      <div class="lc-tile portal">
        <div class="portal-thumbs">{portal_imgs}</div>
        <span class="serif" style="font-size:26px;line-height:1.1;color:#faf8f4;">All 51 cafés &amp; films</span>
      </div>
      <div class="lc-name"><span>Open Latte City</span><span class="cup-ext" aria-hidden="true">&#8599;</span></div>
      <div class="lc-sub">Tokyo &amp; Bangkok · Map</div>
    </a>
""")

    body = f"""
<div class="studio-bar" id="studioBar">
  <div class="filter-inner">
    <button class="fbtn active" data-pcat="all">All (26)</button>
    <button class="fbtn" data-pcat="play">Interactive (3)</button>
    <button class="fbtn" data-pcat="coffee">Coffee (8)</button>
    <button class="fbtn" data-pcat="photo">Photo Essays (5)</button>
    <button class="fbtn" data-pcat="craft">Editing &amp; Gear (5)</button>
    <button class="fbtn" data-pcat="trip">Trip &amp; Cost (5)</button>
    <input class="search-in" id="postSearch" type="search" placeholder="Search stories..." style="margin-left:auto;border-radius:999px;">
    <span class="mono" style="font-size:12px;color:var(--muted);" id="postCount">26 STORIES</span>
  </div>
</div>

<div class="studio-grid" id="studioGrid">
  {"".join(studio_cards)}
</div>

<div class="zone-head">
  <h2>Full Directories</h2>
  <span class="zone-tag free">Reference</span>
</div>
<div class="pill-bar">
  <a class="btn subtle" href="/tokyo">Tokyo 32 Cafés &rarr;</a>
  <a class="btn subtle" href="/bangkok">Bangkok 27 Cafés &rarr;</a>
  <a class="btn subtle" href="/japan-cost">Japan $2,300 Receipt &rarr;</a>
  <a class="btn subtle" href="/gear">Camera &amp; Carry Kit &rarr;</a>
</div>

<div class="zone-head">
  <h2>Latte City</h2>
  <a class="text-link" href="{lc_site}" target="_blank" rel="noopener">All 51 cafés &amp; map &#8599;</a>
</div>
<div class="lc-row">
  {"".join(lc_items)}
</div>

<section class="quiet-shop" id="downloads">
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px;">
    <span class="mono" style="font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:0.08em;">Optional Downloads · Support This Site</span>
    <span class="zone-tag shop">Shop</span>
  </div>
  <div class="quiet-row">
    <div>
      <strong>Asia Café Film LUTs</strong>
      <span class="mono" style="font-size:12px;color:var(--muted);margin-left:10px;">18 .CUBE · 6 .XMP · Free sample ($0)</span>
    </div>
    <div style="display:flex;align-items:center;gap:12px;">
      <span class="mono" style="font-weight:700;">$19</span>
      <a class="btn subtle" href="/luts">{ICONS['bag']}Preview LUTs &rarr;</a>
    </div>
  </div>
  <div class="quiet-row">
    <div>
      <strong>All-Asia Offline Map Pass</strong>
      <span class="mono" style="font-size:12px;color:var(--muted);margin-left:10px;">Tokyo 32 + Bangkok 27 KML/PDF + Japan CSV + Saigon</span>
    </div>
    <div style="display:flex;align-items:center;gap:12px;">
      <span class="mono" style="font-weight:700;">$29</span>
      <a class="btn subtle" href="{pass_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy Pass &#8599;</a>
    </div>
  </div>
</section>
"""
    notes_json = json.dumps([d for _, d in step_meta])
    script = f"""<script>
(function(){{
  var notes = {notes_json};
  var hImgs = Array.from(document.querySelectorAll('#heroStage .hero-step-img'));
  var hPills = Array.from(document.querySelectorAll('#heroPills [data-hs]'));
  var hDesc = document.getElementById('heroDesc');
  var hHold = document.getElementById('heroHold');
  var hCur = 6;
  function setStep(i){{
    hCur = Math.max(0, Math.min(6, i));
    hPills.forEach(function(p){{ p.classList.toggle('active', Number(p.dataset.hs) === hCur); }});
    hImgs.forEach(function(im){{ im.classList.toggle('active', Number(im.dataset.hsimg) === hCur); }});
    hDesc.textContent = notes[hCur];
  }}
  hPills.forEach(function(p){{ p.addEventListener('click', function(){{ setStep(Number(p.dataset.hs)); }}); }});
  hHold.addEventListener('pointerdown', function(){{ hImgs.forEach(function(im){{ im.classList.toggle('active', im.dataset.hsimg === '0'); }}); }});
  ['pointerup','pointerleave','pointercancel'].forEach(function(ev){{ hHold.addEventListener(ev, function(){{ setStep(hCur); }}); }});

  var cards = Array.from(document.querySelectorAll('#studioGrid .studio-card'));
  var btns = Array.from(document.querySelectorAll('#studioBar [data-pcat]'));
  var search = document.getElementById('postSearch');
  var cnt = document.getElementById('postCount');
  var cat = 'all';
  function apply(){{
    var q = (search.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function(c){{
      var ok = (cat === 'all' || c.dataset.cat === cat) && (!q || c.dataset.search.indexOf(q) !== -1);
      c.style.display = ok ? '' : 'none';
      if (ok) shown++;
    }});
    cnt.textContent = shown + (shown === 1 ? ' STORY' : ' STORIES');
  }}
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      cat = b.dataset.pcat;
      btns.forEach(function(x){{ x.classList.toggle('active', x === b); }});
      apply();
    }});
  }});
  search.addEventListener('input', apply);
}})();
</script>"""
    return page_shell("Justin · Interactive Field Notes, Coffee & Photography", "26 interactive stories, photo essays, editing scrubbers, trip calculators, and coffee guides from Tokyo and Bangkok.", "home", body, links, script_html=script, hero_html=hero_html)


def render_luts(cdn, links):
    tabs_html = []
    layers_html = []
    for idx, (slug, name, desc, _) in enumerate(LUT_ITEMS):
        before = cdn.get(f"luts/{slug}_before.jpg", "")
        after = cdn.get(f"luts/{slug}_after.jpg", "")
        act = " active" if idx == 0 else ""
        tabs_html.append(
            f'<button class="lut-tab{act}" data-idx="{idx}" data-name="{escape(name.upper())}" data-desc="{escape(desc)}">{escape(name)}</button>'
        )
        layers_html.append(
            f'<div class="stage-layer{act}" data-layer="{idx}">'
            f'<img src="{escape(before)}" alt="{escape(name)} neutral conversion">'
            f'<div class="stage-after"><img src="{escape(after)}" alt="{escape(name)} graded look"></div>'
            f'</div>'
        )
    pack_url = escape(links["products"]["luts-pack"])
    sample_url = escape(links["products"]["luts-sample"])
    body = f"""
<section class="lut-hero" data-cta-sentinel>
  <div>
    <p class="kicker">Shop · Digital Download</p>
    <h1>Asia Café Film LUTs</h1>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val">18</span><span class="stat-lbl">.CUBE LUTs</span></div>
      <div class="stat-item"><span class="stat-val">6</span><span class="stat-lbl">.XMP Presets</span></div>
      <div class="stat-item"><span class="stat-val">3</span><span class="stat-lbl">Log Profiles</span></div>
    </div>
  </div>
  <div style="display:flex;flex-direction:column;align-items:flex-start;gap:10px;">
    <a class="btn amber" href="{pack_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy Full Pack · $19</a>
    <a class="text-link" id="sample" href="{sample_url}" target="_blank" rel="noopener">Download Free Sample ($0) &rarr;</a>
  </div>
</section>

<div class="lut-tabs" id="lutTabs">
  {"".join(tabs_html)}
</div>

<div class="stage-wrap" id="lutStage">
  {"".join(layers_html)}
  <div class="stage-divider" id="stageDivider"></div>
  <div class="stage-handle" id="stageHandle" role="slider" aria-label="Drag to compare before and after" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50" tabindex="0">&harr;</div>
  <span class="stage-badge left">NEUTRAL</span>
  <span class="stage-badge right" id="stageRightLabel">01 KISSATEN WARM</span>
</div>

<div class="stage-controls">
  <p id="stageDesc" style="margin:0;font-size:14px;color:#b8b3aa;">Warm coffeehouse tungsten, rich wood and crema tones, gentle highlight roll-off.</p>
  <button class="btn dark-outline" id="holdNeutral" type="button" style="padding:8px 14px;font-size:13px;">Hold for Neutral</button>
</div>

<div class="dark-grid-3">
  <div class="dark-cell">
    <p class="kicker">Nikon N-Log</p>
    <h3>6 × .CUBE</h3>
    <div class="fmt-row" style="margin-top:10px;"><span class="fmt">Z50 II</span><span class="fmt">Z6III</span><span class="fmt">Z8</span><span class="fmt">Zf</span><span class="fmt">Z9</span></div>
  </div>
  <div class="dark-cell">
    <p class="kicker">DJI D-Log M</p>
    <h3>6 × .CUBE</h3>
    <div class="fmt-row" style="margin-top:10px;"><span class="fmt">Pocket 3</span><span class="fmt">Pocket 4P</span><span class="fmt">Action</span></div>
  </div>
  <div class="dark-cell">
    <p class="kicker">Rec.709 + Stills</p>
    <h3>6 × .CUBE + 6 × .XMP</h3>
    <div class="fmt-row" style="margin-top:10px;"><span class="fmt">Resolve</span><span class="fmt">FCP</span><span class="fmt">Premiere</span><span class="fmt">Lightroom</span></div>
  </div>
</div>

<h2>Shop</h2>
<div class="pricing-2">
  <div class="pricing-cell featured">
    <div class="product-top">
      <h3 style="font-family:'Instrument Serif',serif;font-size:28px;font-weight:400;">Full Pack</h3>
      <span class="mono" style="font-size:22px;font-weight:700;color:#e2a45b;">$19</span>
    </div>
    <div class="fmt-row">
      <span class="fmt">18 .CUBE LUTs</span>
      <span class="fmt">6 Lightroom .XMP</span>
      <span class="fmt">Exposure PDF</span>
      <span class="fmt">Commercial License</span>
    </div>
    <div style="margin-top:8px;"><a class="btn amber" href="{pack_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy Full Pack · $19</a></div>
  </div>
  <div class="pricing-cell">
    <div class="product-top">
      <h3 style="font-family:'Instrument Serif',serif;font-size:28px;font-weight:400;">01 Kissaten Warm</h3>
      <span class="mono" style="font-size:22px;font-weight:700;color:#b8b3aa;">$0</span>
    </div>
    <div class="fmt-row">
      <span class="fmt">3 .CUBE LUTs</span>
      <span class="fmt">1 Lightroom .XMP</span>
      <span class="fmt">Free Sample</span>
    </div>
    <div style="margin-top:8px;"><a class="btn dark-outline" href="{sample_url}" target="_blank" rel="noopener">{ICONS['download']}Download Sample</a></div>
  </div>
</div>
"""
    mobile_bar = f"""
<div class="mobile-bar" id="mobileCtaBar">
  <div><strong style="display:block;font-size:14px;">Asia Café Film</strong><span class="mono" style="font-size:12px;color:#b8b3aa;">18 LUTs + 6 Presets · $19</span></div>
  <a class="btn amber" style="padding:9px 14px;" href="{pack_url}" target="_blank" rel="noopener">Get Pack</a>
</div>
"""
    script = """<script>
(function(){
  var stage = document.getElementById('lutStage');
  var divider = document.getElementById('stageDivider');
  var handle = document.getElementById('stageHandle');
  var label = document.getElementById('stageRightLabel');
  var desc = document.getElementById('stageDesc');
  var holdBtn = document.getElementById('holdNeutral');
  var layers = Array.from(stage.querySelectorAll('.stage-layer'));
  var tabs = Array.from(document.querySelectorAll('#lutTabs .lut-tab'));
  var pct = 50;

  function setPct(v){
    pct = Math.max(2, Math.min(98, v));
    divider.style.left = pct + '%';
    handle.style.left = pct + '%';
    handle.setAttribute('aria-valuenow', Math.round(pct));
    layers.forEach(function(l){
      l.querySelector('.stage-after').style.clipPath = 'inset(0 0 0 ' + pct + '%)';
    });
  }
  function pctFromClientX(cx){
    var r = stage.getBoundingClientRect();
    return ((cx - r.left) / r.width) * 100;
  }

  var dragging = false;
  handle.addEventListener('pointerdown', function(e){
    dragging = true;
    handle.setPointerCapture(e.pointerId);
    setPct(pctFromClientX(e.clientX));
  });
  handle.addEventListener('pointermove', function(e){
    if (!dragging) return;
    setPct(pctFromClientX(e.clientX));
  });
  handle.addEventListener('pointerup', function(){ dragging = false; });
  handle.addEventListener('pointercancel', function(){ dragging = false; });
  handle.addEventListener('keydown', function(e){
    if (e.key === 'ArrowLeft') setPct(pct - 5);
    if (e.key === 'ArrowRight') setPct(pct + 5);
  });
  stage.addEventListener('click', function(e){
    if (e.target === handle) return;
    setPct(pctFromClientX(e.clientX));
  });

  function showNeutral(){ stage.classList.add('show-neutral'); }
  function hideNeutral(){ stage.classList.remove('show-neutral'); }
  holdBtn.addEventListener('pointerdown', showNeutral);
  holdBtn.addEventListener('pointerup', hideNeutral);
  holdBtn.addEventListener('pointerleave', hideNeutral);
  holdBtn.addEventListener('pointercancel', hideNeutral);

  tabs.forEach(function(t){
    t.addEventListener('click', function(){
      var idx = t.dataset.idx;
      tabs.forEach(function(x){ x.classList.toggle('active', x === t); });
      layers.forEach(function(l){ l.classList.toggle('active', l.dataset.layer === idx); });
      label.textContent = t.dataset.name;
      desc.textContent = t.dataset.desc;
    });
  });

  setPct(50);

  var sentinel = document.querySelector('[data-cta-sentinel]');
  var mbar = document.getElementById('mobileCtaBar');
  if (sentinel && mbar && window.IntersectionObserver) {
    new IntersectionObserver(function(entries){
      if (window.innerWidth <= 768) mbar.classList.toggle('visible', !entries[0].isIntersecting);
      else mbar.classList.remove('visible');
    }, { threshold: 0 }).observe(sentinel);
  }
})();
</script>"""
    return page_shell("Asia Café Film: Video LUTs & Lightroom Presets", "18 original video LUTs for Nikon N-Log, DJI D-Log M, Rec.709 plus 6 Lightroom presets.", "luts", body, links, script, dark=True, mobile_bar_html=mobile_bar)


def render_tokyo(cafes, cdn, links, latte_city):
    lc_site = escape(latte_city["site_url"])
    lc_map = latte_city["by_tokyo_name"]
    loops = sorted({c["loop"] for c in cafes})
    fbtns = [
        f'<button class="fbtn active" data-filter="all">All ({len(cafes)})</button>',
        '<button class="fbtn" data-filter="top">Top Picks</button>',
        '<button class="fbtn" data-filter="cash">Cash Only</button>',
    ]
    for lp in loops:
        fbtns.append(f'<button class="fbtn" data-loop="{escape(lp)}">{escape(lp)}</button>')

    photo_cards = []
    index_rows = []
    cup_cards = []
    for idx, c in enumerate(cafes, 1):
        price = f"¥{c['price_jpy']:,}"
        code = escape(c.get("station_code", ""))
        lc = lc_map.get(c["name"])
        search_blob = f"{c['name']} {c['neighborhood']} {c['loop']} {c['order']} {c['verdict']} {code}".lower()
        attrs = f'data-tier="{escape(c.get("tier",""))}" data-cash="{"1" if c.get("cash_only") else "0"}" data-loop="{escape(c["loop"])}" data-search="{escape(search_blob)}"'
        stamps = []
        if c.get("tier") == "top":
            stamps.append('<span class="stamp top">TOP PICK</span>')
        if c.get("cash_only"):
            stamps.append('<span class="stamp cash">CASH ONLY</span>')
        if c.get("reservation"):
            stamps.append('<span class="stamp">RESERVE</span>')

        if c.get("photo"):
            img_url = (lc["photo"] if lc and lc.get("photo") else cdn.get(c["photo"], ""))
            lc_photo_link = (
                f'<a class="text-link" style="font-size:13px;color:var(--accent);" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>'
                if lc else ""
            )
            photo_cards.append(f"""
  <article class="photo-cell filterable" {attrs}>
    <img src="{escape(img_url)}" alt="{escape(c['name'])}" loading="lazy">
    <div class="photo-body">
      <div style="display:flex;justify-content:space-between;gap:8px;align-items:baseline;">
        <h3>{escape(c['name'])}</h3>
        <span class="mono" style="font-size:13px;font-weight:600;white-space:nowrap;">{price}</span>
      </div>
      <div class="mono" style="font-size:12px;color:#4a453e;"><span class="st-code">{code}</span>{escape(c['neighborhood'])}</div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;">{"".join(stamps)}</div>
      <p class="clamp-2">{escape(c['verdict'])}</p>
      <div class="card-actions">
        {lc_photo_link}
        <a class="text-link" style="font-size:13px;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Google Maps &rarr;</a>
      </div>
    </div>
  </article>
""")

        if lc:
            cup_cell = f'<a class="row-cup-link" href="{escape(lc["url"])}" target="_blank" rel="noopener" title="Open {escape(c["name"])} on Latte City"><img class="row-cup" src="{escape(lc["thumb"])}" alt="{escape(lc["order"])} at {escape(c["name"])}" width="48" height="48" loading="lazy" decoding="async"></a>'
            lc_row_link = f'<a class="text-link" style="font-size:12px;color:var(--accent);display:block;margin-top:4px;" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>'
            subline = f'<span class="st-code">{code}</span>{escape(c["neighborhood"])}' if code else escape(c["neighborhood"])
            cup_cards.append(render_cup_card(lc, subline, attrs=attrs, extra_cls="filterable"))
        else:
            cup_cell = f'<span class="row-cup-empty">{idx:02d}</span>'
            lc_row_link = ""

        index_rows.append(f"""
  <div class="index-row filterable" {attrs}>
    <div class="index-num">{idx:02d}</div>
    <div>{cup_cell}</div>
    <div>
      <strong style="display:block;font-size:15px;">{escape(c['name'])}</strong>
      <div class="mono" style="font-size:12px;color:#4a453e;margin-top:2px;"><span class="st-code">{code}</span>{escape(c.get('station', c['neighborhood']))}</div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px;">{"".join(stamps)}</div>
    </div>
    <div class="col-hide" style="font-size:14px;"><strong>Order:</strong> {escape(c['order'])}</div>
    <div class="col-hide" style="font-size:14px;color:#4a453e;">{escape(c['verdict'])}</div>
    <div class="index-price">
      <div>{price}</div>
      {lc_row_link}
      <a class="text-link" style="font-size:12px;display:block;margin-top:4px;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Maps &rarr;</a>
    </div>
  </div>
""")

    pack_url = escape(links["products"]["tokyo-pack"])
    pass_url = escape(links["products"]["all-asia-pass"])
    tokyo_mini = "".join(
        f'<img src="{escape(lc_map[n]["thumb"])}" alt="" width="36" height="36" loading="lazy">'
        for n in ["Leaves Coffee Roasters", "Glitch Coffee & Roasters", "Nadoya no Katte"]
        if n in lc_map
    )
    body = f"""
<section class="split-header" data-cta-sentinel>
  <div>
    <span class="zone-tag free">Free Guide</span>
    <h1 style="margin-top:10px;">Tokyo · 32 Cafés</h1>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val">32</span><span class="stat-lbl">Stops</span></div>
      <div class="stat-item"><span class="stat-val">15</span><span class="stat-lbl">Days</span></div>
      <div class="stat-item"><span class="stat-val">28</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
  </div>
  <div class="pack-box">
    <div class="product-top">
      <h3 style="font-family:'Instrument Serif',serif;font-size:24px;font-weight:400;">Tokyo Offline Map</h3>
      <span class="product-price" style="font-size:18px;">$12</span>
    </div>
    <div class="fmt-row" style="margin:10px 0 14px;">
      <span class="fmt">KML Map</span>
      <span class="fmt">Loop PDF</span>
      <span class="fmt">Offline</span>
    </div>
    <a class="btn ink" style="width:100%;" href="{pack_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy Tokyo Pack · $12</a>
    <div class="pack-upgrade" id="pass">
      <strong>All-Asia Pass ($29):</strong> Tokyo + Bangkok + Budget CSV + Saigon. <a href="{pass_url}" target="_blank" rel="noopener">Buy Pass &#8599;</a>
    </div>
  </div>
</section>

<div class="lc-banner">
  <div class="lc-mini-cups">
    <div class="lc-mini-thumbs">{tokyo_mini}</div>
    <span class="mono" style="font-size:12.5px;color:#4a453e;"><strong>Latte City</strong> · 28 Tokyo cups &amp; films</span>
  </div>
  <div class="lc-banner-links">
    <a class="btn subtle" href="{lc_site}/tokyo/" target="_blank" rel="noopener">28 Cups &#8599;</a>
    <a class="btn subtle" href="{lc_site}/map/?city=Tokyo" target="_blank" rel="noopener">Pin Map &#8599;</a>
  </div>
</div>

<div class="filter-bar">
  <div class="filter-inner">
    <input class="search-in" id="cafeSearch" type="search" placeholder="Search café, station, drink...">
    {"".join(fbtns)}
    <div class="view-switch" role="group" aria-label="View mode">
      <button class="vbtn active" data-view="index" type="button">Index</button>
      <button class="vbtn" data-view="cups" type="button">Overhead Cups ({len(cup_cards)})</button>
    </div>
  </div>
</div>

<div id="cupGridWrap" hidden>
  <div class="band-head">
    <h2>Tokyo Overhead Cups · Latte City View</h2>
    <span class="mono" style="font-size:12px;color:#4a453e;" id="cupCount">{len(cup_cards)} CUPS</span>
  </div>
  <div class="cup-grid" id="cupGrid">
    {"".join(cup_cards)}
  </div>
</div>

<div id="indexViewWrap">
  <div id="photoBandWrap">
    <div class="band-head">
      <h2>Visual Highlights · 12 Photographed Stops</h2>
      <span class="mono" style="font-size:12px;color:#4a453e;">SHOT ON NIKON Z50 II</span>
    </div>
    <div class="photo-band-grid" id="photoBandGrid">
      {"".join(photo_cards)}
    </div>
  </div>

  <div class="band-head">
    <h2>Complete 32-Stop Field Index</h2>
    <span class="mono" style="font-size:12px;color:#4a453e;" id="matchCount">32 STOPS</span>
  </div>
  <div class="index-list" id="indexList">
    {"".join(index_rows)}
  </div>
</div>

<h2>Where I Stayed</h2>
<div class="stays-grid">
  <div class="stay-cell">
    <div><p class="kicker">Shibuya · ~$75/night</p><h3>The Millennials Shibuya</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Best lounge &amp; walkability.</p></div>
    <a class="btn subtle" href="/go/millennials-shibuya" target="_blank" rel="noopener">Agoda &#8599;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Ichigaya · ~$47/night</p><h3>First Cabin Ichigaya</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Standing cabin + indoor onsen.</p></div>
    <a class="btn subtle" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Agoda &#8599;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Data &amp; Transit</p><h3>Japan eSIM &amp; Transfers</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Instant Narita arrival data.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">Saily &#8599;</a>
      <a class="btn subtle" href="/go/klook-japan" target="_blank" rel="noopener">Klook &#8599;</a>
    </div>
  </div>
</div>
"""
    mobile_bar = f"""
<div class="mobile-bar" id="mobileCtaBar">
  <div><strong style="display:block;font-size:14px;">Tokyo 32 Map + PDF</strong><span class="mono" style="font-size:12px;color:#4a453e;">Offline KML + Loops · $12</span></div>
  <a class="btn ink" style="padding:9px 14px;" href="{pack_url}" target="_blank" rel="noopener">Get Pack</a>
</div>
"""
    script = """<script>
(function(){
  var photoWrap = document.getElementById('photoBandWrap');
  var indexWrap = document.getElementById('indexViewWrap');
  var cupWrap = document.getElementById('cupGridWrap');
  var photoCards = Array.from(document.querySelectorAll('#photoBandGrid .filterable'));
  var rows = Array.from(document.querySelectorAll('#indexList .filterable'));
  var cupCards = Array.from(document.querySelectorAll('#cupGrid .filterable'));
  var btns = Array.from(document.querySelectorAll('.fbtn'));
  var vbtns = Array.from(document.querySelectorAll('.vbtn'));
  var search = document.getElementById('cafeSearch');
  var countEl = document.getElementById('matchCount');
  var cupCountEl = document.getElementById('cupCount');
  var mode = 'all';
  var loopVal = '';

  function matches(el, q){
    var ok = true;
    if (mode === 'top') ok = el.dataset.tier === 'top';
    else if (mode === 'cash') ok = el.dataset.cash === '1';
    else if (mode === 'loop') ok = el.dataset.loop === loopVal;
    if (ok && q) ok = el.dataset.search.indexOf(q) !== -1;
    return ok;
  }
  function apply(){
    var q = (search.value || '').trim().toLowerCase();
    var pShown = 0;
    photoCards.forEach(function(c){
      var ok = matches(c, q);
      c.style.display = ok ? '' : 'none';
      if (ok) pShown++;
    });
    photoWrap.style.display = pShown > 0 ? '' : 'none';
    var rShown = 0;
    rows.forEach(function(r){
      var ok = matches(r, q);
      r.style.display = ok ? '' : 'none';
      if (ok) rShown++;
    });
    countEl.textContent = rShown + ' STOPS';
    var cShown = 0;
    cupCards.forEach(function(c){
      var ok = matches(c, q);
      c.style.display = ok ? '' : 'none';
      if (ok) cShown++;
    });
    cupCountEl.textContent = cShown + ' CUPS';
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
  vbtns.forEach(function(v){
    v.addEventListener('click', function(){
      vbtns.forEach(function(x){ x.classList.toggle('active', x === v); });
      var cupsMode = v.dataset.view === 'cups';
      cupWrap.hidden = !cupsMode;
      indexWrap.hidden = cupsMode;
    });
  });
  search.addEventListener('input', apply);

  var sentinel = document.querySelector('[data-cta-sentinel]');
  var mbar = document.getElementById('mobileCtaBar');
  if (sentinel && mbar && window.IntersectionObserver) {
    new IntersectionObserver(function(entries){
      if (window.innerWidth <= 768) mbar.classList.toggle('visible', !entries[0].isIntersecting);
      else mbar.classList.remove('visible');
    }, { threshold: 0 }).observe(sentinel);
  }
})();
</script>"""
    return page_shell("Tokyo 32 Cafés: Specialty Coffee Atlas", "All 32 specialty cafés visited in Tokyo with station codes, Latte City overhead cups, prices, orders, and Google Maps links.", "tokyo", body, links, script, mobile_bar_html=mobile_bar)


def render_bangkok(cafes, links, latte_city):
    lc_site = escape(latte_city["site_url"])
    lc_map = latte_city["by_bangkok_name"]
    loops = sorted({c["loop"] for c in cafes})
    fbtns = [
        f'<button class="fbtn active" data-filter="all">All ({len(cafes)})</button>',
        '<button class="fbtn" data-filter="top">Top Picks</button>',
        '<button class="fbtn" data-filter="work">Laptop OK</button>',
    ]
    for lp in loops:
        fbtns.append(f'<button class="fbtn" data-loop="{escape(lp)}">{escape(lp)}</button>')

    cells = []
    cup_cards = []
    for idx, c in enumerate(cafes, 1):
        price = f"฿{c['price_thb']}" if c.get("price_thb") else "Included"
        lc = lc_map.get(c["name"])
        search_blob = f"{c['name']} {c['neighborhood']} {c['loop']} {c['order']} {c['verdict']}".lower()
        attrs = f'data-tier="{escape(c.get("tier",""))}" data-work="{"1" if c.get("work_friendly") else "0"}" data-loop="{escape(c["loop"])}" data-search="{escape(search_blob)}"'
        stamps = []
        if c.get("tier") == "top":
            stamps.append('<span class="stamp top">TOP PICK</span>')
        if c.get("work_friendly"):
            stamps.append('<span class="stamp">LAPTOP OK</span>')

        if lc:
            cup_thumb = f'<a class="row-cup-link" href="{escape(lc["url"])}" target="_blank" rel="noopener" title="Open {escape(c["name"])} on Latte City"><img class="row-cup" src="{escape(lc["thumb"])}" alt="{escape(lc["order"])} at {escape(c["name"])}" width="48" height="48" loading="lazy" decoding="async"></a>'
            lc_action = f'<a class="text-link" style="font-size:13px;color:var(--accent);" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>'
            cup_cards.append(render_cup_card(lc, f"{escape(c['neighborhood'])} · {escape(c['loop'])}", attrs=attrs, extra_cls="filterable"))
        else:
            cup_thumb = f'<span class="row-cup-empty">{idx:02d}</span>'
            lc_action = ""

        cells.append(f"""
  <article class="bkk-cell filterable" {attrs}>
    <div class="bkk-top">
      {cup_thumb}
      <div class="bkk-top-meta">
        <div style="display:flex;justify-content:space-between;gap:10px;align-items:baseline;">
          <h3><span class="mono" style="font-size:12px;color:#4a453e;margin-right:6px;">{idx:02d}</span>{escape(c['name'])}</h3>
          <span class="mono" style="font-size:13px;font-weight:600;white-space:nowrap;">{price}</span>
        </div>
        <div class="mono" style="font-size:12px;color:#4a453e;">{escape(c['neighborhood'])} · {escape(c['loop'])}</div>
      </div>
    </div>
    <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:4px;">{"".join(stamps)}</div>
    <p style="margin:4px 0 0;font-size:14px;"><strong>Order:</strong> {escape(c['order'])}</p>
    <p style="margin:0;font-size:14px;color:#4a453e;">{escape(c['verdict'])}</p>
    <div class="card-actions">
      {lc_action}
      <a class="text-link" style="font-size:13px;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Google Maps &rarr;</a>
    </div>
  </article>
""")

    pack_url = escape(links["products"]["bangkok-pack"])
    pass_url = escape(links["products"]["all-asia-pass"])
    bkk_mini = "".join(
        f'<img src="{escape(lc_map[n]["thumb"])}" alt="" width="36" height="36" loading="lazy">'
        for n in ["WWAPORTAL", "The First Espresso Roaster", "Hacking Coffee Flagship"]
        if n in lc_map
    )
    body = f"""
<section class="split-header" data-cta-sentinel>
  <div>
    <span class="zone-tag free">Free Guide</span>
    <h1 style="margin-top:10px;">Bangkok · 27 Cafés</h1>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val">27</span><span class="stat-lbl">Stops</span></div>
      <div class="stat-item"><span class="stat-val">14</span><span class="stat-lbl">Days</span></div>
      <div class="stat-item"><span class="stat-val">23</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
  </div>
  <div class="pack-box">
    <div class="product-top">
      <h3 style="font-family:'Instrument Serif',serif;font-size:24px;font-weight:400;">Bangkok Offline Map</h3>
      <span class="product-price" style="font-size:18px;">$12</span>
    </div>
    <div class="fmt-row" style="margin:10px 0 14px;">
      <span class="fmt">KML Map</span>
      <span class="fmt">District PDF</span>
      <span class="fmt">Offline</span>
    </div>
    <a class="btn ink" style="width:100%;" href="{pack_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy Bangkok Pack · $12</a>
    <div class="pack-upgrade">
      <strong>All-Asia Pass ($29):</strong> Tokyo + Bangkok + Budget CSV + Saigon. <a href="{pass_url}" target="_blank" rel="noopener">Buy Pass &#8599;</a>
    </div>
  </div>
</section>

<div class="lc-banner">
  <div class="lc-mini-cups">
    <div class="lc-mini-thumbs">{bkk_mini}</div>
    <span class="mono" style="font-size:12.5px;color:#4a453e;"><strong>Latte City</strong> · 23 Bangkok cups &amp; films</span>
  </div>
  <div class="lc-banner-links">
    <a class="btn subtle" href="{lc_site}/bangkok/" target="_blank" rel="noopener">23 Cups &#8599;</a>
    <a class="btn subtle" href="{lc_site}/map/?city=Bangkok" target="_blank" rel="noopener">Pin Map &#8599;</a>
  </div>
</div>

<div class="filter-bar">
  <div class="filter-inner">
    <input class="search-in" id="cafeSearch" type="search" placeholder="Search café, area, drink...">
    {"".join(fbtns)}
    <div class="view-switch" role="group" aria-label="View mode">
      <button class="vbtn active" data-view="cards" type="button">All 27 Details</button>
      <button class="vbtn" data-view="cups" type="button">Overhead Cups ({len(cup_cards)})</button>
    </div>
  </div>
</div>

<div id="cupGridWrap" hidden>
  <div class="band-head">
    <h2>Bangkok Overhead Cups · Latte City View</h2>
    <span class="mono" style="font-size:12px;color:#4a453e;" id="cupCount">{len(cup_cards)} CUPS</span>
  </div>
  <div class="cup-grid" id="cupGrid">
    {"".join(cup_cards)}
  </div>
</div>

<div id="cardsViewWrap">
  <div class="band-head">
    <h2>Bangkok 27-Stop Pocket Index</h2>
    <span class="mono" style="font-size:12px;color:#4a453e;" id="matchCount">27 STOPS</span>
  </div>
  <div class="bkk-grid" id="bkkGrid">
    {"".join(cells)}
  </div>
</div>

<h2>Bangkok Essentials</h2>
<div class="stays-grid">
  <div class="stay-cell">
    <div><p class="kicker">Stays</p><h3>Phrom Phong, Asok &amp; Ari</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Walkable to BTS coffee loops.</p></div>
    <a class="btn subtle" href="/go/bangkok-hotels" target="_blank" rel="noopener">Agoda &#8599;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Data</p><h3>Thailand eSIM</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Instant BKK airport data.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">Saily &#8599;</a>
      <a class="btn subtle" href="/go/esim-airalo" target="_blank" rel="noopener">Airalo &#8599;</a>
    </div>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">FX &amp; Cover</p><h3>Wise &amp; SafetyWing</h3><p style="margin:0;font-size:13.5px;color:#4a453e;">Low-fee THB card + travel cover.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/wise-card" target="_blank" rel="noopener">Wise &#8599;</a>
      <a class="btn subtle" href="/go/safetywing" target="_blank" rel="noopener">SafetyWing &#8599;</a>
    </div>
  </div>
</div>
"""
    mobile_bar = f"""
<div class="mobile-bar" id="mobileCtaBar">
  <div><strong style="display:block;font-size:14px;">Bangkok 27 Map + PDF</strong><span class="mono" style="font-size:12px;color:#4a453e;">Offline KML + PDF · $12</span></div>
  <a class="btn ink" style="padding:9px 14px;" href="{pack_url}" target="_blank" rel="noopener">Get Pack</a>
</div>
"""
    script = """<script>
(function(){
  var cardsWrap = document.getElementById('cardsViewWrap');
  var cupWrap = document.getElementById('cupGridWrap');
  var cells = Array.from(document.querySelectorAll('#bkkGrid .filterable'));
  var cupCards = Array.from(document.querySelectorAll('#cupGrid .filterable'));
  var btns = Array.from(document.querySelectorAll('.fbtn'));
  var vbtns = Array.from(document.querySelectorAll('.vbtn'));
  var search = document.getElementById('cafeSearch');
  var countEl = document.getElementById('matchCount');
  var cupCountEl = document.getElementById('cupCount');
  var mode = 'all';
  var loopVal = '';

  function matches(el, q){
    var ok = true;
    if (mode === 'top') ok = el.dataset.tier === 'top';
    else if (mode === 'work') ok = el.dataset.work === '1';
    else if (mode === 'loop') ok = el.dataset.loop === loopVal;
    if (ok && q) ok = el.dataset.search.indexOf(q) !== -1;
    return ok;
  }
  function apply(){
    var q = (search.value || '').trim().toLowerCase();
    var shown = 0;
    cells.forEach(function(c){
      var ok = matches(c, q);
      c.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    countEl.textContent = shown + ' STOPS';
    var cShown = 0;
    cupCards.forEach(function(c){
      var ok = matches(c, q);
      c.style.display = ok ? '' : 'none';
      if (ok) cShown++;
    });
    cupCountEl.textContent = cShown + ' CUPS';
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
  vbtns.forEach(function(v){
    v.addEventListener('click', function(){
      vbtns.forEach(function(x){ x.classList.toggle('active', x === v); });
      var cupsMode = v.dataset.view === 'cups';
      cupWrap.hidden = !cupsMode;
      cardsWrap.hidden = cupsMode;
    });
  });
  search.addEventListener('input', apply);

  var sentinel = document.querySelector('[data-cta-sentinel]');
  var mbar = document.getElementById('mobileCtaBar');
  if (sentinel && mbar && window.IntersectionObserver) {
    new IntersectionObserver(function(entries){
      if (window.innerWidth <= 768) mbar.classList.toggle('visible', !entries[0].isIntersecting);
      else mbar.classList.remove('visible');
    }, { threshold: 0 }).observe(sentinel);
  }
})();
</script>"""
    return page_shell("Bangkok 27 Cafés: Specialty Coffee Atlas", "All 27 specialty cafés visited in Bangkok with Latte City overhead cups, prices, orders, and Google Maps links.", "bangkok", body, links, script, mobile_bar_html=mobile_bar)


def render_japan_cost(links):
    pass_url = escape(links["products"]["all-asia-pass"])
    body = f"""
<section class="split-header">
  <div>
    <span class="zone-tag free">Free Trip Receipt</span>
    <h1 style="margin-top:10px;">Japan · 15 Nights</h1>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val">$2,300</span><span class="stat-lbl">Total Core</span></div>
      <div class="stat-item"><span class="stat-val">15</span><span class="stat-lbl">Nights</span></div>
      <div class="stat-item"><span class="stat-val">~$153</span><span class="stat-lbl">Per Day</span></div>
    </div>
  </div>
  <div class="pack-box">
    <div class="product-top">
      <h3 style="font-family:'Instrument Serif',serif;font-size:24px;font-weight:400;">All-Asia Pass</h3>
      <span class="product-price" style="font-size:18px;">$29</span>
    </div>
    <div class="fmt-row" style="margin:10px 0 14px;">
      <span class="fmt">Budget CSV</span>
      <span class="fmt">Tokyo KML</span>
      <span class="fmt">Bangkok KML</span>
      <span class="fmt">+Saigon</span>
    </div>
    <a class="btn ink" style="width:100%;" href="{pass_url}" target="_blank" rel="noopener">{ICONS['bag']}Buy All-Asia Pass · $29</a>
  </div>
</section>

<div class="cost-spread">
  <div>
    <div class="receipt-paper">
      <div class="rc-head">
        <strong style="font-size:15px;">TOKYO · 15 NIGHTS · 1 PERSON</strong><br>
        <span style="font-size:12px;color:#4a453e;">AUG 28 TO SEP 12, 2026 · RECONCILED LEDGER</span>
      </div>
      <div class="rc-row"><span>Resol Poshtel Asakusa (3n)</span><span>$123</span></div>
      <div class="rc-row"><span>First Cabin Ichigaya (4n)</span><span>$188</span></div>
      <div class="rc-row"><span>The Millennials Shibuya (8n)</span><span>$585</span></div>
      <div class="rc-row"><span>25 Cafés on Card</span><span>$264</span></div>
      <div class="rc-row"><span>Traced Cash Cafés (5 stops)</span><span>$104</span></div>
      <div class="rc-row"><span>Meals &amp; Snacks (Card + Cash)</span><span>$358</span></div>
      <div class="rc-row"><span>In-Tokyo Trains &amp; 2 Ubers</span><span>$154</span></div>
      <div class="rc-row"><span>Home Airport Transfers</span><span>$60</span></div>
      <div class="rc-row"><span>eSIM &amp; Small Items</span><span>$163</span></div>
      <div class="rc-row"><span>Round-Trip Flights + 4kg Bag</span><span>$234</span></div>
      <div class="rc-row" id="visaRow"><span>Japan Visa + PH Travel Tax</span><span id="visaAmt">$67</span></div>
      <div class="rc-row total"><span>TOTAL CORE TRIP</span><span id="totalAmt">$2,300</span></div>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:#4a453e;margin-top:6px;">
        <span>Daily average (15 days)</span><span id="dailyAmt">~$153 / day</span>
      </div>
      <label class="toggle-box">
        <input type="checkbox" id="exemptToggle" style="margin-top:3px;">
        <span><strong>Visa-exempt passport? (US / UK / EU / AU / SG)</strong><br><span style="color:#4a453e;font-size:13px;">Exclude $67 Japan tourist visa and Philippine travel tax.</span></span>
      </label>
      <p style="margin:12px 0 0;font-size:12px;color:#4a453e;">Ceiling if all untracked cash (~¥33,650) went to trip spend: ~$2,500. Personal shopping tracked separately ($2,148 net).</p>
    </div>

    <div class="bar-list">
      <div class="bar-row"><div class="bar-top"><span>Capsule Hotels (15 nights)</span><span>39% · $896</span></div><div class="bar-track"><div class="bar-fill acc" style="width:39%;"></div></div></div>
      <div class="bar-row"><div class="bar-top"><span>Food &amp; 32 Cafés</span><span>27% · $622</span></div><div class="bar-track"><div class="bar-fill" style="width:27%;"></div></div></div>
      <div class="bar-row"><div class="bar-top"><span>Flights, Bag &amp; Visa</span><span>13% · $301</span></div><div class="bar-track"><div class="bar-fill" style="width:13%;"></div></div></div>
      <div class="bar-row"><div class="bar-top"><span>Trains &amp; Transfers</span><span>9% · $214</span></div><div class="bar-track"><div class="bar-fill" style="width:9%;"></div></div></div>
      <div class="bar-row"><div class="bar-top"><span>eSIM &amp; Misc</span><span>7% · $163</span></div><div class="bar-track"><div class="bar-fill" style="width:7%;"></div></div></div>
      <div class="bar-row"><div class="bar-top"><span>Traced Cash Coffee</span><span>5% · $104</span></div><div class="bar-track"><div class="bar-fill" style="width:5%;"></div></div></div>
    </div>
  </div>

  <div>
    <div class="note-card">
      <p class="kicker">01 · Capsules (~$60/night)</p>
      <p style="margin:0;font-size:14px;color:#4a453e;">Left budget for 32 cafés. Would book more nights at The Millennials.</p>
    </div>
    <div class="note-card">
      <p class="kicker">02 · Biggest Regret ($24 Uber)</p>
      <p style="margin:0;font-size:14px;color:#4a453e;">Ichigaya to Shibuya took 23 min; the train was faster and $2.</p>
    </div>
    <div class="note-card">
      <p class="kicker">03 · Coffee Range ($11 to $64)</p>
      <p style="margin:0;font-size:14px;color:#4a453e;">Leaves ($11) was best value; Glitch ($48) was worth the splurge.</p>
    </div>

    <p class="mono" style="font-size:12px;color:#4a453e;margin:22px 0 8px;">STAYS &amp; TOOLS</p>
    <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
      <div><h3 style="margin:0;">The Millennials Shibuya</h3><span class="mono" style="font-size:12px;color:#4a453e;">~$75/night · Best lounge</span></div>
      <a class="btn subtle" href="/go/millennials-shibuya" target="_blank" rel="noopener">Agoda &#8599;</a>
    </div>
    <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
      <div><h3 style="margin:0;">First Cabin Ichigaya</h3><span class="mono" style="font-size:12px;color:#4a453e;">~$47/night · Indoor onsen</span></div>
      <a class="btn subtle" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Agoda &#8599;</a>
    </div>
    <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
      <div><h3 style="margin:0;">Resol Poshtel Asakusa</h3><span class="mono" style="font-size:12px;color:#4a453e;">~$41/night · Budget pod</span></div>
      <a class="btn subtle" href="/go/resol-asakusa" target="_blank" rel="noopener">Agoda &#8599;</a>
    </div>
    <div class="note-card">
      <h3>eSIM, FX &amp; Cover</h3>
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;">
        <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">Saily &#8599;</a>
        <a class="btn subtle" href="/go/klook-esim" target="_blank" rel="noopener">Klook &#8599;</a>
        <a class="btn subtle" href="/go/wise-card" target="_blank" rel="noopener">Wise &#8599;</a>
        <a class="btn subtle" href="/go/safetywing" target="_blank" rel="noopener">SafetyWing &#8599;</a>
      </div>
    </div>
  </div>
</div>
"""
    script = """<script>
(function(){
  var t = document.getElementById('exemptToggle');
  var row = document.getElementById('visaRow');
  var vAmt = document.getElementById('visaAmt');
  var tot = document.getElementById('totalAmt');
  var day = document.getElementById('dailyAmt');
  t.addEventListener('change', function(){
    row.classList.toggle('struck', t.checked);
    vAmt.textContent = t.checked ? '$0' : '$67';
    tot.textContent = t.checked ? '$2,233' : '$2,300';
    day.textContent = t.checked ? '~$149 / day' : '~$153 / day';
  });
})();
</script>"""
    return page_shell("How Much 2 Weeks in Japan Cost Me ($2,300 Receipt)", "Exact 15-day Tokyo trip receipt: capsule hotels, 32 cafés, food, transit, eSIM, and flights.", "japan-cost", body, links, script)


def render_gear(gear_items, cdn, links):
    street = cdn.get("hero/gear-kit.jpg", "")
    groups = []
    seen = []
    for g in gear_items:
        if g["category"] not in seen:
            seen.append(g["category"])
    for cat in seen:
        rows = []
        for g in gear_items:
            if g["category"] != cat:
                continue
            cta = escape(g.get("cta_label", "Check item"))
            rows.append(f"""
  <div class="spec-row">
    <div>
      <h3>{escape(g['name'])}</h3>
      <div class="mono" style="font-size:12px;color:#4a453e;">{escape(g['role'])}</div>
    </div>
    <p style="margin:0;font-size:14px;color:#4a453e;">{escape(g['note'])}</p>
    <div><a class="btn subtle" href="/go/{escape(g['slug'])}" target="_blank" rel="noopener">{cta} &rarr;</a></div>
  </div>
""")
        groups.append(f'<div class="spec-group"><div class="band-head"><h2>{escape(cat)}</h2></div>{"".join(rows)}</div>')

    body = f"""
<section class="gear-hero">
  <div class="gear-hero-in">
    <span class="zone-tag free" style="align-self:flex-start;">Free Kit List</span>
    <h1 style="margin-top:10px;">Camera &amp; Carry Kit</h1>
    <div class="stat-strip">
      <div class="stat-item"><span class="stat-val">2</span><span class="stat-lbl">Cameras</span></div>
      <div class="stat-item"><span class="stat-val">1</span><span class="stat-lbl">Backpack</span></div>
      <div class="stat-item"><span class="stat-val">15</span><span class="stat-lbl">Days</span></div>
    </div>
  </div>
  <img src="{escape(street)}" alt="Minimal travel camera and carry kit">
</section>

<div style="background:#0d0d0e;color:#f4f2ee;padding:18px 22px;margin-top:20px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;border:1px solid #27272c;border-radius:3px;">
  <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;">
    <strong style="font-family:'Instrument Serif',serif;font-size:26px;font-weight:400;">Asia Café Film LUTs</strong>
    <span class="mono" style="font-size:15px;font-weight:700;color:#e2a45b;">$19</span>
    <span class="fmt" style="border-color:#27272c;background:#161619;color:#b8b3aa;">18 .CUBE</span>
    <span class="fmt" style="border-color:#27272c;background:#161619;color:#b8b3aa;">6 .XMP</span>
  </div>
  <a class="btn amber" href="/luts">{ICONS['bag']}Shop LUTs &rarr;</a>
</div>

{"".join(groups)}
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
    latte_city = json.loads((DATA / "latte_city.json").read_text(encoding="utf-8"))
    series = json.loads((DATA / "series_manifest.json").read_text(encoding="utf-8"))

    post_ctx = {
        "tokyo": tokyo,
        "bangkok": bangkok,
        "gear": gear,
        "latte_city": latte_city,
        "cdn": cdn,
        "series": series,
        "links": links,
    }
    posts = render_all_posts(DIST, page_shell, post_ctx)

    (DIST / "index.html").write_text(render_home(cdn, links, latte_city, series, posts), encoding="utf-8")
    (DIST / "luts.html").write_text(render_luts(cdn, links), encoding="utf-8")
    (DIST / "tokyo.html").write_text(render_tokyo(tokyo, cdn, links, latte_city), encoding="utf-8")
    (DIST / "bangkok.html").write_text(render_bangkok(bangkok, links, latte_city), encoding="utf-8")
    (DIST / "japan-cost.html").write_text(render_japan_cost(links), encoding="utf-8")
    (DIST / "gear.html").write_text(render_gear(gear, cdn, links), encoding="utf-8")

    build_nginx(links)
    print(f"Built dist/ ({len(posts)} interactive posts + 6 core pages) and nginx.conf")


if __name__ == "__main__":
    main()
