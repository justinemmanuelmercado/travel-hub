import json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "dist" / "media"
DATA = ROOT / "data"
YT = Path("/Users/justinemmanuelmercado/Projects/youtube")

SERIES_SRC = {
    "rain": YT / "instagram" / "carousel-02-tokyo-rain",
    "quiet": YT / "instagram" / "carousel-03-quiet-tokyo",
    "commuters": YT / "instagram" / "carousel-04-on-their-way",
}

EDIT_SRC = YT / "shorts" / "edit-your-travel-photos" / "ve-media"


def auto_trim(im):
    arr = np.array(im)
    mask = (arr < 245).any(axis=2)
    ys, xs = np.where(mask)
    if len(xs) == 0 or len(ys) == 0:
        return im
    x0 = max(0, int(xs.min()) + 4)
    y0 = max(0, int(ys.min()) + 4)
    x1 = min(im.width, int(xs.max()) - 4)
    y1 = min(im.height, int(ys.max()) - 4)
    if x1 - x0 < 100 or y1 - y0 < 100:
        return im
    return im.crop((x0, y0, x1, y1))


def save_opt(im, dst, max_w=1000, quality=80):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if im.width > max_w:
        nh = int(round(im.height * max_w / im.width))
        im = im.resize((max_w, nh), Image.LANCZOS)
    im.save(dst, format="JPEG", quality=quality, optimize=True)


def main():
    manifest = {"rain": [], "quiet": [], "commuters": [], "edit_steps": []}
    total_bytes = 0

    for key, src_dir in SERIES_SRC.items():
        files = sorted(src_dir.glob("*.jpg"))
        assert files, f"No JPGs in {src_dir}"
        for idx, p in enumerate(files, 1):
            im = auto_trim(Image.open(p).convert("RGB"))
            dst = MEDIA / "series" / key / f"{key}-{idx:02d}.jpg"
            save_opt(im, dst, max_w=1000, quality=80)
            total_bytes += dst.stat().st_size
            manifest[key].append(f"/media/series/{key}/{key}-{idx:02d}.jpg")

    edit_files = sorted(p for p in EDIT_SRC.glob("0*.jpg"))
    assert len(edit_files) == 7, f"Expected 7 edit steps, got {len(edit_files)}"
    for idx, p in enumerate(edit_files):
        im = Image.open(p).convert("RGB")
        dst = MEDIA / "edit-steps" / f"step-{idx:02d}.jpg"
        save_opt(im, dst, max_w=1100, quality=82)
        total_bytes += dst.stat().st_size
        manifest["edit_steps"].append(f"/media/edit-steps/step-{idx:02d}.jpg")

    out_path = DATA / "series_manifest.json"
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {sum(len(v) for v in manifest.values())} images ({total_bytes / 1024 / 1024:.2f} MB) -> {out_path}")


if __name__ == "__main__":
    main()
