from collections import defaultdict
import json
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import zipfile

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BUILD = ROOT / "build" / "atlas"
DELIV = ROOT / "deliverables"


def build_kml(city, cafes, out_path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    by_loop = defaultdict(list)
    for c in cafes:
        by_loop[c["loop"]].append(c)

    folders = []
    for loop_name, items in by_loop.items():
        pms = []
        for c in items:
            price = f"¥{c['price_jpy']:,}" if "price_jpy" in c else (f"฿{c['price_thb']}" if c.get("price_thb") else "Complimentary")
            extras = []
            if c.get("station"):
                extras.append(f"Station: {c['station']}")
            if c.get("cash_only"):
                extras.append("CASH ONLY")
            if c.get("reservation"):
                extras.append("RESERVATION REQUIRED")
            if c.get("work_friendly"):
                extras.append("Laptop friendly")
            desc_parts = [
                f"Neighborhood: {c['neighborhood']}",
                f"Order: {c['order']} ({price})",
                " · ".join(extras) if extras else "",
                c["verdict"],
                f"Google Maps: {c['maps_url']}",
            ]
            desc = "\n".join([p for p in desc_parts if p])
            addr = f"{c['name']}, {c['neighborhood']}, {city}"
            pms.append(
                f"   <Placemark>\n"
                f"    <name>{escape(c['name'])}</name>\n"
                f"    <address>{escape(addr)}</address>\n"
                f"    <description>{escape(desc)}</description>\n"
                f"   </Placemark>"
            )
        folders.append(
            f"  <Folder>\n"
            f"   <name>{escape(loop_name)}</name>\n"
            + "\n".join(pms)
            + "\n  </Folder>"
        )

    kml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<kml xmlns="http://www.opengis.net/kml/2.2">\n'
        ' <Document>\n'
        f'  <name>{escape(city)} Specialty Coffee Atlas ({len(cafes)} Cafes)</name>\n'
        + "\n".join(folders)
        + '\n </Document>\n</kml>\n'
    )
    ET.fromstring(kml)
    out_path.write_text(kml, encoding="utf-8")


def build_city_pdf(city, subtitle, cafes, out_path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=letter,
        leftMargin=0.6 * inch,
        rightMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
    )
    styles = getSampleStyleSheet()
    title_s = ParagraphStyle("T", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=19, textColor=colors.HexColor("#1C1917"), spaceAfter=4)
    sub_s = ParagraphStyle("S", parent=styles["Normal"], fontName="Helvetica", fontSize=9.8, textColor=colors.HexColor("#6B655E"), spaceAfter=14)
    h2_s = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12.5, textColor=colors.HexColor("#1C1917"), spaceBefore=12, spaceAfter=6)
    cell_s = ParagraphStyle("C", parent=styles["Normal"], fontName="Helvetica", fontSize=8.3, leading=11.5, textColor=colors.HexColor("#292524"))
    name_s = ParagraphStyle("N", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.8, leading=11.5, textColor=colors.HexColor("#1C1917"))

    story = [
        Paragraph(f"{city} Specialty Coffee Pocket Guide", title_s),
        Paragraph(subtitle, sub_s),
    ]

    by_loop = defaultdict(list)
    for c in cafes:
        by_loop[c["loop"]].append(c)

    for loop_name, items in by_loop.items():
        story.append(Paragraph(f"{loop_name} ({len(items)} stops)", h2_s))
        rows = [["Cafe & Area", "Order & Price", "Notes"]]
        for c in items:
            badge = " [TOP PICK]" if c.get("tier") == "top" else ""
            flags = []
            if c.get("cash_only"):
                flags.append("Cash only")
            if c.get("reservation"):
                flags.append("Reserve")
            if c.get("work_friendly"):
                flags.append("Laptop OK")
            meta = c["neighborhood"]
            if c.get("station"):
                meta += f" · {c['station']}"
            if flags:
                meta += " · " + ", ".join(flags)
            price = f"JPY {c['price_jpy']:,}" if "price_jpy" in c else (f"THB {c['price_thb']}" if c.get("price_thb") else "Included")
            rows.append([
                Paragraph(f"{escape(c['name'])}{badge}<br/><font color='#6B655E' size='7.5'>{escape(meta)}</font>", name_s),
                Paragraph(f"{escape(c['order'])}<br/><font color='#6B655E'>{escape(price)}</font>", cell_s),
                Paragraph(escape(c["verdict"]), cell_s),
            ])
        t = Table(rows, colWidths=[2.15 * inch, 1.55 * inch, 3.6 * inch], repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1C1917")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#FAF8F4")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 8.3),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#D6D3CD")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#FAF8F4"), colors.white]),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(t)
        story.append(Spacer(1, 8))

    story.append(Paragraph("Live interactive version & future city updates: https://travel.ejmercado.com", sub_s))
    doc.build(story)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    DELIV.mkdir(parents=True, exist_ok=True)

    tokyo = json.loads((DATA / "tokyo_cafes.json").read_text(encoding="utf-8"))
    bangkok = json.loads((DATA / "bangkok_cafes.json").read_text(encoding="utf-8"))

    t_kml = BUILD / "Tokyo-32-Cafes.kml"
    b_kml = BUILD / "Bangkok-27-Cafes.kml"
    t_pdf = BUILD / "Tokyo-32-Cafes-Pocket-Guide.pdf"
    b_pdf = BUILD / "Bangkok-27-Cafes-Pocket-Guide.pdf"
    instr = BUILD / "How-to-Import-Maps.txt"

    build_kml("Tokyo", tokyo, t_kml)
    build_kml("Bangkok", bangkok, b_kml)
    build_city_pdf(
        "Tokyo",
        "All 32 specialty cafes visited over 15 days (Aug-Sep 2026) · Grouped into walkable loops · Prices & hours change, verify before visiting",
        tokyo,
        t_pdf,
    )
    build_city_pdf(
        "Bangkok",
        "All 27 specialty cafes visited over 14 days (Sep-Oct 2026) · Grouped by district · Prices & hours change, verify before visiting",
        bangkok,
        b_pdf,
    )

    instr.write_text(
        "How to Import Your Cafe Maps\n"
        "============================\n\n"
        "1. Google My Maps (Desktop & Phone):\n"
        "   - Visit https://www.google.com/mymaps\n"
        "   - Click 'Create a New Map' -> 'Import'\n"
        "   - Upload Tokyo-32-Cafes.kml or Bangkok-27-Cafes.kml\n"
        "   - Open Google Maps on your phone -> You -> Maps to browse offline-ready pins.\n\n"
        "2. Organic Maps / Maps.me (Offline):\n"
        "   - AirDrop or download the .kml file to your phone and open with Organic Maps.\n\n"
        "3. Live Web Atlas & Saigon 2027 Update:\n"
        "   - https://travel.ejmercado.com/tokyo\n"
        "   - https://travel.ejmercado.com/bangkok\n",
        encoding="utf-8",
    )

    z_tokyo = DELIV / "Tokyo-32-Cafes-Pack-v1.zip"
    with zipfile.ZipFile(z_tokyo, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(t_pdf, t_pdf.name)
        zf.write(t_kml, t_kml.name)
        zf.write(DATA / "tokyo_cafes.json", "tokyo_cafes.json")
        zf.write(instr, instr.name)

    z_bangkok = DELIV / "Bangkok-27-Cafes-Pack-v1.zip"
    with zipfile.ZipFile(z_bangkok, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(b_pdf, b_pdf.name)
        zf.write(b_kml, b_kml.name)
        zf.write(DATA / "bangkok_cafes.json", "bangkok_cafes.json")
        zf.write(instr, instr.name)

    z_all = DELIV / "All-Asia-Cafe-Atlas-Pass-v1.zip"
    with zipfile.ZipFile(z_all, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(t_pdf, t_pdf.name)
        zf.write(t_kml, t_kml.name)
        zf.write(b_pdf, b_pdf.name)
        zf.write(b_kml, b_kml.name)
        zf.write(DATA / "japan_budget.csv", "15-Day-Japan-Real-Budget-Template.csv")
        zf.write(instr, instr.name)

    for z in (z_tokyo, z_bangkok, z_all):
        print("Wrote:", z, z.stat().st_size)


if __name__ == "__main__":
    main()
