import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "dist" / "media"
HERO_DIR = MEDIA / "hero"
CAFES_DIR = MEDIA / "cafes"
LUTS_DIR = MEDIA / "luts"
DATA = ROOT / "data"

HERO_SOURCES = {
    "tokyo-rain.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-02-tokyo-rain/01-PIC-2542.jpg"),
    "tokyo-rain-2.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-02-tokyo-rain/02-PIC-2522.jpg"),
    "tokyo-street.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-04-on-their-way/01-PIC-1474.jpg"),
    "tokyo-lattes.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/01-cover-grid.jpg"),
}

CAFE_SOURCES = {
    "leaves.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/13-leaves.jpg"),
    "nadoya.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/05-nadoya.jpg"),
    "glitch.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/11-glitch.jpg"),
    "philocoffea.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/09-philo.jpg"),
    "fuglen.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/06-fuglen.jpg"),
    "lightup.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/02-lightup.jpg"),
    "amp.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/03-amp.jpg"),
    "porta.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/04-porta.jpg"),
    "mame.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/08-mame.jpg"),
    "littlenap.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/07-littlenap.jpg"),
    "uptoyou.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/12-uptoyou.jpg"),
    "geshary.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/10-geshary.jpg"),
}


def optimize_copy(src, dst, max_w=1200):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(round(im.height * max_w / im.width))), Image.LANCZOS)
    im.save(dst, format="JPEG", quality=84, optimize=True)


def main():
    HERO_DIR.mkdir(parents=True, exist_ok=True)
    CAFES_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {}

    for name, src in HERO_SOURCES.items():
        assert src.exists(), f"Missing hero source: {src}"
        dst = HERO_DIR / name
        optimize_copy(src, dst)
        manifest[f"hero/{name}"] = f"/media/hero/{name}"

    for name, src in CAFE_SOURCES.items():
        assert src.exists(), f"Missing cafe source: {src}"
        dst = CAFES_DIR / name
        optimize_copy(src, dst, max_w=960)
        manifest[f"cafes/{name}"] = f"/media/cafes/{name}"

    for p in sorted(LUTS_DIR.glob("*.jpg")):
        manifest[f"luts/{p.name}"] = f"/media/luts/{p.name}"

    out_path = DATA / "cdn_manifest.json"
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("Wrote:", out_path, f"({len(manifest)} assets)")


if __name__ == "__main__":
    main()
