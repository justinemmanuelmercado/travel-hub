import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "dist" / "media"
HERO_DIR = MEDIA / "hero"
LUTS_DIR = MEDIA / "luts"
DATA = ROOT / "data"

HERO_SOURCES = {
    "tokyo-lattes.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/01-cover-grid.jpg"),
    "tokyo-leaves.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/13-leaves.jpg"),
    "tokyo-glitch.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-01-lattes/11-glitch.jpg"),
    "tokyo-rain.jpg": Path("/Users/justinemmanuelmercado/Projects/youtube/instagram/carousel-02-tokyo-rain/01-PIC-2542.jpg"),
}


def optimize_copy(src, dst, max_w=1400):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(round(im.height * max_w / im.width))), Image.LANCZOS)
    im.save(dst, format="JPEG", quality=85, optimize=True)


def main():
    HERO_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {}

    for name, src in HERO_SOURCES.items():
        dst = HERO_DIR / name
        if src.exists():
            optimize_copy(src, dst)
        if dst.exists():
            manifest[f"hero/{name}"] = f"/media/hero/{name}"

    for p in sorted(LUTS_DIR.glob("*.jpg")):
        manifest[f"luts/{p.name}"] = f"/media/luts/{p.name}"

    out_path = DATA / "cdn_manifest.json"
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("Wrote:", out_path, f"({len(manifest)} assets)")


if __name__ == "__main__":
    main()
