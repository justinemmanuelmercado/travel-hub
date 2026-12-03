from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import qrcode

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "deliverables" / "qr-overlays"
FONT_REG = "/System/Library/Fonts/HelveticaNeue.ttc"

ITEMS = [
    ("qr-tokyo", "https://travel.ejmercado.com/tokyo", "32 TOKYO CAFÉS + MAP", "travel.ejmercado.com/tokyo"),
    ("qr-japan-cost", "https://travel.ejmercado.com/japan-cost", "EXACT STAYS, ESIM & BUDGET", "travel.ejmercado.com/japan-cost"),
    ("qr-luts", "https://travel.ejmercado.com/luts", "FILM LUTS & PRESETS", "travel.ejmercado.com/luts"),
    ("qr-gear", "https://travel.ejmercado.com/gear", "CAMERA & PACKING KIT", "travel.ejmercado.com/gear"),
]


def load_font(size, bold=False):
    try:
        return ImageFont.truetype(FONT_REG, size, index=1 if bold else 0)
    except Exception:
        return ImageFont.load_default()


def make_qr(url, px):
    qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    im = qr.make_image(fill_color="#1C1917", back_color="#FAF8F4").convert("RGBA")
    return im.resize((px, px), Image.NEAREST)


def build_badge(slug, url, headline, subline):
    card_w, card_h = 560, 176
    card = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([(0, 0), (card_w - 1, card_h - 1)], radius=20, fill=(250, 248, 244, 242), outline=(28, 25, 23, 35), width=2)

    qr_img = make_qr(url, 136)
    card.paste(qr_img, (20, 20), qr_img)

    f_kicker = load_font(15, bold=True)
    f_head = load_font(20, bold=True)
    f_sub = load_font(17, bold=False)

    x_text = 176
    d.text((x_text, 34), "SCAN ON PHONE", fill=(138, 127, 115, 255), font=f_kicker)
    d.text((x_text, 64), headline, fill=(28, 25, 23, 255), font=f_head)
    d.text((x_text, 102), subline, fill=(92, 83, 74, 255), font=f_sub)

    card.save(OUT / f"{slug}-card.png", format="PNG")

    frame = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    frame.paste(card, (1920 - card_w - 96, 1080 - card_h - 96), card)
    frame.save(OUT / f"{slug}-1080p.png", format="PNG")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, url, headline, subline in ITEMS:
        build_badge(slug, url, headline, subline)
        print("Wrote:", slug)


if __name__ == "__main__":
    main()
