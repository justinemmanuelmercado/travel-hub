import csv
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONFIG = ROOT / "config"
DIST = ROOT / "dist"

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
  --bg: #f5f2eb;
  --surface: #ffffff;
  --recess: #ede9df;
  --ink: #141210;
  --muted: #4a453e;
  --line: #d8d2c6;
  --accent: #8b4f2b;
  --accent-ink: #faf8f4;
  --cash: #963428;
  --dark-bg: #0d0d0e;
  --dark-surface: #161619;
  --dark-line: #27272c;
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
  background: rgba(245, 242, 235, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}
body.dark-page header.site-head {
  background: rgba(13, 13, 14, 0.94);
  border-bottom-color: var(--dark-line);
}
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

.hub-intro {
  padding: 28px 0 6px;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px 24px;
  flex-wrap: wrap;
}
.hub-intro h1 {
  font-size: clamp(30px, 4vw, 44px);
  margin: 0;
}
.sec-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  flex-wrap: wrap;
  margin: 34px 0 14px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--ink);
}
.sec-label {
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink);
  margin: 0;
}
.sec-meta {
  font-family: "JetBrains Mono", monospace;
  font-size: 12px;
  color: var(--muted);
}
.hub-grid-2 {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
}
.hub-card {
  display: flex;
  flex-direction: column;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 3px;
  overflow: hidden;
  box-shadow: 0 1px 2px rgba(20, 18, 16, 0.05);
  transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
  text-decoration: none;
  color: inherit;
}
.hub-card:hover {
  opacity: 1;
  transform: translateY(-2px);
  border-color: var(--ink);
  box-shadow: 0 10px 24px -14px rgba(20, 18, 16, 0.28);
}
.hub-card.dark {
  background: var(--dark-bg);
  color: var(--dark-ink);
  border-color: #2c2c33;
}
.hub-card.dark:hover { border-color: var(--amber); }
.hub-card-body {
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  flex: 1;
}
.hub-card-foot {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding: 12px 18px;
  border-top: 1px solid var(--line);
  background: var(--bg);
  font-size: 13.5px;
  font-weight: 600;
}
.hub-card.dark .hub-card-foot {
  border-top-color: var(--dark-line);
  background: var(--dark-surface);
}
.hub-arrow {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--accent);
  transition: transform 0.16s ease;
}
.hub-card.dark .hub-arrow { color: var(--amber); }
.hub-card:hover .hub-arrow { transform: translateX(3px); }
.guide-media {
  position: relative;
  aspect-ratio: 16 / 10;
  background: var(--recess);
  overflow: hidden;
  border-bottom: 1px solid var(--line);
}
.guide-media > img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.4s ease;
}
.hub-card:hover .guide-media > img { transform: scale(1.02); }
.media-pill {
  position: absolute;
  top: 12px;
  left: 12px;
  padding: 4px 9px;
  background: rgba(20, 18, 16, 0.86);
  color: #faf8f4;
  font-family: "JetBrains Mono", monospace;
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  z-index: 3;
}
.bkk-cups-stage {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 18px;
  background: var(--recess);
}
.bkk-cups-stage img {
  width: 34%;
  max-width: 150px;
  aspect-ratio: 1;
  object-fit: contain;
  margin-left: -18px;
  filter: drop-shadow(0 8px 14px rgba(20, 18, 16, 0.16));
  transition: transform 0.4s ease;
}
.bkk-cups-stage img:first-child { margin-left: 0; }
.bkk-cups-stage img:nth-child(2) { transform: scale(1.1); z-index: 2; }
.hub-card:hover .bkk-cups-stage img:first-child { transform: rotate(-10deg); }
.hub-card:hover .bkk-cups-stage img:nth-child(2) { transform: scale(1.12) rotate(-8deg); }
.hub-card:hover .bkk-cups-stage img:last-child { transform: rotate(10deg); }
.chip-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.chip {
  font-family: "JetBrains Mono", monospace;
  font-size: 11.5px;
  padding: 3px 8px;
  border: 1px solid var(--line);
  background: var(--bg);
  color: var(--muted);
}
.hub-card.dark .chip {
  border-color: var(--dark-line);
  background: var(--dark-surface);
  color: var(--dark-muted);
}
.mini-receipt {
  padding: 14px 16px;
  background: #faf8f4;
  border: 1px dashed #bfb7a8;
  font-family: "JetBrains Mono", monospace;
  font-size: 12.5px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.mr-row {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  color: var(--muted);
}
.mr-row.total {
  border-top: 1.5px solid var(--ink);
  padding-top: 8px;
  margin-top: 2px;
  color: var(--ink);
  font-weight: 700;
  font-size: 14px;
}
.mini-spec {
  display: flex;
  flex-direction: column;
  border-top: 1px solid var(--line);
}
.ms-row {
  display: grid;
  grid-template-columns: 82px 1fr;
  gap: 10px;
  padding: 8px 0;
  border-bottom: 1px solid var(--line);
  font-size: 13.5px;
  align-items: baseline;
}
.ms-k {
  font-family: "JetBrains Mono", monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--muted);
}
.ms-v { font-weight: 600; color: var(--ink); }
.lut-split-thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: #000000;
  border-bottom: 1px solid var(--dark-line);
}
.lut-split-thumb img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.lut-split-thumb img.lut-after-img { clip-path: inset(0 0 0 50%); }
.lut-split-line {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 50%;
  width: 2px;
  background: #faf8f4;
  z-index: 3;
}
.lut-split-tag {
  position: absolute;
  bottom: 10px;
  padding: 3px 7px;
  background: rgba(13, 13, 14, 0.84);
  color: #faf8f4;
  font-family: "JetBrains Mono", monospace;
  font-size: 10.5px;
  letter-spacing: 0.06em;
  z-index: 4;
}
.lut-split-tag.left { left: 10px; }
.lut-split-tag.right { right: 10px; }
.mini-list {
  display: flex;
  flex-direction: column;
  border-top: 1px solid var(--line);
}
.ml-row {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding: 8px 0;
  border-bottom: 1px solid var(--line);
  font-size: 13.5px;
  align-items: baseline;
}
.ml-meta {
  font-family: "JetBrains Mono", monospace;
  font-size: 11.5px;
  color: var(--muted);
  white-space: nowrap;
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
  padding: 7px 12px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  border-radius: 2px;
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
  .split-header, .cost-spread, .gear-hero, .pricing-2, .hub-grid-2 { grid-template-columns: 1fr; }
  .stays-grid, .dark-grid-3, .photo-band-grid { grid-template-columns: 1fr; }
  .cup-grid { grid-template-columns: repeat(2, 1fr); }
  .bkk-grid { grid-template-columns: 1fr; }
  .index-row { grid-template-columns: 48px 1fr 94px; gap: 10px; }
  .index-row .col-hide, .index-row .index-num { display: none; }
  .spec-row { grid-template-columns: 1fr; gap: 10px; }
}
@media (max-width: 640px) {
  body { font-size: 15px; }
  .wrap { padding: 0 16px; }
  header.site-head { position: static; }
  .nav-row { flex-direction: column; align-items: stretch; padding: 12px 0; gap: 10px; }
  .nav-links {
    display: grid;
    grid-template-columns: repeat(6, auto);
    justify-content: space-between;
    gap: 4px;
    font-size: 12.5px;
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


def page_shell(title, desc, active, body_html, links, script_html="", dark=False, mobile_bar_html=""):
    lc_url = escape(links["socials"].get("latte-city", "https://cafe.ejmercado.com"))
    nav_items = [
        ("/tokyo", "Tokyo 32", "Tokyo", "tokyo", False),
        ("/bangkok", "Bangkok 27", "Bangkok", "bangkok", False),
        (lc_url, "Latte City &#8599;", "Cafés &#8599;", "latte-city", True),
        ("/japan-cost", "Japan Cost", "Cost", "japan-cost", False),
        ("/luts", "LUTs & Presets", "LUTs", "luts", False),
        ("/gear", "Gear", "Gear", "gear", False),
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
<header class="site-head">
  <div class="wrap nav-row">
    <a class="brand" href="/">Justin · Field Notes</a>
    <nav class="nav-links">{nav_html}</nav>
  </div>
</header>
<main class="wrap">
{body_html}
</main>
<footer class="site-foot">
  <div class="wrap foot-row">
    <div style="max-width:560px;">
      <p style="margin:0 0 6px;">Some links on this site are affiliate links. If you book or buy through them, I may earn a small commission at no extra cost to you.</p>
      <p style="margin:0;">Prices and opening hours change. Always double-check before visiting.</p>
    </div>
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
    film_html = '<span class="cup-film">FILM</span>' if lc.get("has_film") else ""
    price_part = f" · {escape(lc['price'])}" if lc.get("price") else ""
    cls = f"cup-card {extra_cls}".strip()
    return f"""
  <a class="{cls}" href="{escape(lc['url'])}" target="_blank" rel="noopener" {attrs}>
    <div class="cup-tile">
      <img src="{escape(lc['card'])}" alt="{escape(lc['order'])} at {escape(lc['name'])}" width="480" height="480" loading="lazy" decoding="async">
      {badge_html}
      {film_html}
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


def render_home(cdn, links, latte_city):
    rain = cdn.get("hero/tokyo-rain.jpg", "")
    lut_before = cdn.get("luts/01_Kissaten_Warm_before.jpg", "")
    lut_after = cdn.get("luts/01_Kissaten_Warm_after.jpg", "")
    lc_site = escape(latte_city["site_url"])
    bkk_map = latte_city["by_bangkok_name"]
    bkk_cups = [
        bkk_map["WWAPORTAL"],
        bkk_map["The First Espresso Roaster"],
        bkk_map["Hacking Coffee Flagship"],
    ]
    bkk_stage_imgs = "".join(
        f'<img src="{escape(c["card"])}" alt="{escape(c["order"])} at {escape(c["name"])}" width="480" height="480" loading="lazy" decoding="async">'
        for c in bkk_cups
    )
    top_cards = [
        render_cup_card(tp, f"{escape(tp['area'])} · {escape(tp['city'])}")
        for tp in latte_city["top_picks"]
    ]
    portal_imgs = "".join(
        f'<img src="{escape(u)}" alt="" width="44" height="44" loading="lazy" decoding="async">'
        for u in latte_city["portal_thumbs"]
    )
    portal_card = f"""
  <a class="cup-portal" href="{lc_site}" target="_blank" rel="noopener">
    <div>
      <div class="mono" style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:#e2a45b;margin-bottom:12px;">Latte City</div>
      <div class="portal-thumbs">{portal_imgs}</div>
      <h3 class="serif" style="font-size:28px;font-weight:400;line-height:1.1;margin:14px 0 0;color:#faf8f4;">All 51 cafés, spinning cups &amp; 2 to 5s films.</h3>
    </div>
    <span class="btn amber" style="width:100%;">Open Latte City &#8599;</span>
  </a>
"""
    pass_url = escape(links["products"]["all-asia-pass"])
    body = f"""
<section class="hub-intro">
  <h1>Travel Guides, Receipts &amp; Film LUTs</h1>
  <p class="lead" style="margin:0;">Tokyo and Bangkok coffee stops, exact trip costs, camera kit, and color grades.</p>
</section>

<div class="sec-head">
  <p class="sec-label">City Guides</p>
  <span class="sec-meta">2 CITIES · 59 STOPS</span>
</div>
<div class="hub-grid-2">
  <a class="hub-card" href="/tokyo">
    <div class="guide-media">
      <img src="{escape(rain)}" alt="Rainy evening in Tokyo">
      <span class="media-pill">32 Cafés</span>
    </div>
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:30px;">Tokyo</h2>
      <div class="chip-row">
        <span class="chip">15 days</span>
        <span class="chip">Station codes</span>
        <span class="chip">Cash-only flags</span>
        <span class="chip">12 photos</span>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:12px;color:var(--muted);">Free guide</span>
      <span class="hub-arrow">Open Tokyo guide &rarr;</span>
    </div>
  </a>

  <a class="hub-card" href="/bangkok">
    <div class="guide-media">
      <div class="bkk-cups-stage">{bkk_stage_imgs}</div>
      <span class="media-pill">27 Cafés</span>
    </div>
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:30px;">Bangkok</h2>
      <div class="chip-row">
        <span class="chip">14 days</span>
        <span class="chip">Dirty lattes</span>
        <span class="chip">Laptop-friendly</span>
        <span class="chip">23 cup photos</span>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:12px;color:var(--muted);">Free guide</span>
      <span class="hub-arrow">Open Bangkok guide &rarr;</span>
    </div>
  </a>
</div>

<div class="sec-head">
  <p class="sec-label">Trip Notes &amp; Gear</p>
  <span class="sec-meta">COSTS &amp; KIT</span>
</div>
<div class="hub-grid-2">
  <a class="hub-card" href="/japan-cost">
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:28px;">Japan 15-Day Cost</h2>
      <div class="mini-receipt">
        <div class="mr-row"><span>Capsule hotels (15n)</span><span>$896</span></div>
        <div class="mr-row"><span>Food &amp; 32 cafés</span><span>$726</span></div>
        <div class="mr-row"><span>Flights, trains, visa &amp; eSIM</span><span>$678</span></div>
        <div class="mr-row total"><span>TOTAL CORE TRIP</span><span>$2,300</span></div>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:12px;color:var(--muted);">~$153 / day · Solo</span>
      <span class="hub-arrow">Inspect full receipt &rarr;</span>
    </div>
  </a>

  <a class="hub-card" href="/gear">
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:28px;">Camera &amp; Packing Gear</h2>
      <div class="mini-spec">
        <div class="ms-row"><span class="ms-k">Camera</span><span class="ms-v">Nikon Z50 II</span></div>
        <div class="ms-row"><span class="ms-k">Pocket</span><span class="ms-v">DJI Osmo Pocket 4 Pro</span></div>
        <div class="ms-row"><span class="ms-k">Storage</span><span class="ms-v">Samsung T9 Portable SSD</span></div>
        <div class="ms-row"><span class="ms-k">Carry</span><span class="ms-v">One backpack + Japan/TH eSIM</span></div>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:12px;color:var(--muted);">6 items used on trip</span>
      <span class="hub-arrow">See full gear list &rarr;</span>
    </div>
  </a>
</div>

<div class="sec-head">
  <p class="sec-label">Latte City · Top Picks From Above</p>
  <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center;">
    <a class="text-link" href="{lc_site}" target="_blank" rel="noopener">All 51 Cafés &#8599;</a>
    <a class="text-link" href="{lc_site}/map/" target="_blank" rel="noopener">Map &#8599;</a>
    <a class="text-link" href="{lc_site}/tokyo/" target="_blank" rel="noopener">Tokyo &#8599;</a>
    <a class="text-link" href="{lc_site}/bangkok/" target="_blank" rel="noopener">Bangkok &#8599;</a>
  </div>
</div>
<div class="cup-grid">
  {"".join(top_cards)}
  {portal_card}
</div>

<div class="sec-head">
  <p class="sec-label">Downloads</p>
  <span class="sec-meta">LUTS &amp; OFFLINE MAPS</span>
</div>
<div class="hub-grid-2">
  <a class="hub-card dark" href="/luts">
    <div class="lut-split-thumb">
      <img src="{escape(lut_before)}" alt="Neutral N-Log conversion" loading="lazy">
      <img class="lut-after-img" src="{escape(lut_after)}" alt="Kissaten Warm graded look" loading="lazy">
      <div class="lut-split-line"></div>
      <span class="lut-split-tag left">NEUTRAL</span>
      <span class="lut-split-tag right">KISSATEN WARM</span>
    </div>
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:28px;color:var(--dark-ink);">Asia Café Film LUTs</h2>
      <div class="chip-row">
        <span class="chip">18 .cube LUTs</span>
        <span class="chip">6 Lightroom .xmp</span>
        <span class="chip">N-Log · D-Log M · Rec.709</span>
        <span class="chip">Free sample ($0)</span>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:13px;color:var(--dark-ink);">$19 Launch</span>
      <span class="hub-arrow">Compare all 6 looks &rarr;</span>
    </div>
  </a>

  <a class="hub-card" href="{pass_url}" target="_blank" rel="noopener">
    <div class="hub-card-body">
      <h2 style="margin:0;font-size:28px;">All-Asia Offline Map Pass</h2>
      <div class="mini-list">
        <div class="ml-row"><strong>Tokyo 32 Cafés</strong><span class="ml-meta">KML map + PDF</span></div>
        <div class="ml-row"><strong>Bangkok 27 Cafés</strong><span class="ml-meta">KML map + PDF</span></div>
        <div class="ml-row"><strong>Japan 15-Day Budget</strong><span class="ml-meta">CSV spreadsheet</span></div>
        <div class="ml-row"><strong>Saigon 25 Cafés</strong><span class="ml-meta">Jan 2027 (included)</span></div>
      </div>
    </div>
    <div class="hub-card-foot">
      <span class="mono" style="font-size:13px;color:var(--ink);">$29 · Polar</span>
      <span class="hub-arrow">Get All-Asia Pass &#8599;</span>
    </div>
  </a>
</div>
"""
    return page_shell("Justin · Asia Coffee Guides, Trip Costs & Film LUTs", "Tokyo 32 cafés, Bangkok 27 cafés, Latte City overhead cups, film LUTs for Nikon N-Log and DJI D-Log M, and real Japan trip costs.", "home", body, links)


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
  <div style="max-width:640px;">
    <p class="kicker">18 Video LUTs + 6 Lightroom Presets</p>
    <h1>Asia Café Film Pack</h1>
    <p class="lead" style="margin-bottom:0;">Six original color grades built from scratch for Nikon N-Log, DJI D-Log M, and Rec.709, paired with matching Lightroom Desktop and Mobile .xmp presets.</p>
  </div>
  <div style="display:flex;flex-direction:column;align-items:flex-start;gap:10px;">
    <a class="btn amber" href="{pack_url}" target="_blank" rel="noopener">Get Full Pack · $19 Launch</a>
    <a class="text-link" id="sample" href="{sample_url}" target="_blank" rel="noopener">Try 1 Free Sample LUT ($0) &rarr;</a>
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
    <h3>Z50 II, Z6III, Z8, Zf, Z9</h3>
    <p style="margin:0;font-size:14px;color:#b8b3aa;">6 dedicated 33x33x33 .cube LUTs calibrated for 10-bit N-Log to Rec.709 delivery.</p>
  </div>
  <div class="dark-cell">
    <p class="kicker">DJI D-Log M</p>
    <h3>Pocket 3, Pocket 4 Pro, Action</h3>
    <p style="margin:0;font-size:14px;color:#b8b3aa;">6 dedicated D-Log M .cube LUTs built to match handheld pocket footage to your main camera.</p>
  </div>
  <div class="dark-cell">
    <p class="kicker">Rec.709 + Stills</p>
    <h3>FCP, Resolve, Premiere, Lightroom</h3>
    <p style="margin:0;font-size:14px;color:#b8b3aa;">6 standard Rec.709 .cube LUTs plus 6 Lightroom .xmp presets for Desktop and Mobile.</p>
  </div>
</div>

<h2>Choose Your Pack</h2>
<div class="pricing-2">
  <div class="pricing-cell featured">
    <div class="tile-meta" style="color:#e2a45b;"><span>Full Pack</span><span>$19 Launch · Regular $29</span></div>
    <h3 style="font-size:20px;">Asia Café Film Complete Bundle</h3>
    <p style="margin:0;font-size:14px;color:#b8b3aa;">All 18 .cube video LUTs across Nikon N-Log, DJI D-Log M, and Rec.709, all 6 Lightroom .xmp presets, 2-page PDF install and exposure guide, and commercial creator license.</p>
    <div style="margin-top:8px;"><a class="btn amber" href="{pack_url}" target="_blank" rel="noopener">Get Full Pack ($19) &rarr;</a></div>
  </div>
  <div class="pricing-cell">
    <div class="tile-meta" style="color:#b8b3aa;"><span>Starter Sample</span><span>$0 Free</span></div>
    <h3 style="font-size:20px;">01 Kissaten Warm Sample</h3>
    <p style="margin:0;font-size:14px;color:#b8b3aa;">Test the color science on your own clips first. Includes Kissaten Warm in N-Log, D-Log M, Rec.709, and Lightroom .xmp.</p>
    <div style="margin-top:8px;"><a class="btn dark-outline" href="{sample_url}" target="_blank" rel="noopener">Download Free Sample &rarr;</a></div>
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
            img_url = cdn.get(c["photo"], "")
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
    body = f"""
<section class="split-header" data-cta-sentinel>
  <div>
    <p class="kicker">Tokyo Specialty Coffee Atlas · 32 Stops</p>
    <h1>All 32 Tokyo cafés I visited.</h1>
    <p class="lead" style="margin-bottom:0;">Fifteen days across East Tokyo, Yoyogi, Jimbocho, Koenji, and Shibuya. Station codes, exact orders, cash-only flags, and honest verdicts.</p>
  </div>
  <div class="pack-box">
    <p class="kicker" style="margin-bottom:4px;">Offline Field Pack</p>
    <h3>Tokyo 32 Cafés Map + Pocket PDF</h3>
    <p style="margin:0 0 14px;font-size:14px;color:#4a453e;">Importable KML map for Google My Maps and Organic Maps, plus a printable loop-by-loop PDF.</p>
    <a class="btn ink" style="width:100%;" href="{pack_url}" target="_blank" rel="noopener">Get Tokyo Map + PDF · $12</a>
    <div class="pack-upgrade" id="pass">
      <strong>All-Asia Pass ($29):</strong> Tokyo 32 + Bangkok 27 + Japan $2,300 Budget CSV today, plus Saigon 25 Cafés free in Jan 2027. <a href="{pass_url}" target="_blank" rel="noopener">Upgrade to Pass &rarr;</a>
    </div>
  </div>
</section>

<div class="lc-banner">
  <div>
    <span class="kicker" style="margin-bottom:2px;display:block;">Companion Archive · Latte City</span>
    <span style="font-size:14px;color:#4a453e;">28 of these 32 Tokyo stops have overhead RAW latte cutouts, 2 to 5 second silent café films, and map pins.</span>
  </div>
  <div class="lc-banner-links">
    <a class="btn subtle" href="{lc_site}/tokyo/" target="_blank" rel="noopener">28 Tokyo Cups on Latte City &#8599;</a>
    <a class="btn subtle" href="{lc_site}/map/?city=Tokyo" target="_blank" rel="noopener">Interactive Tokyo Map &#8599;</a>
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

<h2>Where I Stayed &amp; Tokyo Essentials</h2>
<p class="mono" style="font-size:12px;color:#4a453e;margin:-8px 0 0;">AFFILIATE LINKS BELOW SUPPORT THIS SITE AT NO EXTRA COST TO YOU</p>
<div class="stays-grid">
  <div class="stay-cell">
    <div><p class="kicker">Shibuya · ~$75/night</p><h3>The Millennials Shibuya</h3><p style="margin:0;font-size:14px;color:#4a453e;">SmartPod with the best social lounge and late-night walkability of the three capsules.</p></div>
    <a class="btn subtle" href="/go/millennials-shibuya" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Ichigaya · ~$47/night</p><h3>First Cabin Ichigaya</h3><p style="margin:0;font-size:14px;color:#4a453e;">Business-class standing cabin with an indoor public onsen I used every single night.</p></div>
    <a class="btn subtle" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Arrival Data &amp; Trains</p><h3>Japan eSIM &amp; Transfers</h3><p style="margin:0;font-size:14px;color:#4a453e;">Land at Narita connected in two minutes for Google Maps and Mobile Suica.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">View on Saily &rarr;</a>
      <a class="btn subtle" href="/go/klook-japan" target="_blank" rel="noopener">View on Klook &rarr;</a>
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
    body = f"""
<section class="split-header" data-cta-sentinel>
  <div>
    <p class="kicker">Bangkok Specialty Coffee Atlas · 27 Stops</p>
    <h1>All 27 Bangkok cafés I visited.</h1>
    <p class="lead" style="margin-bottom:0;">Fourteen days across Sukhumvit, Thong Lo, Chinatown, Ari, and Lat Phrao. Every dirty latte, roast note, and laptop-friendly room indexed by area.</p>
  </div>
  <div class="pack-box">
    <p class="kicker" style="margin-bottom:4px;">Offline Field Pack</p>
    <h3>Bangkok 27 Cafés Map + Pocket PDF</h3>
    <p style="margin:0 0 14px;font-size:14px;color:#4a453e;">Importable KML map for Google My Maps and Organic Maps, plus a clean district-by-district PDF.</p>
    <a class="btn ink" style="width:100%;" href="{pack_url}" target="_blank" rel="noopener">Get Bangkok Map + PDF · $12</a>
    <div class="pack-upgrade">
      <strong>All-Asia Pass ($29):</strong> Tokyo 32 + Bangkok 27 + Japan $2,300 Budget CSV today, plus Saigon 25 Cafés free in Jan 2027. <a href="{pass_url}" target="_blank" rel="noopener">Upgrade to Pass &rarr;</a>
    </div>
  </div>
</section>

<div class="lc-banner">
  <div>
    <span class="kicker" style="margin-bottom:2px;display:block;">Companion Archive · Latte City</span>
    <span style="font-size:14px;color:#4a453e;">23 of these 27 Bangkok stops have overhead RAW latte cutouts, 2 to 5 second silent café films, and map pins.</span>
  </div>
  <div class="lc-banner-links">
    <a class="btn subtle" href="{lc_site}/bangkok/" target="_blank" rel="noopener">23 Bangkok Cups on Latte City &#8599;</a>
    <a class="btn subtle" href="{lc_site}/map/?city=Bangkok" target="_blank" rel="noopener">Interactive Bangkok Map &#8599;</a>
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

<h2>Bangkok Trip Essentials</h2>
<p class="mono" style="font-size:12px;color:#4a453e;margin:-8px 0 0;">AFFILIATE LINKS BELOW SUPPORT THIS SITE AT NO EXTRA COST TO YOU</p>
<div class="stays-grid">
  <div class="stay-cell">
    <div><p class="kicker">Accommodation</p><h3>Phrom Phong, Asok &amp; Ari Stays</h3><p style="margin:0;font-size:14px;color:#4a453e;">Stay near BTS Sukhumvit lines to reach Ceresia, WWAPORTAL, and Thong Lo on foot.</p></div>
    <a class="btn subtle" href="/go/bangkok-hotels" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">Arrival Data</p><h3>Thailand eSIM (Saily / Airalo)</h3><p style="margin:0;font-size:14px;color:#4a453e;">Land at BKK ready for Grab rides to off-BTS gems like Poony Poony and Hacking Coffee.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">View on Saily &rarr;</a>
      <a class="btn subtle" href="/go/esim-airalo" target="_blank" rel="noopener">View on Airalo &rarr;</a>
    </div>
  </div>
  <div class="stay-cell">
    <div><p class="kicker">FX &amp; Medical</p><h3>Wise Card &amp; SafetyWing</h3><p style="margin:0;font-size:14px;color:#4a453e;">Avoid 3% foreign card fees on Thai baht spend and keep flexible monthly travel cover.</p></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a class="btn subtle" href="/go/wise-card" target="_blank" rel="noopener">Open Wise &rarr;</a>
      <a class="btn subtle" href="/go/safetywing" target="_blank" rel="noopener">View SafetyWing &rarr;</a>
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
    <p class="kicker">Real 15-Day Trip Receipt · Aug 28 to Sep 12, 2026</p>
    <h1>How much 2 weeks in Japan cost me.</h1>
    <p class="lead" style="margin-bottom:0;">One person, 15 nights in Tokyo capsule hotels, 32 cafés, trains, eSIM, flights, and visa: about <strong>$2,300 all-in</strong> (~$153/day, or ~$130/day on the ground excluding flights and visa).</p>
  </div>
  <div class="pack-box">
    <p class="kicker" style="margin-bottom:4px;">Budget CSV + City Maps</p>
    <h3>All-Asia Café Atlas Pass</h3>
    <p style="margin:0 0 14px;font-size:14px;color:#4a453e;">Includes this exact 15-day Japan receipt as a clean spreadsheet template, plus Tokyo 32, Bangkok 27, and Saigon 2027.</p>
    <a class="btn ink" style="width:100%;" href="{pass_url}" target="_blank" rel="noopener">Get All-Asia Pass · $29</a>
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
      <p class="kicker">Margin Note 01</p>
      <h3>Why I would pick capsules again</h3>
      <p style="margin:0;font-size:14px;color:#4a453e;">At ~$60/night average, capsules freed up budget for 32 specialty cafés. Next time I would spend more of those nights at The Millennials in Shibuya.</p>
    </div>
    <div class="note-card">
      <p class="kicker">Margin Note 02</p>
      <h3>Biggest regret: ¥3,579 ($24) Uber</h3>
      <p style="margin:0;font-size:14px;color:#4a453e;">Taking an Uber from Ichigaya to Shibuya took 23 minutes and cost ¥3,579 ($24). The train with a rolling suitcase would have been faster and $2.</p>
    </div>
    <div class="note-card">
      <p class="kicker">Margin Note 03</p>
      <h3>Glitch ($48) vs. Kakeru ($64) vs. Leaves ($11)</h3>
      <p style="margin:0;font-size:14px;color:#4a453e;">My Glitch morning cost $1 more than my First Cabin bed. Worth it for the melon Milan latte, while Leaves ($11 for two drinks) was the best value cup of the entire trip.</p>
    </div>

    <p class="mono" style="font-size:12px;color:#4a453e;margin:22px 0 8px;">EXACT STAYS &amp; TOOLS (AFFILIATE LINKS)</p>
    <div class="note-card">
      <h3>The Millennials Shibuya (~$75/night)</h3>
      <p style="margin:0 0 10px;font-size:14px;color:#4a453e;">Best location and social lounge of the three stays.</p>
      <a class="btn subtle" href="/go/millennials-shibuya" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
    </div>
    <div class="note-card">
      <h3>First Cabin Ichigaya (~$47/night)</h3>
      <p style="margin:0 0 10px;font-size:14px;color:#4a453e;">Business-class cabin with standing room and a nightly onsen bath.</p>
      <a class="btn subtle" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
    </div>
    <div class="note-card">
      <h3>Resol Poshtel Asakusa (~$41/night)</h3>
      <p style="margin:0 0 10px;font-size:14px;color:#4a453e;">Clean budget pod if you prefer quiet mornings in Asakusa.</p>
      <a class="btn subtle" href="/go/resol-asakusa" target="_blank" rel="noopener">Check on Agoda &rarr;</a>
    </div>
    <div class="note-card">
      <h3>eSIM, FX Card &amp; Travel Cover</h3>
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;">
        <a class="btn subtle" href="/go/esim-saily" target="_blank" rel="noopener">View on Saily &rarr;</a>
        <a class="btn subtle" href="/go/klook-esim" target="_blank" rel="noopener">View on Klook &rarr;</a>
        <a class="btn subtle" href="/go/wise-card" target="_blank" rel="noopener">Open Wise &rarr;</a>
        <a class="btn subtle" href="/go/safetywing" target="_blank" rel="noopener">View SafetyWing &rarr;</a>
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
    street = cdn.get("hero/tokyo-street.jpg", "")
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
    <p class="kicker">Gear &amp; Packing List</p>
    <h1>Camera, audio, and carry kit.</h1>
    <p class="lead" style="margin-bottom:0;">The exact cameras, audio, carry, and connectivity gear I actually travel and film with across Tokyo, Bangkok, and Saigon.</p>
  </div>
  <img src="{escape(street)}" alt="Tokyo commuter street scene">
</section>

<div style="background:#0d0d0e;color:#f4f2ee;padding:22px 24px;margin-top:20px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;border:1px solid #27272c;">
  <div>
    <div class="mono" style="font-size:12px;color:#e2a45b;text-transform:uppercase;letter-spacing:0.08em;">Color Grading · $19 Launch</div>
    <strong style="font-family:'Instrument Serif',serif;font-size:28px;font-weight:400;">Asia Café Film LUT &amp; Preset Pack</strong>
    <p style="margin:4px 0 0;font-size:14px;color:#b8b3aa;">18 clean .cube LUTs calibrated for the Nikon Z50 II and DJI Osmo Pocket 4 Pro listed below.</p>
  </div>
  <a class="btn amber" href="/luts">Compare All 6 Looks &rarr;</a>
</div>

<p class="mono" style="font-size:12px;color:#4a453e;margin:24px 0 0;">AFFILIATE DISCLOSURE: LINKS BELOW GO TO PARTNER STORES AND HELP FUND FUTURE TRIPS AT NO EXTRA COST TO YOU.</p>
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

    (DIST / "index.html").write_text(render_home(cdn, links, latte_city), encoding="utf-8")
    (DIST / "luts.html").write_text(render_luts(cdn, links), encoding="utf-8")
    (DIST / "tokyo.html").write_text(render_tokyo(tokyo, cdn, links, latte_city), encoding="utf-8")
    (DIST / "bangkok.html").write_text(render_bangkok(bangkok, links, latte_city), encoding="utf-8")
    (DIST / "japan-cost.html").write_text(render_japan_cost(links), encoding="utf-8")
    (DIST / "gear.html").write_text(render_gear(gear, cdn, links), encoding="utf-8")

    build_nginx(links)
    print("Built redesigned dist/ pages and nginx.conf")


if __name__ == "__main__":
    main()
