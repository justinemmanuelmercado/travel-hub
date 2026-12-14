from html import escape
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONFIG = ROOT / "config"
DIST = ROOT / "dist"
NGINX = ROOT / "nginx.conf"

sys.path.insert(0, str(ROOT / "scripts"))
import build_posts

ICON_SVG = """<svg width="16" height="9" viewBox="0 0 16 9" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M9.85037 8.54183C8.69837 8.54183 8.78104 8.22124 8.09837 7.58006C7.42637 6.93888 7.09037 6.04231 7.09037 4.89036V3.81449H9.20237V4.89036C9.20237 5.40114 9.34104 5.80323 9.61837 6.09665C9.89571 6.37921 10.285 6.52048 10.7864 6.52048C11.2557 6.52048 11.6184 6.37921 11.8744 6.09665C12.141 5.8141 12.2744 5.412 12.2744 4.89036V2.20066H10.3544V0.244522H15.6664V2.20066H14.3864V4.89036C14.3864 6.07492 14.0717 6.98235 13.4424 7.61266C12.813 8.23211 10.949 8.54183 9.85037 8.54183Z" fill="#fafafa"/>
<path d="M3 8.54182C2.21067 8.54182 2.512 8.37337 1.904 8.03648C1.30667 7.68872 0.837333 7.20512 0.496 6.58568C0.165333 5.95536 0 5.21638 0 4.36872V4.1731C0 3.32544 0.165333 2.59189 0.496 1.97244C0.826667 1.34213 1.29067 0.858529 1.888 0.521638C2.48533 0.173879 2.17867 0 2.968 0C3.74667 0 5.424 0.179314 6 0.53794C6.576 0.885698 7.024 1.37473 7.344 2.00505C7.664 2.62449 7.824 3.34718 7.824 4.1731V4.87405H2.048C2.06933 5.42829 2.272 5.87929 2.656 6.22705C3.04 6.57481 3.50933 6.74869 4.064 6.74869C4.62933 6.74869 5.04533 6.62371 5.312 6.37376C5.57867 6.12381 5.78133 5.84669 5.92 5.5424L7.568 6.42267C7.41867 6.70522 7.2 7.01494 6.912 7.35183C6.63467 7.67786 6.26133 7.96041 5.792 8.19949C5.32267 8.42771 3.72533 8.54182 3 8.54182ZM2.064 3.34174H5.776C5.73333 2.87444 5.54667 2.49951 5.216 2.21696C4.896 1.93441 4.47467 1.79313 3.952 1.79313C3.408 1.79313 2.976 1.93441 2.656 2.21696C2.336 2.49951 2.13867 2.87444 2.064 3.34174Z" fill="#fafafa"/>
</svg>
"""

WORDMARK_SVG = """<svg width="142" height="18" viewBox="0 0 71 9" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="ejmercado">
  <path d="M64.4875 8.54182C63.6982 8.54182 63.9888 8.37881 63.3595 8.05278C62.7302 7.72676 62.2342 7.25403 61.8715 6.63458C61.5088 6.01514 61.3275 5.27072 61.3275 4.40132V4.1405C61.3275 3.2711 61.5088 2.52668 61.8715 1.90724C62.2342 1.28779 62.7302 0.81506 63.3595 0.489036C63.9888 0.163012 63.6982 0 64.4875 0C65.2768 0 66.9862 0.163012 67.6155 0.489036C68.2448 0.81506 68.7408 1.28779 69.1035 1.90724C69.4662 2.52668 70.6475 3.2711 70.6475 4.1405L69.6475 4.40132C69.6475 5.27072 69.4662 6.01514 69.1035 6.63458C68.7408 7.25403 68.2448 7.72676 67.6155 8.05278C66.9862 8.37881 65.2768 8.54182 64.4875 8.54182ZM65.4875 6.71609C66.1062 6.71609 66.6182 6.51504 67.0235 6.11294C67.4288 5.69998 67.6315 5.11314 67.6315 4.35242V4.1894C67.6315 3.42868 67.4288 2.84727 67.0235 2.44518C66.6288 2.03221 66.1168 1.82573 65.4875 1.82573C64.8688 1.82573 64.3568 2.03221 63.9515 2.44518C63.5462 2.84727 63.3435 3.42868 63.3435 4.1894V4.35242C63.3435 5.11314 63.5462 5.69998 63.9515 6.11294C64.3568 6.51504 64.8688 6.71609 65.4875 6.71609Z" fill="currentColor"/>
  <path d="M51.5913 8.31361L52.5913 6.42267H54.0633L53.0633 2.05395H52.5913V0.16301H57.1993C58.7033 0.16301 59.8446 0.554238 60.6233 1.3367C61.4126 2.10828 61.8073 3.26023 61.8073 4.79255V3.68407C61.8073 5.21638 61.4126 6.37377 60.6233 7.15622C59.8446 7.92781 57.7033 8.31361 56.1993 8.31361H51.5913ZM56.1753 6.35746H57.2313C58.0846 6.35746 58.7086 6.12925 59.1033 5.67281C59.4979 5.21638 59.6953 4.5752 59.6953 3.74928V4.72734C58.6953 3.89055 59.4979 3.24937 59.1033 2.8038C58.7086 2.34737 58.0846 2.11915 57.2313 2.11915H56.1753V6.35746Z" fill="currentColor"/>
  <path d="M47.1092 8.54182C46.5439 8.54182 47.0372 8.44401 46.5892 8.2484C46.1412 8.04192 45.7839 7.74849 45.5173 7.36813C45.2613 6.97691 45.1333 6.50417 45.1333 5.94993C45.1333 5.39569 45.2613 4.93382 45.5173 4.56433C45.7839 4.18397 46.1466 3.90142 46.6053 3.71667C47.0746 3.52106 47.6079 3.42325 48.2052 3.42325H50.3812V2.96682C50.3812 2.58645 50.2639 2.27673 50.0293 2.03765C49.7946 1.7877 49.4212 1.66272 48.9092 1.66272C48.4079 1.66272 48.0346 1.78226 47.7892 2.02135C47.5439 2.24956 47.3839 2.54842 47.3092 2.91791L45.4533 2.28217C45.5813 1.8692 45.7839 1.49428 46.0612 1.15738C46.3492 0.809626 46.7279 0.532506 47.1973 0.326024C47.6773 0.108675 47.2586 0 47.9412 0C48.9866 0 50.8132 0.266253 51.4212 0.798758C52.0292 1.33126 52.3333 2.10285 52.3333 3.11353V6.12924C52.3333 6.45527 52.4826 6.61828 52.7812 6.61828H53.4212L52.4212 8.3136H51.0773C50.6826 8.3136 51.3572 8.2158 51.1012 8.02018C50.8452 7.82457 50.7173 7.56375 50.7173 7.23772V7.22142H50.4132C50.3706 7.35183 50.2746 7.52571 50.1253 7.74306C49.9759 7.94954 48.7412 8.13429 48.4212 8.2973C48.1012 8.46031 47.6639 8.54182 47.1092 8.54182ZM48.4613 6.8791C49.0266 6.8791 49.4852 6.72152 49.8372 6.40636C50.1999 6.08034 50.3812 5.65108 50.3812 5.11857V4.95556H48.3493C47.9759 4.95556 47.6826 5.03707 47.4692 5.20008C47.2559 5.36309 47.1493 5.59131 47.1493 5.88473C47.1493 6.17815 47.2612 6.41723 47.4852 6.60198C47.7092 6.78673 48.0346 6.8791 48.4613 6.8791Z" fill="currentColor"/>
  <path d="M40.9183 8.54182C40.1503 8.54182 40.4516 8.37881 39.8223 8.05278C39.2036 7.72676 37.3503 6.63458 37.3503 6.63458C37.3503 6.63458 37.8063 5.26528 37.8063 4.38502C37.8063 4.38502 37.8063 5.03707 37.8063 4.1568C37.8063 3.27654 37.9876 2.52668 38.3503 1.90724C38.7129 1.28779 39.2036 0.81506 39.8223 0.489036C40.4516 0.163012 40.1503 0 40.9183 0C41.6756 0 43.3263 0.135843 43.8703 0.40753C44.4143 0.679216 44.8516 1.05414 45.1823 1.53231C45.5236 1.99961 45.7476 2.53212 45.8543 3.12983L43.9023 3.55366C43.8596 3.22763 43.7636 2.93421 43.6143 2.67339C43.4649 2.41258 43.2516 2.20609 42.9743 2.05395C42.7076 1.9018 42.3716 1.82573 41.9663 1.82573C41.5609 1.82573 41.1929 1.91811 40.8623 2.10285C40.5423 2.27673 40.2863 2.54298 40.0943 2.90161C39.9129 3.24937 39.8223 3.67863 39.8223 4.1894V4.35242C39.8223 4.86319 39.9129 5.29788 40.0943 5.65651C40.2863 6.00427 40.5423 6.27052 40.8623 6.45527C41.1929 6.62915 41.5609 6.71609 41.9663 6.71609C42.5743 6.71609 43.0329 6.55851 43.3423 6.24335C43.6623 5.91733 43.8649 5.4935 43.9503 4.97186L45.9023 5.44459C45.7636 6.02057 45.5236 6.54764 45.1823 7.02581C44.8516 7.49311 44.4143 7.8626 43.8703 8.13429C43.3263 8.40598 41.6756 8.54182 40.9183 8.54182Z" fill="currentColor"/>
  <path d="M33.0477 8.31361L34.0477 0.22822H36.0317V1.14109H36.3197C36.4371 0.815062 36.6291 0.575979 36.8957 0.423834C37.1731 0.27169 37.4931 0.195618 37.8558 0.195618H38.8158V2.02135H37.8237C37.3117 2.02135 36.8904 2.16263 36.5597 2.44518C36.2291 2.71687 36.0638 3.1407 36.0638 3.71667L35.0638 8.31361H33.0477Z" fill="currentColor"/>
  <path d="M29.3494 8.54182C28.56 8.54182 28.8614 8.37337 28.2534 8.03648C27.656 7.68872 27.1867 7.20512 26.8454 6.58568C26.5147 5.95537 26.3494 5.21638 26.3494 4.36872V4.1731C26.3494 3.32544 26.5147 2.59189 26.8454 1.97244C27.176 1.34213 27.64 0.858529 28.2374 0.521638C28.8347 0.173879 28.528 0 29.3174 0C30.096 0 31.7734 0.179314 32.3494 0.53794C32.9254 0.885698 33.3734 1.37473 33.6934 2.00505C34.0134 2.62449 34.1734 3.34718 34.1734 4.1731V4.87405H28.3974C28.4187 5.42829 28.6214 5.87929 29.0054 6.22705C29.3894 6.57481 29.8587 6.74869 30.4134 6.74869C30.9787 6.74869 31.3947 6.62371 31.6614 6.37376C31.928 6.12381 32.1307 5.84669 32.2694 5.5424L33.9174 6.42267C33.768 6.70522 33.5494 7.01494 33.2614 7.35183C32.984 7.67786 32.6107 7.96041 32.1414 8.19949C31.672 8.42771 30.0747 8.54182 29.3494 8.54182ZM28.4134 3.34174H32.1254C32.0827 2.87444 31.896 2.49951 31.5654 2.21696C31.2454 1.93441 30.824 1.79313 30.3014 1.79313C29.7574 1.79313 29.3254 1.93441 29.0054 2.21696C28.6854 2.49951 28.488 2.87444 28.4134 3.34174Z" fill="currentColor"/>
  <path d="M13.9971 8.3136L14.9971 0.228218H16.9811V1.10848H17.2691C17.4078 0.836796 17.6371 0.603145 17.9571 0.407531C18.2771 0.20105 17.6985 0.0978088 18.2211 0.0978088C18.7865 0.0978088 20.2398 0.211917 20.5811 0.440133C20.9225 0.657482 21.1838 0.94547 21.3651 1.3041H21.6531C21.8345 0.956338 22.0905 0.66835 22.4211 0.440133C22.7518 0.211917 22.2211 0.0978088 22.8291 0.0978088C23.3198 0.0978088 24.7625 0.206483 25.1571 0.423832C25.5625 0.630314 25.8825 0.950904 26.1171 1.3856C26.3625 1.80943 26.4851 2.34737 26.4851 2.99942L25.4851 8.3136H23.4691C23.8596 6.29558 24.0786 5.16415 24.4691 3.14613C24.4691 2.70056 24.3571 2.36911 24.1331 2.15176C23.9091 1.92354 23.5945 1.80943 23.1891 1.80943C22.7305 1.80943 22.3731 1.96158 22.1171 2.26587C21.8718 2.55929 21.7491 2.98312 21.7491 3.53736L20.7491 8.3136H18.7331L18.2331 5.72987L19.7331 3.14613C19.7331 2.70056 19.6211 2.36911 19.3971 2.15176C19.1731 1.92354 18.8585 1.80943 18.4531 1.80943C17.9945 1.80943 17.6371 1.96158 17.3811 2.26587C17.1358 2.55929 17.0131 2.98312 17.0131 3.53736L16.5131 5.92548L16.0131 8.3136H13.9971Z" fill="currentColor"/>
  <path d="M9.85037 8.54183C8.69837 8.54183 8.78104 8.22124 8.09837 7.58006C7.42637 6.93888 7.09037 6.04231 7.09037 4.89036V3.81449H9.20237V4.89036C9.20237 5.40114 9.34104 5.80323 9.61837 6.09665C9.89571 6.37921 10.285 6.52048 10.7864 6.52048C11.2557 6.52048 11.6184 6.37921 11.8744 6.09665C12.141 5.8141 12.2744 5.412 12.2744 4.89036V2.20066H10.3544V0.244522H15.6664V2.20066H14.3864V4.89036C14.3864 6.07492 14.0717 6.98235 13.4424 7.61266C12.813 8.23211 10.949 8.54183 9.85037 8.54183Z" fill="currentColor"/>
  <path d="M3 8.54182C2.21067 8.54182 2.512 8.37337 1.904 8.03648C1.30667 7.68872 0.837333 7.20512 0.496 6.58568C0.165333 5.95536 0 5.21638 0 4.36872V4.1731C0 3.32544 0.165333 2.59189 0.496 1.97244C0.826667 1.34213 1.29067 0.858529 1.888 0.521638C2.48533 0.173879 2.17867 0 2.968 0C3.74667 0 5.424 0.179314 6 0.53794C6.576 0.885698 7.024 1.37473 7.344 2.00505C7.664 2.62449 7.824 3.34718 7.824 4.1731V4.87405H2.048C2.06933 5.42829 2.272 5.87929 2.656 6.22705C3.04 6.57481 3.50933 6.74869 4.064 6.74869C4.62933 6.74869 5.04533 6.62371 5.312 6.37376C5.57867 6.12381 5.78133 5.84669 5.92 5.5424L7.568 6.42267C7.41867 6.70522 7.2 7.01494 6.912 7.35183C6.63467 7.67786 6.26133 7.96041 5.792 8.19949C5.32267 8.42771 3.72533 8.54182 3 8.54182ZM2.064 3.34174H5.776C5.73333 2.87444 5.54667 2.49951 5.216 2.21696C4.896 1.93441 4.47467 1.79313 3.952 1.79313C3.408 1.79313 2.976 1.93441 2.656 2.21696C2.336 2.49951 2.13867 2.87444 2.064 3.34174Z" fill="currentColor"/>
</svg>"""

CSS = """
:root {
  --bg: #000000;
  --bg-elevated: #0a0a0a;
  --bg-card: #111111;
  --bg-hover: #1a1a1a;
  --fg: #fafafa;
  --fg-muted: #a1a1a1;
  --fg-subtle: #737373;
  --fg-faint: #525252;
  --border: rgba(255, 255, 255, 0.08);
  --border-strong: rgba(255, 255, 255, 0.14);
  --border-hover: rgba(255, 255, 255, 0.24);
  --accent: #0a84ff;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
  --font-display: "Syne", sans-serif;
  --font-mono: "Space Grotesk", sans-serif;
  --font-code: "JetBrains Mono", monospace;
}
*, *::before, *::after { box-sizing: border-box; }
html { background: var(--bg); color: var(--fg); scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow-x: hidden;
}
::selection { background: rgba(255, 255, 255, 0.16); color: #fff; }
a { color: inherit; text-decoration: none; }
img { display: block; max-width: 100%; }
button, input { font: inherit; color: inherit; }

h1, h2, h3, h4 {
  font-family: var(--font-display);
  font-weight: 700;
  letter-spacing: -0.025em;
  line-height: 1.08;
  margin: 0;
}

.site-nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 60;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  transition: background 0.35s ease, border-color 0.35s ease, backdrop-filter 0.35s ease;
  border-bottom: 1px solid transparent;
}
.site-nav.solid, .site-nav.scrolled {
  background: rgba(0, 0, 0, 0.92);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  border-bottom-color: var(--border);
}
.nav-inner {
  width: 100%;
  max-width: 1440px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}
.brand-group {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}
.brand-logo {
  display: inline-flex;
  align-items: center;
  color: var(--fg);
  opacity: 0.94;
  transition: opacity 0.2s ease;
}
.brand-logo:hover { opacity: 1; }
.brand-div { color: var(--fg-faint); font-family: var(--font-mono); font-size: 12px; }
.brand-sub {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--fg-muted);
}
.nav-links {
  display: flex;
  align-items: center;
  gap: 28px;
}
.nav-link {
  font-family: var(--font-mono);
  font-size: 12.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: rgba(250, 250, 250, 0.65);
  transition: color 0.2s ease;
  white-space: nowrap;
}
.nav-link:hover, .nav-link.active { color: var(--fg); }
.nav-ext {
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  border-left: 1px solid var(--border);
  padding-left: 20px;
  transition: color 0.2s ease;
  white-space: nowrap;
}
.nav-ext:hover { color: var(--fg); }
.nav-toggle {
  display: none;
  background: none;
  border: 1px solid var(--border);
  color: var(--fg);
  padding: 6px 12px;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  cursor: pointer;
}
.nav-drawer {
  display: none;
  position: fixed;
  top: 64px;
  left: 0;
  right: 0;
  background: rgba(0, 0, 0, 0.96);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid var(--border);
  padding: 18px 24px 24px;
  z-index: 59;
  flex-direction: column;
  gap: 14px;
}
.nav-drawer.open { display: flex; }
.nav-drawer a {
  font-family: var(--font-mono);
  font-size: 14px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fg-muted);
  padding: 6px 0;
}
.nav-drawer a.active { color: var(--fg); }
.nav-spacer { height: 64px; }

.container {
  max-width: 1440px;
  margin: 0 auto;
  padding: 0 24px;
}

.hero {
  position: relative;
  height: 100vh;
  min-height: 540px;
  max-height: 920px;
  width: 100%;
  overflow: hidden;
  background: #000;
}
.hero-slide {
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.9s ease;
  pointer-events: none;
}
.hero-slide.active { opacity: 1; pointer-events: auto; z-index: 1; }
.hero-slide img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: brightness(0.76) contrast(1.04);
  transform: scale(1.01);
  transition: transform 8s ease-out;
}
.hero-slide.active img { transform: scale(1.04); }
.hero-scrim-top {
  position: absolute;
  inset: 0;
  background: linear-gradient(to bottom, rgba(0, 0, 0, 0.52) 0%, transparent 28%);
  pointer-events: none;
  z-index: 2;
}
.hero-scrim-bot {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.92) 0%, rgba(0, 0, 0, 0.48) 46%, rgba(0, 0, 0, 0.08) 100%);
  pointer-events: none;
  z-index: 2;
}
.hero-content {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 3;
  max-width: 1440px;
  margin: 0 auto;
  padding: 0 24px 56px;
}
.hero-kicker {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.65);
  margin-bottom: 12px;
}
.hero-title {
  font-family: var(--font-display);
  font-weight: 800;
  font-size: clamp(2.1rem, 5.2vw, 4.1rem);
  line-height: 1.03;
  letter-spacing: -0.03em;
  max-width: 760px;
  margin: 0 0 14px;
  color: #fff;
}
.hero-cap {
  font-size: 15px;
  color: rgba(255, 255, 255, 0.72);
  max-width: 520px;
  margin: 0 0 24px;
  font-weight: 300;
}
.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  align-items: center;
}
.btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: var(--fg);
  color: #000;
  padding: 11px 22px;
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  border: 1px solid var(--fg);
  transition: opacity 0.2s ease, transform 0.2s ease;
  cursor: pointer;
}
.btn-primary:hover { opacity: 0.88; }
.btn-ghost {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: rgba(255, 255, 255, 0.82);
  font-family: var(--font-mono);
  font-size: 12px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  border-bottom: 1px solid rgba(255, 255, 255, 0.35);
  padding: 4px 0;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.btn-ghost:hover { color: #fff; border-color: #fff; }
.btn-outline {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  border: 1px solid var(--border-strong);
  background: transparent;
  color: var(--fg-muted);
  padding: 9px 16px;
  font-family: var(--font-mono);
  font-size: 12px;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  transition: color 0.2s ease, border-color 0.2s ease, background 0.2s ease;
  cursor: pointer;
}
.btn-outline:hover { color: var(--fg); border-color: var(--border-hover); background: var(--bg-card); }

.hero-controls {
  position: absolute;
  right: 24px;
  bottom: 56px;
  z-index: 4;
  display: flex;
  align-items: center;
  gap: 14px;
}
.hero-dots { display: flex; gap: 8px; align-items: center; }
.hero-dot {
  width: 18px;
  height: 2px;
  border: none;
  padding: 0;
  background: rgba(255, 255, 255, 0.28);
  cursor: pointer;
  transition: background 0.25s ease, width 0.25s ease;
}
.hero-dot.active { width: 32px; background: #fff; }
.hero-arrow {
  width: 34px;
  height: 34px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  background: rgba(0, 0, 0, 0.45);
  color: #fff;
  display: grid;
  place-items: center;
  cursor: pointer;
  font-size: 14px;
  transition: border-color 0.2s ease, background 0.2s ease;
}
.hero-arrow:hover { border-color: #fff; background: rgba(0, 0, 0, 0.78); }
.hero-progress {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 2px;
  background: rgba(255, 255, 255, 0.14);
  z-index: 4;
}
.hero-progress-bar {
  height: 100%;
  width: 0%;
  background: rgba(255, 255, 255, 0.88);
}

.section-band {
  max-width: 1440px;
  margin: 0 auto;
  padding: 72px 24px 0;
}
.section-band.tight { padding-top: 56px; }
.section-band.last { padding-bottom: 88px; }
.sec-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 16px;
}
.sec-label {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--fg-subtle);
}
.sec-note {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--fg-faint);
}
.sec-note a { color: var(--fg-muted); transition: color 0.2s ease; }
.sec-note a:hover { color: var(--fg); }

.editorial-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 4px;
}
.photo-tile {
  position: relative;
  display: block;
  aspect-ratio: 3 / 2;
  overflow: hidden;
  background: var(--bg-card);
}
.photo-tile img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: brightness(0.92);
  transition: transform 0.7s cubic-bezier(0.22, 1, 0.36, 1), filter 0.5s ease;
}
.photo-tile:hover img {
  transform: scale(1.03);
  filter: brightness(0.95);
}
.tile-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.36) 52%, transparent 100%);
  pointer-events: none;
}
.tile-meta {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.tile-kicker {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.58);
}
.tile-title {
  font-family: var(--font-display);
  font-weight: 700;
  font-size: clamp(1.25rem, 2.2vw, 1.85rem);
  line-height: 1.12;
  color: #fff;
}
.tile-hook {
  margin: 0;
  font-size: 13.5px;
  color: rgba(255, 255, 255, 0.68);
  max-width: 480px;
  line-height: 1.45;
}

.cup-row {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
}
.cup-card {
  display: flex;
  flex-direction: column;
  gap: 12px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  padding: 12px;
  transition: border-color 0.2s ease, background 0.2s ease;
}
.cup-card:hover {
  border-color: var(--border-hover);
  background: var(--bg-card);
}
.cup-tile {
  position: relative;
  aspect-ratio: 1 / 1;
  border-radius: 999px;
  background: #050505;
  overflow: hidden;
  border: 1px solid var(--border);
}
.cup-tile img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: scale(1.06);
  transition: transform 0.6s ease;
}
.cup-card:hover .cup-tile img { transform: scale(1.1); }
.cup-badge {
  display: inline-block;
  align-self: flex-start;
  margin-bottom: 4px;
  border: 1px solid var(--border-strong);
  padding: 2px 7px;
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-subtle);
}
.cup-badge.top { color: #fafafa; border-color: rgba(255, 255, 255, 0.35); }
.cup-meta { display: flex; flex-direction: column; gap: 4px; }
.cup-head { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; }
.cup-title {
  font-family: var(--font-sans);
  font-weight: 600;
  font-size: 14.5px;
  letter-spacing: -0.01em;
  color: var(--fg);
}
.cup-ext { color: var(--fg-subtle); font-size: 13px; }
.cup-sub {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.06em;
  color: var(--fg-subtle);
  text-transform: uppercase;
}
.cup-order { margin: 2px 0 0; font-size: 13px; color: var(--fg-muted); }

.page-header {
  max-width: 1440px;
  margin: 0 auto;
  padding: 56px 24px 36px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 32px;
  flex-wrap: wrap;
}
.page-kicker {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  margin-bottom: 12px;
}
.page-header h1 {
  font-size: clamp(2.1rem, 4.5vw, 3.5rem);
  font-weight: 800;
}
.page-sub {
  margin: 12px 0 0;
  color: var(--fg-muted);
  max-width: 560px;
  font-size: 15.5px;
}
.stat-strip {
  display: flex;
  gap: 28px;
  margin-top: 22px;
  flex-wrap: wrap;
}
.stat-val {
  display: block;
  font-family: var(--font-display);
  font-size: 24px;
  font-weight: 700;
  color: var(--fg);
}
.stat-lbl {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--fg-subtle);
}
.header-links {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.filter-bar {
  position: sticky;
  top: 64px;
  z-index: 30;
  background: rgba(0, 0, 0, 0.92);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
}
.filter-inner {
  max-width: 1440px;
  margin: 0 auto;
  padding: 12px 24px;
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.search-in {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  padding: 7px 12px;
  font-size: 13.5px;
  color: var(--fg);
  min-width: 220px;
  outline: none;
}
.search-in:focus { border-color: var(--border-hover); }
.search-in::placeholder { color: var(--fg-subtle); }
.fbtn, .vbtn {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--fg-muted);
  padding: 6px 12px;
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
  transition: all 0.18s ease;
}
.fbtn:hover, .vbtn:hover { color: var(--fg); border-color: var(--border-hover); }
.fbtn.active, .vbtn.active {
  background: var(--fg);
  color: #000;
  border-color: var(--fg);
}
.view-switch {
  margin-left: auto;
  display: flex;
}
.view-switch .vbtn + .vbtn { border-left: none; }

.band-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  margin: 48px 0 18px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
}
.band-head h2 {
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--fg-subtle);
}
.mono-meta {
  font-family: var(--font-code);
  font-size: 11.5px;
  letter-spacing: 0.06em;
  color: var(--fg-subtle);
}

.photo-band-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}
.photo-cell {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  transition: border-color 0.2s ease;
}
.photo-cell:hover { border-color: var(--border-hover); }
.photo-cell img {
  width: 100%;
  aspect-ratio: 3 / 2;
  object-fit: cover;
}
.photo-body {
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex: 1;
}
.photo-top {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 10px;
}
.photo-body h3 {
  font-family: var(--font-sans);
  font-size: 16px;
  font-weight: 600;
  letter-spacing: -0.01em;
}
.price-tag {
  font-family: var(--font-code);
  font-size: 12.5px;
  color: var(--fg);
  white-space: nowrap;
}
.st-code {
  display: inline-block;
  padding: 1px 6px;
  border: 1px solid var(--border-strong);
  font-family: var(--font-code);
  font-size: 10.5px;
  color: var(--fg-muted);
  margin-right: 6px;
}
.stamps { display: flex; gap: 6px; flex-wrap: wrap; }
.stamp {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  padding: 2px 7px;
  border: 1px solid var(--border);
  color: var(--fg-subtle);
}
.stamp.top { color: var(--fg); border-color: rgba(255, 255, 255, 0.32); }
.stamp.cash { color: #e2a45b; border-color: rgba(226, 164, 91, 0.35); }
.clamp-2 {
  margin: 0;
  font-size: 13.5px;
  color: var(--fg-muted);
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.card-actions {
  margin-top: auto;
  padding-top: 8px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.text-link {
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fg-muted);
  transition: color 0.18s ease;
}
.text-link:hover { color: var(--fg); }
.text-link.accent { color: var(--accent); }

.index-list { border-top: 1px solid var(--border); }
.index-row {
  display: grid;
  grid-template-columns: 36px 56px 1.25fr 1fr 1.6fr 120px;
  gap: 16px;
  align-items: center;
  padding: 16px 4px;
  border-bottom: 1px solid var(--border);
}
.index-row:hover { background: var(--bg-elevated); }
.index-num {
  font-family: var(--font-code);
  font-size: 12px;
  color: var(--fg-faint);
}
.row-cup {
  width: 48px;
  height: 48px;
  object-fit: cover;
  border: 1px solid var(--border);
}
.row-cup-empty {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  border: 1px solid var(--border);
  font-family: var(--font-code);
  font-size: 11px;
  color: var(--fg-faint);
}
.index-price {
  text-align: right;
  font-family: var(--font-code);
  font-size: 13px;
}

.bkk-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}
.bkk-cell {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.bkk-cell:hover { border-color: var(--border-hover); }
.bkk-top { display: flex; gap: 12px; align-items: center; }
.bkk-top-meta { flex: 1; min-width: 0; }
.bkk-cell h3 {
  font-family: var(--font-sans);
  font-size: 15.5px;
  font-weight: 600;
}

.stays-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  margin-bottom: 72px;
}
.stay-cell {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
}
.stay-cell h3 {
  font-family: var(--font-sans);
  font-size: 16px;
  font-weight: 600;
  margin: 4px 0 6px;
}

.cost-spread {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr);
  gap: 32px;
  padding: 40px 0 80px;
}
.receipt-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border-strong);
  padding: 28px;
  font-family: var(--font-code);
  font-size: 13.5px;
}
.rc-head {
  padding-bottom: 16px;
  margin-bottom: 14px;
  border-bottom: 1px dashed var(--border-strong);
}
.rc-row {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  padding: 8px 0;
  border-bottom: 1px solid var(--border);
  color: var(--fg-muted);
}
.rc-row span:last-child { color: var(--fg); }
.rc-row.struck span { text-decoration: line-through; color: var(--fg-faint); }
.rc-row.total {
  border-bottom: none;
  border-top: 1px solid var(--border-strong);
  margin-top: 10px;
  padding-top: 14px;
  font-size: 15px;
  font-weight: 600;
  color: var(--fg);
}
.toggle-box {
  margin-top: 18px;
  padding: 14px;
  border: 1px solid var(--border);
  background: var(--bg-card);
  display: flex;
  gap: 12px;
  align-items: flex-start;
  cursor: pointer;
  font-family: var(--font-sans);
  font-size: 13.5px;
}
.bar-list {
  margin-top: 28px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.bar-top {
  display: flex;
  justify-content: space-between;
  font-family: var(--font-code);
  font-size: 12px;
  color: var(--fg-muted);
  margin-bottom: 6px;
}
.bar-track {
  height: 4px;
  background: var(--bg-card);
}
.bar-fill {
  height: 100%;
  background: var(--fg-muted);
}
.bar-fill.acc { background: var(--fg); }
.note-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  padding: 18px 20px;
  margin-bottom: 12px;
}
.note-kicker {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  margin: 0 0 6px;
}

.gear-hero {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 32px;
  padding: 48px 0 40px;
  border-bottom: 1px solid var(--border);
  align-items: center;
}
.gear-hero img {
  width: 100%;
  aspect-ratio: 16 / 10;
  object-fit: cover;
  border: 1px solid var(--border);
}
.spec-group { margin-top: 40px; }
.spec-row {
  display: grid;
  grid-template-columns: 260px 1fr auto;
  gap: 24px;
  align-items: center;
  padding: 20px 0;
  border-bottom: 1px solid var(--border);
}
.spec-row h3 {
  font-family: var(--font-sans);
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 4px;
}

.post-shell {
  max-width: 1120px;
  margin: 0 auto;
  padding: 36px 24px 88px;
}
.post-crumb {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding-bottom: 24px;
  border-bottom: 1px solid var(--border);
}
.crumb-link {
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-muted);
  transition: color 0.18s ease;
}
.crumb-link:hover { color: var(--fg); }
.crumb-mid { display: flex; align-items: center; gap: 12px; }
.badge {
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  padding: 3px 9px;
  border: 1px solid var(--border-strong);
  color: var(--fg-muted);
}
.post-header {
  max-width: 720px;
  margin: 48px auto 44px;
  text-align: center;
}
.post-kicker {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  margin-bottom: 14px;
}
.post-header h1 {
  font-size: clamp(2rem, 4.4vw, 3.2rem);
  font-weight: 800;
}
.post-lead {
  margin: 16px auto 0;
  font-size: 16px;
  color: var(--fg-muted);
  max-width: 560px;
}

.pill-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 20px;
}
.log-list {
  max-width: 820px;
  margin: 0 auto;
  border-top: 1px solid var(--border);
}
.log-row {
  display: grid;
  grid-template-columns: 76px 1fr auto;
  gap: 20px;
  align-items: start;
  padding: 18px 4px;
  border-bottom: 1px solid var(--border);
}
.log-date {
  font-family: var(--font-code);
  font-size: 12px;
  color: var(--fg-subtle);
  padding-top: 3px;
}
.log-main strong {
  display: block;
  font-size: 15.5px;
  font-weight: 600;
}
.log-main p {
  margin: 5px 0 0;
  font-size: 14px;
  color: var(--fg-muted);
}

.gal-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 16px;
}
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 6px;
}
.gallery-grid.plate { grid-template-columns: 1fr; gap: 18px; max-width: 880px; margin: 0 auto; }
.gal-btn {
  position: relative;
  display: block;
  width: 100%;
  padding: 0;
  border: 1px solid var(--border);
  background: var(--bg-card);
  cursor: pointer;
  overflow: hidden;
  aspect-ratio: 3 / 2;
}
.gallery-grid.plate .gal-btn { aspect-ratio: auto; }
.gal-btn img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}
.gal-btn:hover img { transform: scale(1.02); }
.gal-num {
  position: absolute;
  bottom: 10px;
  right: 10px;
  background: rgba(0, 0, 0, 0.72);
  padding: 2px 7px;
  font-family: var(--font-code);
  font-size: 11px;
  color: rgba(255, 255, 255, 0.8);
}

.lightbox {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(0, 0, 0, 0.94);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.lightbox[hidden] { display: none; }
.lb-fig {
  margin: 0;
  max-width: 90vw;
  max-height: 86vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
}
.lb-fig img { max-height: 78vh; width: auto; max-width: 90vw; object-fit: contain; }
.lb-close, .lb-nav {
  position: fixed;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid var(--border-strong);
  color: #fff;
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  cursor: pointer;
  font-size: 18px;
}
.lb-close { top: 20px; right: 20px; }
.lb-prev { left: 20px; top: 50%; transform: translateY(-50%); }
.lb-next { right: 20px; top: 50%; transform: translateY(-50%); }

.scrubber-stage {
  position: relative;
  width: 100%;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  overflow: hidden;
}
.es-img { display: none; width: 100%; max-height: 74vh; object-fit: contain; }
.es-img.active { display: block; }
.stage-controls {
  margin-top: 12px;
  padding: 16px 20px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}
.stage-desc { margin: 0; font-size: 14px; color: var(--fg-muted); }
.stage-actions { display: flex; gap: 12px; align-items: center; }

.post-pager {
  margin-top: 72px;
  padding-top: 28px;
  border-top: 1px solid var(--border);
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 16px;
  align-items: center;
}
.pager-link { display: flex; flex-direction: column; gap: 4px; }
.pager-link.right { text-align: right; }
.pager-dir {
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--fg-subtle);
}
.pager-link strong { font-size: 15px; font-weight: 600; color: var(--fg-muted); transition: color 0.18s ease; }
.pager-link:hover strong { color: var(--fg); }
.pager-all {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  padding: 8px 14px;
  border: 1px solid var(--border);
}
.pager-all:hover { color: var(--fg); border-color: var(--border-hover); }

.site-footer {
  border-top: 1px solid var(--border);
  margin-top: 40px;
}
.footer-inner {
  max-width: 1440px;
  margin: 0 auto;
  padding: 36px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  flex-wrap: wrap;
}
.footer-copy {
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--fg-faint);
}
.footer-links {
  display: flex;
  gap: 24px;
  flex-wrap: wrap;
}
.footer-links a {
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-subtle);
  transition: color 0.2s ease;
}
.footer-links a:hover { color: var(--fg); }

@media (max-width: 1024px) {
  .cup-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .photo-band-grid, .bkk-grid, .stays-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .index-row { grid-template-columns: 32px 52px 1fr 90px; }
  .col-hide { display: none; }
  .cost-spread, .gear-hero { grid-template-columns: 1fr; }
  .spec-row { grid-template-columns: 1fr; gap: 10px; }
}
@media (max-width: 768px) {
  .nav-links { display: none; }
  .nav-toggle { display: inline-flex; }
  .editorial-grid, .gallery-grid { grid-template-columns: 1fr; }
  .photo-band-grid, .bkk-grid, .stays-grid { grid-template-columns: 1fr; }
  .hero-controls { display: none; }
  .hero-content { padding-bottom: 42px; }
  .log-row { grid-template-columns: 1fr; gap: 6px; }
  .post-pager { grid-template-columns: 1fr; gap: 20px; }
  .pager-link.right { text-align: left; }
}
"""


def page_shell(title, desc, active, body_html, links, script_html="", is_hero_page=False):
    nav_cls = "site-nav" if is_hero_page else "site-nav solid"
    nav_items = [
        ("home", "/", "Journal"),
        ("tokyo", "/tokyo", "Tokyo"),
        ("bangkok", "/bangkok", "Bangkok"),
        ("japan-cost", "/japan-cost", "Budget"),
        ("gear", "/gear", "Gear"),
    ]
    links_html = "".join(
        f'<a class="nav-link{" active" if key == active else ""}" href="{href}">{label}</a>'
        for key, href, label in nav_items
    )
    drawer_links = "".join(
        f'<a class="{"active" if key == active else ""}" href="{href}">{label}</a>'
        for key, href, label in nav_items
    )
    blog_url = escape(links["socials"]["blog"])
    latte_url = escape(links["socials"]["latte-city"])
    yt_url = escape(links["socials"]["youtube"])
    tt_url = escape(links["socials"]["tiktok"])
    spacer = "" if is_hero_page else '<div class="nav-spacer"></div>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="{nav_cls}" id="siteNav">
  <div class="nav-inner">
    <a class="brand-group" href="/">
      <span class="brand-logo">{WORDMARK_SVG}</span>
      <span class="brand-div">/</span>
      <span class="brand-sub">Travel</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      {links_html}
      <a class="nav-ext" href="{blog_url}" target="_blank" rel="noopener">ejmercado.com &#8599;</a>
    </nav>
    <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" aria-controls="navDrawer">Menu</button>
  </div>
</header>
<div class="nav-drawer" id="navDrawer">
  {drawer_links}
  <a href="{blog_url}" target="_blank" rel="noopener">ejmercado.com &#8599;</a>
</div>
{spacer}
<main>
{body_html}
</main>
<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-copy">ejmercado &middot; Travel Notes</div>
    <div class="footer-links">
      <a href="{blog_url}" target="_blank" rel="noopener">Blog &#8599;</a>
      <a href="{latte_url}" target="_blank" rel="noopener">Latte City &#8599;</a>
      <a href="{yt_url}" target="_blank" rel="noopener">YouTube &#8599;</a>
      <a href="{tt_url}" target="_blank" rel="noopener">TikTok &#8599;</a>
    </div>
  </div>
</footer>
<script>
(function(){{
  var nav = document.getElementById('siteNav');
  var toggle = document.getElementById('navToggle');
  var drawer = document.getElementById('navDrawer');
  function onScroll(){{
    if (!nav.classList.contains('solid')) {{
      nav.classList.toggle('scrolled', window.scrollY > 20);
    }}
  }}
  window.addEventListener('scroll', onScroll, {{ passive: true }});
  onScroll();
  toggle.addEventListener('click', function(){{
    var open = !drawer.classList.contains('open');
    drawer.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.textContent = open ? 'Close' : 'Menu';
  }});
}})();
</script>
{script_html}
</body>
</html>
"""


def render_cup_card(lc, subline, attrs="", extra_cls="", lazy=True):
    badge_html = ""
    if lc.get("rating") == "top_pick":
        badge_html = '<span class="cup-badge top">&#9733; Top pick</span>'
    elif lc.get("rating") == "worth_a_visit":
        badge_html = '<span class="cup-badge">Worth a visit</span>'
    price_part = f" · {escape(lc['price'])}" if lc.get("price") else ""
    cls = f"cup-card {extra_cls}".strip()
    load_attr = ' loading="lazy"' if lazy else ""
    return f"""
  <a class="{cls}" href="{escape(lc['url'])}" target="_blank" rel="noopener" {attrs}>
    <div class="cup-tile">
      <img src="{escape(lc['card'])}" alt="{escape(lc['order'])} at {escape(lc['name'])}" width="480" height="480"{load_attr} decoding="async">
    </div>
    <div class="cup-meta">
      {badge_html}
      <div class="cup-head">
        <h3 class="cup-title">{escape(lc['name'])}</h3>
        <span class="cup-ext" aria-hidden="true">&#8599;</span>
      </div>
      <div class="cup-sub">{subline}</div>
      <p class="cup-order">{escape(lc['order'])}{price_part}</p>
    </div>
  </a>
"""


def render_home(cdn, links, latte_city, posts):
    slides = [
        {
            "img": cdn.get("hero/tokyo-rain.jpg", ""),
            "kicker": "TOKYO · AUG – SEP 2026",
            "title": "Thirty-two cups in fifteen days.",
            "cap": "Walking loops, capsule hotels, and quiet coffee counters across Tokyo.",
            "cta_label": "Explore Tokyo Guide",
            "cta_href": "/tokyo",
            "sec_label": "Watch the Video",
            "sec_href": links["socials"]["tokyo-video"],
            "sec_ext": True,
        },
        {
            "img": cdn.get("hero/tokyo-night.jpg", ""),
            "kicker": "FIELD LOG · 15 NIGHTS",
            "title": "Notes from the road.",
            "cap": "Photo essays, day-by-day route notes, and a reconciled $2,300 trip receipt.",
            "cta_label": "Read 15-Day Log",
            "cta_href": "/p/tokyo-15-day-log",
            "sec_label": "See $2,300 Receipt",
            "sec_href": "/japan-cost",
            "sec_ext": False,
        },
        {
            "img": cdn.get("hero/bangkok-rain.jpg", ""),
            "kicker": "BANGKOK · 27 STOPS",
            "title": "Dirty lattes between showers.",
            "cap": "Light roasts, neighborhood walks, and laptop-friendly cafés across Bangkok.",
            "cta_label": "Explore Bangkok Guide",
            "cta_href": "/bangkok",
            "sec_label": "Bangkok Photo Essay",
            "sec_href": "/p/bangkok-between-showers",
            "sec_ext": False,
        },
    ]
    slide_html = []
    dot_html = []
    for idx, s in enumerate(slides):
        active_cls = " active" if idx == 0 else ""
        sec_attr = ' target="_blank" rel="noopener"' if s["sec_ext"] else ""
        sec_arrow = "&#8599;" if s["sec_ext"] else "&rarr;"
        slide_html.append(f"""
  <div class="hero-slide{active_cls}" data-slide="{idx}">
    <img src="{escape(s['img'])}" alt="{escape(s['title'])}"{" loading='eager'" if idx == 0 else " loading='lazy'"}>
    <div class="hero-scrim-top"></div>
    <div class="hero-scrim-bot"></div>
    <div class="hero-content">
      <div class="hero-kicker">{escape(s['kicker'])}</div>
      <h1 class="hero-title">{escape(s['title'])}</h1>
      <p class="hero-cap">{escape(s['cap'])}</p>
      <div class="hero-actions">
        <a class="btn-primary" href="{escape(s['cta_href'])}">{escape(s['cta_label'])} &rarr;</a>
        <a class="btn-ghost" href="{escape(s['sec_href'])}"{sec_attr}>{escape(s['sec_label'])} {sec_arrow}</a>
      </div>
    </div>
  </div>
""")
        dot_html.append(f'<button class="hero-dot{active_cls}" type="button" data-dot="{idx}" aria-label="Slide {idx + 1}"></button>')

    guides = [
        ("CITY GUIDE · 32 STOPS", "Tokyo · 32 Cafés", "Station codes, orders, prices, and walking loops.", "/tokyo", cdn.get("hero/tokyo-map.jpg", "")),
        ("CITY GUIDE · 27 STOPS", "Bangkok · 27 Cafés", "Dirty lattes, light roasts, and quiet rooms.", "/bangkok", cdn.get("luts/01_Kissaten_Warm_after.jpg", cdn.get("hero/bangkok-rain.jpg", ""))),
        ("EXPENSES · 15 NIGHTS", "Japan · $2,300 Receipt", "Flights, capsule pods, trains, meals, and cafés.", "/japan-cost", cdn.get("hero/japan-cost.jpg", "")),
        ("CARRY · ONE BAG", "Camera & Carry Kit", "Nikon Z50 II, DJI Pocket 4 Pro, and 15-day setup.", "/gear", cdn.get("hero/gear-kit.jpg", "")),
    ]
    guide_tiles = "".join(f"""
  <a class="photo-tile" href="{href}">
    <img src="{escape(img)}" alt="{escape(title)}" decoding="async">
    <div class="tile-scrim"></div>
    <div class="tile-meta">
      <span class="tile-kicker">{escape(kicker)}</span>
      <h2 class="tile-title">{escape(title)}</h2>
      <p class="tile-hook">{escape(hook)}</p>
    </div>
  </a>
""" for kicker, title, hook, href, img in guides)

    post_tiles = "".join(f"""
  <a class="photo-tile" href="/p/{escape(p['slug'])}">
    <img src="{escape(p['thumb'])}" alt="{escape(p['title'])}" decoding="async">
    <div class="tile-scrim"></div>
    <div class="tile-meta">
      <span class="tile-kicker">{escape(p['category'])} &middot; {escape(p['tag'])}</span>
      <h2 class="tile-title">{escape(p['title'])}</h2>
      <p class="tile-hook">{escape(p['hook'])}</p>
    </div>
  </a>
""" for p in posts)

    cup_cards = "".join(
        render_cup_card(p, f"{escape(p['city'])} · {escape(p['area'])}", lazy=False)
        for p in latte_city["top_picks"][:4]
    )
    lc_site = escape(latte_city["site_url"])

    body = f"""
<section class="hero" id="heroCarousel" aria-roledescription="carousel">
  {"".join(slide_html)}
  <div class="hero-controls">
    <div class="hero-dots" id="heroDots">{"".join(dot_html)}</div>
    <button class="hero-arrow" type="button" id="heroPrev" aria-label="Previous slide">&larr;</button>
    <button class="hero-arrow" type="button" id="heroNext" aria-label="Next slide">&rarr;</button>
  </div>
  <div class="hero-progress"><div class="hero-progress-bar" id="heroBar"></div></div>
</section>

<section class="section-band">
  <div class="sec-head">
    <span class="sec-label">Field Guides</span>
    <span class="sec-note">Tokyo &middot; Bangkok &middot; Cost &middot; Kit</span>
  </div>
  <div class="editorial-grid">
    {guide_tiles}
  </div>
</section>

<section class="section-band">
  <div class="sec-head">
    <span class="sec-label">Travel Notes &amp; Photo Essays</span>
    <span class="sec-note">{len(posts):02d} Entries</span>
  </div>
  <div class="editorial-grid">
    {post_tiles}
  </div>
</section>

<section class="section-band last">
  <div class="sec-head">
    <span class="sec-label">Latte City Overhead Archive</span>
    <span class="sec-note"><a href="{lc_site}" target="_blank" rel="noopener">All {latte_city['total_cafes']} Cups &#8599;</a></span>
  </div>
  <div class="cup-row">
    {cup_cards}
  </div>
</section>
"""
    script = """<script>
(function(){
  var slides = Array.from(document.querySelectorAll('#heroCarousel .hero-slide'));
  var dots = Array.from(document.querySelectorAll('#heroDots .hero-dot'));
  var bar = document.getElementById('heroBar');
  var idx = 0;
  var duration = 9000;
  var timer = null;
  function show(i){
    idx = (i + slides.length) % slides.length;
    slides.forEach(function(s, k){ s.classList.toggle('active', k === idx); });
    dots.forEach(function(d, k){ d.classList.toggle('active', k === idx); });
    restartBar();
  }
  function restartBar(){
    if (bar) {
      bar.style.transition = 'none';
      bar.style.width = '0%';
      void bar.offsetWidth;
      bar.style.transition = 'width ' + duration + 'ms linear';
      bar.style.width = '100%';
    }
    clearInterval(timer);
    timer = setInterval(function(){ show(idx + 1); }, duration);
  }
  dots.forEach(function(d){ d.addEventListener('click', function(){ show(Number(d.dataset.dot)); }); });
  document.getElementById('heroPrev').addEventListener('click', function(){ show(idx - 1); });
  document.getElementById('heroNext').addEventListener('click', function(){ show(idx + 1); });
  document.addEventListener('keydown', function(e){
    if (e.key === 'ArrowLeft') show(idx - 1);
    if (e.key === 'ArrowRight') show(idx + 1);
  });
  restartBar();
})();
</script>"""
    return page_shell(
        "Travel Notes & Coffee Guides — ejmercado",
        "Travel photo essays, 59 curated cafés across Tokyo and Bangkok, a reconciled $2,300 Japan receipt, and camera gear.",
        "home",
        body,
        links,
        script_html=script,
        is_hero_page=True,
    )


def render_tokyo(cafes, cdn, links, latte_city):
    lc_site = escape(latte_city["site_url"])
    lc_map = latte_city["by_tokyo_name"]
    loops = sorted({c["loop"] for c in cafes})
    fbtns = [
        f'<button class="fbtn active" type="button" data-filter="all">All ({len(cafes)})</button>',
        '<button class="fbtn" type="button" data-filter="top">Top Picks</button>',
        '<button class="fbtn" type="button" data-filter="cash">Cash Only</button>',
    ]
    for lp in loops:
        fbtns.append(f'<button class="fbtn" type="button" data-loop="{escape(lp)}">{escape(lp)}</button>')

    photo_cards = []
    index_rows = []
    cup_cards = []
    for idx, c in enumerate(cafes, 1):
        price = f"¥{c['price_jpy']:,}"
        code = escape(c.get("station_code", ""))
        lc = lc_map.get(c["name"])
        search_blob = f"{c['name']} {c['neighborhood']} {c['loop']} {c['order']} {c['verdict']} {code}".lower()
        attrs = f'data-tier="{escape(c.get("tier", ""))}" data-cash="{"1" if c.get("cash_only") else "0"}" data-loop="{escape(c["loop"])}" data-search="{escape(search_blob)}"'
        stamps = []
        if c.get("tier") == "top":
            stamps.append('<span class="stamp top">Top Pick</span>')
        if c.get("cash_only"):
            stamps.append('<span class="stamp cash">Cash Only</span>')
        if c.get("reservation"):
            stamps.append('<span class="stamp">Reserve</span>')

        if c.get("photo"):
            img_url = lc["photo"] if lc and lc.get("photo") else cdn.get(c["photo"], "")
            lc_photo_link = (
                f'<a class="text-link accent" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>'
                if lc else ""
            )
            photo_cards.append(f"""
  <article class="photo-cell filterable" {attrs}>
    <img src="{escape(img_url)}" alt="{escape(c['name'])}" loading="lazy" decoding="async">
    <div class="photo-body">
      <div class="photo-top">
        <h3>{escape(c['name'])}</h3>
        <span class="price-tag">{price}</span>
      </div>
      <div class="mono-meta"><span class="st-code">{code}</span>{escape(c['neighborhood'])}</div>
      <div class="stamps">{"".join(stamps)}</div>
      <p class="clamp-2">{escape(c['verdict'])}</p>
      <div class="card-actions">
        {lc_photo_link}
        <a class="text-link" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Maps &rarr;</a>
      </div>
    </div>
  </article>
""")

        if lc:
            cup_cell = f'<a href="{escape(lc["url"])}" target="_blank" rel="noopener" title="{escape(c["name"])}"><img class="row-cup" src="{escape(lc["thumb"])}" alt="{escape(lc["order"])} at {escape(c["name"])}" width="48" height="48" loading="lazy" decoding="async"></a>'
            lc_row_link = f'<a class="text-link accent" style="display:block;margin-top:4px;" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &#8599;</a>'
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
      <div class="mono-meta" style="margin-top:2px;"><span class="st-code">{code}</span>{escape(c.get('station', c['neighborhood']))}</div>
      <div class="stamps" style="margin-top:6px;">{"".join(stamps)}</div>
    </div>
    <div class="col-hide" style="font-size:14px;color:var(--fg-muted);"><strong style="color:var(--fg);">Order:</strong> {escape(c['order'])}</div>
    <div class="col-hide" style="font-size:13.5px;color:var(--fg-muted);">{escape(c['verdict'])}</div>
    <div class="index-price">
      <div>{price}</div>
      {lc_row_link}
      <a class="text-link" style="display:block;margin-top:4px;" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Maps &rarr;</a>
    </div>
  </div>
""")

    video_url = escape(links["socials"]["tokyo-video"])
    body = f"""
<section class="page-header">
  <div>
    <div class="page-kicker">City Guide &middot; Tokyo</div>
    <h1>Tokyo &middot; 32 Cafés</h1>
    <p class="page-sub">Every coffee counter visited over fifteen days in Tokyo, organized by walking loop with station exits and cup notes.</p>
    <div class="stat-strip">
      <div><span class="stat-val">32</span><span class="stat-lbl">Stops</span></div>
      <div><span class="stat-val">15</span><span class="stat-lbl">Days</span></div>
      <div><span class="stat-val">28</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
  </div>
  <div class="header-links">
    <a class="btn-outline" href="{video_url}" target="_blank" rel="noopener">Watch Video &#8599;</a>
    <a class="btn-outline" href="{lc_site}/tokyo/" target="_blank" rel="noopener">28 Cups &#8599;</a>
    <a class="btn-outline" href="{lc_site}/map/?city=Tokyo" target="_blank" rel="noopener">Pin Map &#8599;</a>
  </div>
</section>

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

<div class="container">
  <div id="cupGridWrap" hidden>
    <div class="band-head">
      <h2>Tokyo Overhead Cups &middot; Latte City</h2>
      <span class="mono-meta" id="cupCount">{len(cup_cards)} CUPS</span>
    </div>
    <div class="cup-row" id="cupGrid">
      {"".join(cup_cards)}
    </div>
  </div>

  <div id="indexViewWrap">
    <div id="photoBandWrap">
      <div class="band-head">
        <h2>Photographed Stops</h2>
        <span class="mono-meta">NIKON Z50 II</span>
      </div>
      <div class="photo-band-grid" id="photoBandGrid">
        {"".join(photo_cards)}
      </div>
    </div>

    <div class="band-head">
      <h2>Complete 32-Stop Index</h2>
      <span class="mono-meta" id="matchCount">32 STOPS</span>
    </div>
    <div class="index-list" id="indexList">
      {"".join(index_rows)}
    </div>
  </div>

  <div class="band-head" style="margin-top:64px;">
    <h2>Where I Stayed</h2>
    <span class="mono-meta">3 CAPSULE HOTELS</span>
  </div>
  <div class="stays-grid">
    <div class="stay-cell">
      <div><div class="note-kicker">Shibuya &middot; ~$75/night</div><h3>The Millennials Shibuya</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Best lounge and walkability.</p></div>
      <a class="btn-outline" href="/go/millennials-shibuya" target="_blank" rel="noopener">Check Rates &#8599;</a>
    </div>
    <div class="stay-cell">
      <div><div class="note-kicker">Ichigaya &middot; ~$47/night</div><h3>First Cabin Ichigaya</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Standing cabin with indoor bath.</p></div>
      <a class="btn-outline" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Check Rates &#8599;</a>
    </div>
    <div class="stay-cell">
      <div><div class="note-kicker">Asakusa &middot; ~$41/night</div><h3>Resol Poshtel Asakusa</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Quiet East Tokyo base near Kuramae.</p></div>
      <a class="btn-outline" href="/go/resol-asakusa" target="_blank" rel="noopener">Check Rates &#8599;</a>
    </div>
  </div>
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
})();
</script>"""
    return page_shell(
        "Tokyo · 32 Cafés — ejmercado",
        "All 32 specialty cafés visited in Tokyo with station codes, Latte City overhead cups, prices, orders, and Google Maps links.",
        "tokyo",
        body,
        links,
        script_html=script,
    )


def render_bangkok(cafes, links, latte_city):
    lc_site = escape(latte_city["site_url"])
    lc_map = latte_city["by_bangkok_name"]
    loops = sorted({c["loop"] for c in cafes})
    fbtns = [
        f'<button class="fbtn active" type="button" data-filter="all">All ({len(cafes)})</button>',
        '<button class="fbtn" type="button" data-filter="top">Top Picks</button>',
        '<button class="fbtn" type="button" data-filter="work">Laptop OK</button>',
    ]
    for lp in loops:
        fbtns.append(f'<button class="fbtn" type="button" data-loop="{escape(lp)}">{escape(lp)}</button>')

    cells = []
    cup_cards = []
    for idx, c in enumerate(cafes, 1):
        price = f"฿{c['price_thb']}" if c.get("price_thb") else "Included"
        lc = lc_map.get(c["name"])
        search_blob = f"{c['name']} {c['neighborhood']} {c['loop']} {c['order']} {c['verdict']}".lower()
        attrs = f'data-tier="{escape(c.get("tier", ""))}" data-work="{"1" if c.get("work_friendly") else "0"}" data-loop="{escape(c["loop"])}" data-search="{escape(search_blob)}"'
        stamps = []
        if c.get("tier") == "top":
            stamps.append('<span class="stamp top">Top Pick</span>')
        if c.get("work_friendly"):
            stamps.append('<span class="stamp">Laptop OK</span>')

        if lc:
            cup_thumb = f'<a href="{escape(lc["url"])}" target="_blank" rel="noopener"><img class="row-cup" src="{escape(lc["thumb"])}" alt="{escape(lc["order"])} at {escape(c["name"])}" width="48" height="48" loading="lazy" decoding="async"></a>'
            lc_action = f'<a class="text-link accent" href="{escape(lc["url"])}" target="_blank" rel="noopener">Cup &amp; Film &#8599;</a>'
            cup_cards.append(render_cup_card(lc, f"{escape(c['neighborhood'])} · {escape(c['loop'])}", attrs=attrs, extra_cls="filterable"))
        else:
            cup_thumb = f'<span class="row-cup-empty">{idx:02d}</span>'
            lc_action = ""

        cells.append(f"""
  <article class="bkk-cell filterable" {attrs}>
    <div class="bkk-top">
      {cup_thumb}
      <div class="bkk-top-meta">
        <div class="photo-top">
          <h3><span class="mono-meta" style="margin-right:6px;">{idx:02d}</span>{escape(c['name'])}</h3>
          <span class="price-tag">{price}</span>
        </div>
        <div class="mono-meta">{escape(c['neighborhood'])} &middot; {escape(c['loop'])}</div>
      </div>
    </div>
    <div class="stamps">{"".join(stamps)}</div>
    <p style="margin:2px 0 0;font-size:14px;color:var(--fg-muted);"><strong style="color:var(--fg);">Order:</strong> {escape(c['order'])}</p>
    <p style="margin:0;font-size:13.5px;color:var(--fg-muted);line-height:1.5;">{escape(c['verdict'])}</p>
    <div class="card-actions">
      {lc_action}
      <a class="text-link" href="{escape(c['maps_url'])}" target="_blank" rel="noopener">Maps &rarr;</a>
    </div>
  </article>
""")

    body = f"""
<section class="page-header">
  <div>
    <div class="page-kicker">City Guide &middot; Bangkok</div>
    <h1>Bangkok &middot; 27 Cafés</h1>
    <p class="page-sub">Dirty lattes, light-roast pour overs, and quiet tables across Phrom Phong, Asok, Ari, and the old town.</p>
    <div class="stat-strip">
      <div><span class="stat-val">27</span><span class="stat-lbl">Stops</span></div>
      <div><span class="stat-val">14</span><span class="stat-lbl">Days</span></div>
      <div><span class="stat-val">23</span><span class="stat-lbl">Cup Photos</span></div>
    </div>
  </div>
  <div class="header-links">
    <a class="btn-outline" href="{lc_site}/bangkok/" target="_blank" rel="noopener">23 Cups &#8599;</a>
    <a class="btn-outline" href="{lc_site}/map/?city=Bangkok" target="_blank" rel="noopener">Pin Map &#8599;</a>
  </div>
</section>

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

<div class="container">
  <div id="cupGridWrap" hidden>
    <div class="band-head">
      <h2>Bangkok Overhead Cups &middot; Latte City</h2>
      <span class="mono-meta" id="cupCount">{len(cup_cards)} CUPS</span>
    </div>
    <div class="cup-row" id="cupGrid">
      {"".join(cup_cards)}
    </div>
  </div>

  <div id="cardsViewWrap">
    <div class="band-head">
      <h2>Bangkok 27-Stop Index</h2>
      <span class="mono-meta" id="matchCount">27 STOPS</span>
    </div>
    <div class="bkk-grid" id="bkkGrid">
      {"".join(cells)}
    </div>
  </div>

  <div class="band-head" style="margin-top:64px;">
    <h2>Bangkok Basics</h2>
    <span class="mono-meta">AREAS &amp; CONNECTIVITY</span>
  </div>
  <div class="stays-grid">
    <div class="stay-cell">
      <div><div class="note-kicker">Stays</div><h3>Phrom Phong, Asok &amp; Ari</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Walkable to BTS coffee loops.</p></div>
      <a class="btn-outline" href="/go/bangkok-hotels" target="_blank" rel="noopener">Agoda &#8599;</a>
    </div>
    <div class="stay-cell">
      <div><div class="note-kicker">Data</div><h3>Thailand eSIM</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Instant BKK airport data.</p></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <a class="btn-outline" href="/go/esim-saily" target="_blank" rel="noopener">Saily &#8599;</a>
        <a class="btn-outline" href="/go/esim-airalo" target="_blank" rel="noopener">Airalo &#8599;</a>
      </div>
    </div>
    <div class="stay-cell">
      <div><div class="note-kicker">FX &amp; Cover</div><h3>Wise &amp; SafetyWing</h3><p style="margin:0;font-size:13.5px;color:var(--fg-muted);">Low-fee THB card plus travel cover.</p></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <a class="btn-outline" href="/go/wise-card" target="_blank" rel="noopener">Wise &#8599;</a>
        <a class="btn-outline" href="/go/safetywing" target="_blank" rel="noopener">SafetyWing &#8599;</a>
      </div>
    </div>
  </div>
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
})();
</script>"""
    return page_shell(
        "Bangkok · 27 Cafés — ejmercado",
        "All 27 specialty cafés visited in Bangkok with Latte City overhead cups, dirty latte picks, laptop spots, and Google Maps links.",
        "bangkok",
        body,
        links,
        script_html=script,
    )


def render_japan_cost(links):
    body = """
<section class="page-header">
  <div>
    <div class="page-kicker">Expenses &middot; 15 Nights</div>
    <h1>Japan &middot; $2,300 Receipt</h1>
    <p class="page-sub">Reconciled ledger for fifteen nights in Tokyo: three capsule hotels, thirty-two cafés, meals, transit, and flights.</p>
    <div class="stat-strip">
      <div><span class="stat-val">$2,300</span><span class="stat-lbl">Total Core</span></div>
      <div><span class="stat-val">15</span><span class="stat-lbl">Nights</span></div>
      <div><span class="stat-val">~$153</span><span class="stat-lbl">Per Day</span></div>
    </div>
  </div>
  <div class="header-links">
    <a class="btn-outline" href="/p/tokyo-15-day-log">15-Day Trip Log &rarr;</a>
  </div>
</section>

<div class="container">
  <div class="cost-spread">
    <div>
      <div class="receipt-card">
        <div class="rc-head">
          <strong style="color:var(--fg);">TOKYO &middot; 15 NIGHTS &middot; 1 PERSON</strong><br>
          <span style="font-size:12px;color:var(--fg-subtle);">AUG 28 TO SEP 12, 2026 &middot; RECONCILED LEDGER</span>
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
        <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--fg-subtle);margin-top:8px;">
          <span>Daily average (15 days)</span><span id="dailyAmt">~$153 / day</span>
        </div>
        <label class="toggle-box">
          <input type="checkbox" id="exemptToggle" style="margin-top:3px;">
          <span><strong>Visa-exempt passport? (US / UK / EU / AU / SG)</strong><br><span style="color:var(--fg-muted);font-size:13px;">Exclude $67 Japan tourist visa and Philippine travel tax.</span></span>
        </label>
        <p style="margin:14px 0 0;font-size:12px;color:var(--fg-subtle);font-family:var(--font-sans);">Ceiling if all untracked cash (~¥33,650) went to trip spend: ~$2,500. Personal shopping tracked separately ($2,148 net).</p>
      </div>

      <div class="bar-list">
        <div><div class="bar-top"><span>Capsule Hotels (15 nights)</span><span>39% &middot; $896</span></div><div class="bar-track"><div class="bar-fill acc" style="width:39%;"></div></div></div>
        <div><div class="bar-top"><span>Food &amp; 32 Cafés</span><span>27% &middot; $622</span></div><div class="bar-track"><div class="bar-fill" style="width:27%;"></div></div></div>
        <div><div class="bar-top"><span>Flights, Bag &amp; Visa</span><span>13% &middot; $301</span></div><div class="bar-track"><div class="bar-fill" style="width:13%;"></div></div></div>
        <div><div class="bar-top"><span>Trains &amp; Transfers</span><span>9% &middot; $214</span></div><div class="bar-track"><div class="bar-fill" style="width:9%;"></div></div></div>
        <div><div class="bar-top"><span>eSIM &amp; Misc</span><span>7% &middot; $163</span></div><div class="bar-track"><div class="bar-fill" style="width:7%;"></div></div></div>
        <div><div class="bar-top"><span>Traced Cash Coffee</span><span>5% &middot; $104</span></div><div class="bar-track"><div class="bar-fill" style="width:5%;"></div></div></div>
      </div>
    </div>

    <div>
      <div class="note-card">
        <div class="note-kicker">01 &middot; Capsules (~$60/night)</div>
        <p style="margin:0;font-size:14px;color:var(--fg-muted);">Left room in the budget for 32 specialty cafés. Would book more nights at The Millennials Shibuya next time.</p>
      </div>
      <div class="note-card">
        <div class="note-kicker">02 &middot; Biggest Regret ($24 Uber)</div>
        <p style="margin:0;font-size:14px;color:var(--fg-muted);">Ichigaya to Shibuya took 23 minutes by car; the subway was faster and $2.</p>
      </div>
      <div class="note-card">
        <div class="note-kicker">03 &middot; Coffee Range ($11 to $64)</div>
        <p style="margin:0;font-size:14px;color:var(--fg-muted);">Leaves ($11) was best overall value; Glitch ($48) was worth the splurge.</p>
      </div>

      <div class="band-head" style="margin-top:32px;">
        <h2>Stays &amp; Essentials</h2>
      </div>
      <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
        <div><h3 style="font-family:var(--font-sans);font-size:15px;">The Millennials Shibuya</h3><span class="mono-meta">~$75/night &middot; Best lounge</span></div>
        <a class="btn-outline" href="/go/millennials-shibuya" target="_blank" rel="noopener">Agoda &#8599;</a>
      </div>
      <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
        <div><h3 style="font-family:var(--font-sans);font-size:15px;">First Cabin Ichigaya</h3><span class="mono-meta">~$47/night &middot; Indoor bath</span></div>
        <a class="btn-outline" href="/go/first-cabin-ichigaya" target="_blank" rel="noopener">Agoda &#8599;</a>
      </div>
      <div class="note-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
        <div><h3 style="font-family:var(--font-sans);font-size:15px;">Resol Poshtel Asakusa</h3><span class="mono-meta">~$41/night &middot; Budget pod</span></div>
        <a class="btn-outline" href="/go/resol-asakusa" target="_blank" rel="noopener">Agoda &#8599;</a>
      </div>
      <div class="note-card">
        <h3 style="font-family:var(--font-sans);font-size:15px;margin-bottom:10px;">eSIM, FX &amp; Cover</h3>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <a class="btn-outline" href="/go/esim-saily" target="_blank" rel="noopener">Saily &#8599;</a>
          <a class="btn-outline" href="/go/klook-esim" target="_blank" rel="noopener">Klook &#8599;</a>
          <a class="btn-outline" href="/go/wise-card" target="_blank" rel="noopener">Wise &#8599;</a>
          <a class="btn-outline" href="/go/safetywing" target="_blank" rel="noopener">SafetyWing &#8599;</a>
        </div>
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
    return page_shell(
        "Japan · $2,300 Trip Receipt — ejmercado",
        "Exact 15-day Tokyo trip receipt: capsule hotels, 32 cafés, food, transit, eSIM, and flights.",
        "japan-cost",
        body,
        links,
        script_html=script,
    )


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
      <div class="mono-meta">{escape(g['role'])}</div>
    </div>
    <p style="margin:0;font-size:14px;color:var(--fg-muted);">{escape(g['note'])}</p>
    <div><a class="btn-outline" href="/go/{escape(g['slug'])}" target="_blank" rel="noopener">{cta} &#8599;</a></div>
  </div>
""")
        groups.append(f'<div class="spec-group"><div class="band-head"><h2>{escape(cat)}</h2></div>{"".join(rows)}</div>')

    body = f"""
<div class="container" style="padding-bottom:88px;">
  <section class="gear-hero">
    <div>
      <div class="page-kicker">Setup &middot; One Backpack</div>
      <h1>Camera &amp; Carry Kit</h1>
      <p class="page-sub">Everything carried across fifteen nights in Tokyo and two weeks in Bangkok inside a single 35L carry-on pack.</p>
      <div class="stat-strip">
        <div><span class="stat-val">2</span><span class="stat-lbl">Cameras</span></div>
        <div><span class="stat-val">1</span><span class="stat-lbl">Backpack</span></div>
        <div><span class="stat-val">15</span><span class="stat-lbl">Days</span></div>
      </div>
    </div>
    <img src="{escape(street)}" alt="Minimal travel camera and carry kit">
  </section>
  {"".join(groups)}
</div>
"""
    return page_shell(
        "Camera & Carry Kit — ejmercado",
        "Minimalist solo camera, audio, carry, and connectivity kit for Asia travel.",
        "gear",
        body,
        links,
    )


def build_nginx(links):
    redirects = []
    for slug, url in sorted(links["redirects"].items()):
        redirects.append(f"    location = /go/{slug} {{ return 302 {url}; }}")
    redirects.append("    location = /luts { return 301 /p/tokyo-night-edit; }")
    for slug, target in sorted(build_posts.RETIRED_POST_REDIRECTS.items()):
        redirects.append(f"    location = /p/{slug} {{ return 301 {target}; }}")
    conf = f"""server {{
    listen 8080;
    server_name _;
    root /usr/share/nginx/html;
    index index.html;
    absolute_redirect off;
    port_in_redirect off;

    gzip on;
    gzip_types text/plain text/css application/javascript application/json image/svg+xml;

{chr(10).join(redirects)}

    location /media/ {{
        expires 30d;
        add_header Cache-Control "public, max-age=2592000, immutable";
    }}

    location / {{
        try_files $uri $uri.html $uri/index.html =404;
    }}
}}
"""
    NGINX.write_text(conf, encoding="utf-8")


def main():
    DIST.mkdir(parents=True, exist_ok=True)
    luts_html = DIST / "luts.html"
    if luts_html.exists():
        luts_html.unlink()

    links = json.loads((CONFIG / "links.json").read_text(encoding="utf-8"))
    cdn = json.loads((DATA / "cdn_manifest.json").read_text(encoding="utf-8"))
    series = json.loads((DATA / "series_manifest.json").read_text(encoding="utf-8"))
    latte_city = json.loads((DATA / "latte_city.json").read_text(encoding="utf-8"))
    tokyo = json.loads((DATA / "tokyo_cafes.json").read_text(encoding="utf-8"))
    bangkok = json.loads((DATA / "bangkok_cafes.json").read_text(encoding="utf-8"))
    gear = json.loads((DATA / "gear.json").read_text(encoding="utf-8"))

    post_ctx = {
        "tokyo": tokyo,
        "bangkok": bangkok,
        "gear": gear,
        "latte_city": latte_city,
        "cdn": cdn,
        "series": series,
        "links": links,
    }
    posts = build_posts.render_all_posts(DIST, page_shell, post_ctx)

    (DIST / "icon.svg").write_text(ICON_SVG, encoding="utf-8")
    (DIST / "index.html").write_text(render_home(cdn, links, latte_city, posts), encoding="utf-8")
    (DIST / "tokyo.html").write_text(render_tokyo(tokyo, cdn, links, latte_city), encoding="utf-8")
    (DIST / "bangkok.html").write_text(render_bangkok(bangkok, links, latte_city), encoding="utf-8")
    (DIST / "japan-cost.html").write_text(render_japan_cost(links), encoding="utf-8")
    (DIST / "gear.html").write_text(render_gear(gear, cdn, links), encoding="utf-8")
    build_nginx(links)
    print(f"Built index.html, 4 guides, {len(posts)} travel notes, icon.svg, and nginx.conf in {DIST}")


if __name__ == "__main__":
    main()
