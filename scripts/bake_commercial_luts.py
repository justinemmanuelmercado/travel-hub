from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build" / "luts"
DELIV = ROOT / "deliverables"
MEDIA = ROOT / "dist" / "media" / "luts"
SIZE = 33

M2020_709 = np.array([
    [1.6605, -0.5876, -0.0728],
    [-0.1246, 1.1329, -0.0083],
    [-0.0182, -0.1006, 1.1187],
], dtype=np.float64)
Y709 = np.array([0.2126, 0.7152, 0.0722], dtype=np.float64)


def rgb_to_xyz_matrix(rx, ry, gx, gy, bx, by, wx=0.3127, wy=0.3290):
    xr, yr, zr = rx / ry, 1.0, (1.0 - rx - ry) / ry
    xg, yg, zg = gx / gy, 1.0, (1.0 - gx - gy) / gy
    xb, yb, zb = bx / by, 1.0, (1.0 - bx - by) / by
    m = np.array([[xr, xg, xb], [yr, yg, yb], [zr, zg, zb]], dtype=np.float64)
    w_xyz = np.array([wx / wy, 1.0, (1.0 - wx - wy) / wy], dtype=np.float64)
    s = np.linalg.solve(m, w_xyz)
    return m * s[None, :]


M_DGAMUT_XYZ = rgb_to_xyz_matrix(0.71, 0.31, 0.21, 0.88, 0.09, -0.08)
M_REC2020_XYZ = rgb_to_xyz_matrix(0.708, 0.292, 0.170, 0.797, 0.131, 0.046)
M_DGAMUT_TO_REC2020 = np.linalg.inv(M_REC2020_XYZ) @ M_DGAMUT_XYZ
M_DGAMUT_TO_709 = M2020_709 @ M_DGAMUT_TO_REC2020


def nlog_to_linear(v):
    code = np.clip(v, 0.0, 1.0) * 1023.0
    lo = (code / 650.0) ** 3 - 0.0075
    hi = np.exp((code - 619.0) / 150.0)
    return np.maximum(np.where(code < 452.0, lo, hi), 0.0)


def dlog_to_linear(y):
    lo = (y - 0.0929) / 6.025
    hi = (np.power(10.0, (y - 0.584555) / 0.256663) - 0.0108) / 0.9892
    return np.maximum(np.where(y <= 0.14, lo, hi), 0.0)


def dlogm_to_linear(y):
    t = np.clip((y - 0.072) / (0.58 - 0.072), 0.0, 1.5)
    y_mapped = 0.0929 + 0.56 * np.power(t, 1.08) + 0.10 * np.power(np.maximum(t - 0.55, 0.0), 1.6)
    return dlog_to_linear(np.clip(y_mapped, 0.0, 1.0))


def srgb_to_linear(s):
    s = np.clip(s, 0.0, 1.0)
    lin = np.where(s <= 0.04045, s / 12.92, np.power((s + 0.055) / 1.055, 2.4))
    return lin / (1.0 - 0.45 * np.minimum(lin, 0.999))


def soft_gamut(rgb, t=0.82):
    lum = np.maximum(rgb @ Y709, 1e-6)[..., None]
    d = (lum - rgb) / lum
    over = np.maximum(d - t, 0.0)
    d2 = np.where(d > t, t + over / (1.0 + over / (1.0 - t + 1e-6)), d)
    return np.maximum(lum - d2 * lum, 0.0)


def filmic(x, pre=0.74, soften=1.0, black=0.025, white=0.97):
    x = np.maximum(x, 0.0) * pre
    y = (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14)
    c = np.clip(y, 0.0, 1.0) ** (1.0 / 2.4)
    c = 0.5 + (c - 0.5) * soften
    return black + (white - black) * np.clip(c, 0.0, 1.0)


def to_hsv(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = mx - mn + 1e-9
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6.0
    s = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    return h % 1.0, s, mx


def to_rgb(h, s, v):
    i = np.floor(h * 6).astype(int) % 6
    f = h * 6 - np.floor(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    return np.stack([
        np.choose(i, [v, q, p, p, t, v]),
        np.choose(i, [t, v, v, q, p, p]),
        np.choose(i, [p, p, t, v, v, q]),
    ], -1)


def band(h, c, w):
    d = np.abs(((h - c + 0.5) % 1.0) - 0.5)
    return np.clip(1.0 - d / w, 0.0, 1.0)


def hue_ops(rgb, ops):
    h, s, v = to_hsv(np.clip(rgb, 0.0, 1.0))
    h2, s2, v2 = h.copy(), s.copy(), v.copy()
    for c, w, dh, ks, kv, toward in ops:
        m = band(h, c, w)
        if toward is not None:
            h2 = h2 + (((toward - h2 + 0.5) % 1.0) - 0.5) * dh * m
        else:
            h2 = h2 + dh * m
        s2 = s2 * (1.0 + (ks - 1.0) * m)
        v2 = v2 * (1.0 + (kv - 1.0) * m)
    return to_rgb(h2 % 1.0, np.clip(s2, 0.0, 1.0), np.clip(v2, 0.0, 1.0))


def sat(rgb, k):
    lum = (rgb @ Y709)[..., None]
    return np.clip(lum + (rgb - lum) * k, 0.0, 1.0)


def split_tone(rgb, sh, hi, sp=0.42, hp=0.58):
    lum = (rgb @ Y709)[..., None]
    s = np.clip(1.0 - lum / sp, 0.0, 1.0) ** 1.5
    h = np.clip((lum - hp) / (1.0 - hp), 0.0, 1.0) ** 1.3
    return np.clip(rgb + s * np.array(sh) + h * np.array(hi), 0.0, 1.0)


def look_kissaten_warm(lin709):
    x = lin709 * np.array([1.03, 1.00, 0.94])
    d = filmic(x, pre=0.76, soften=1.02, black=0.028, white=0.955)
    d = hue_ops(d, [
        (0.30, 0.13, 0.35, 0.74, 0.98, 0.21),
        (0.08, 0.07, 0.15, 1.04, 1.00, 0.075),
        (0.60, 0.12, 0.20, 0.80, 0.98, 0.55),
    ])
    d = split_tone(d, (-0.018, 0.008, 0.022), (0.032, 0.016, -0.020))
    return sat(d, 0.92)


def look_shibuya_night(lin709):
    x = lin709 * np.array([0.96, 1.00, 1.07])
    d = filmic(x, pre=0.82, soften=1.08, black=0.018, white=0.965)
    d = hue_ops(d, [
        (0.58, 0.14, 0.28, 1.08, 0.96, 0.54),
        (0.02, 0.06, 0.10, 0.92, 0.98, 0.01),
        (0.11, 0.07, 0.18, 0.95, 1.02, 0.085),
        (0.32, 0.12, 0.30, 0.72, 0.96, 0.42),
    ])
    d = split_tone(d, (-0.022, 0.006, 0.034), (0.016, 0.010, -0.010))
    return sat(d, 0.93)


def look_rainy_alley(lin709):
    x = lin709 * np.array([0.97, 1.01, 1.03])
    d = filmic(x, pre=0.72, soften=0.96, black=0.032, white=0.945)
    d = hue_ops(d, [
        (0.30, 0.14, 0.32, 0.66, 0.96, 0.36),
        (0.58, 0.14, 0.22, 0.82, 0.97, 0.56),
        (0.08, 0.07, 0.15, 0.92, 1.00, 0.08),
    ])
    d = split_tone(d, (-0.015, 0.010, 0.024), (0.010, 0.012, 0.004))
    return sat(d, 0.84)


def look_morning_counter(lin709):
    x = lin709 * np.array([1.02, 1.00, 0.98])
    d = filmic(x, pre=0.82, soften=0.98, black=0.022, white=0.960)
    d = hue_ops(d, [
        (0.30, 0.12, 0.24, 0.82, 1.00, 0.26),
        (0.08, 0.07, 0.12, 0.96, 1.00, 0.075),
        (0.58, 0.12, 0.15, 0.86, 1.00, 0.56),
    ])
    d = split_tone(d, (-0.008, 0.004, 0.010), (0.014, 0.008, -0.006))
    return sat(d, 0.95)


def look_subtractive_cinema(lin709):
    y = np.maximum(lin709 @ Y709, 1e-5)
    lv = np.log2(y / 0.18)
    s = 1.0 / (1.0 + np.exp(-0.88 * (lv + 0.12)))
    lo = 1.0 / (1.0 + np.exp(-0.88 * (-6.5 + 0.12)))
    hi = 1.0 / (1.0 + np.exp(-0.88 * (5.2 + 0.12)))
    tone = np.clip((s - lo) / (hi - lo), 0.0, 1.0)
    tone = 0.006 + 0.982 * tone
    scale = (tone / np.maximum(y, 1e-5))[..., None]
    d = np.clip(lin709 * scale, 0.0, 1.35)
    roll = np.where(d > 0.78, 0.78 + 0.205 * np.tanh((d - 0.78) / 0.23), d)
    d = np.clip(roll, 0.0, 1.0)
    h, s_hsv, v = to_hsv(d)
    skin = band(h, 0.075, 0.065) * np.clip(s_hsv / 0.12, 0.0, 1.0)
    green = band(h, 0.30, 0.13)
    blue = band(h, 0.58, 0.12)
    red = band(h, 0.0, 0.055)
    h2 = h + (((0.18 - h + 0.5) % 1.0) - 0.5) * 0.40 * green
    h2 = h2 + (((0.53 - h2 + 0.5) % 1.0) - 0.5) * 0.25 * blue
    h2 = h2 + (((0.075 - h2 + 0.5) % 1.0) - 0.5) * 0.22 * skin
    s2 = s_hsv * (1.0 - 0.28 * green) * (1.0 - 0.12 * blue) * (1.0 - 0.06 * red) * (1.0 - 0.08 * skin)
    purity = s2 * np.clip(v, 0.0, 1.0)
    dens = 1.0 - 0.16 * purity * (1.0 - 0.65 * skin)
    v2 = np.clip(v * dens, 0.0, 1.0)
    out = to_rgb(h2 % 1.0, np.clip(s2, 0.0, 1.0), v2)
    lum = (out @ Y709)[..., None]
    sh_w = np.clip(1.0 - lum / 0.32, 0.0, 1.0) ** 1.6
    hi_w = np.clip((lum - 0.58) / 0.42, 0.0, 1.0) ** 1.4
    out = out + sh_w * np.array([-0.010, 0.005, 0.012]) * (1.0 - skin[..., None]) + hi_w * np.array([0.012, 0.006, -0.012])
    out = lum + (out - lum) * (0.94 + 0.06 * skin[..., None])
    return np.clip(out, 0.0, 1.0)


def look_quiet_mono(lin709):
    d = filmic(lin709, pre=0.78, soften=1.10, black=0.020, white=0.965)
    bw = (0.30 * d[..., 0] + 0.56 * d[..., 1] + 0.14 * d[..., 2])[..., None]
    out = np.repeat(bw, 3, axis=-1)
    return split_tone(out, (-0.004, 0.000, 0.006), (0.006, 0.004, -0.004))


LOOKS = [
    ("01_Kissaten_Warm", "Kissaten Warm", look_kissaten_warm, "room"),
    ("02_Shibuya_Night", "Shibuya Night", look_shibuya_night, "neon"),
    ("03_Rainy_Alley", "Rainy Alley", look_rainy_alley, "rain"),
    ("04_Morning_Counter", "Morning Counter", look_morning_counter, "sip"),
    ("05_Subtractive_Cinema", "Subtractive Cinema", look_subtractive_cinema, "room"),
    ("06_Quiet_Mono", "Quiet Mono", look_quiet_mono, "rain"),
]


def make_grid():
    g = np.linspace(0.0, 1.0, SIZE)
    b, gg, r = np.meshgrid(g, g, g, indexing="ij")
    return np.stack([r, gg, b], axis=-1)


def check_ramp(name, arr):
    lums = [float(arr[i, i, i] @ Y709) for i in range(arr.shape[0])]
    min_diff = float(np.diff(lums).min())
    assert min_diff >= -0.003, f"Non-monotonic ramp in {name}: {min_diff}"
    return min_diff


def write_cube(path, title, arr3d):
    path.parent.mkdir(parents=True, exist_ok=True)
    n = arr3d.shape[0]
    flat = np.clip(arr3d, 0.0, 1.0).reshape(-1, 3)
    lines = [
        f'TITLE "{title}"',
        f"LUT_3D_SIZE {n}",
        "DOMAIN_MIN 0 0 0",
        "DOMAIN_MAX 1 1 1",
    ]
    lines += [f"{r:.6f} {g:.6f} {b:.6f}" for r, g, b in flat]
    path.write_text("\n".join(lines) + "\n")


def sample_cube(lut, img):
    n = lut.shape[0]
    x = np.clip(img, 0.0, 1.0) * (n - 1)
    i0 = np.clip(np.floor(x).astype(int), 0, n - 2)
    f = x - i0
    r0, g0, b0 = i0[..., 0], i0[..., 1], i0[..., 2]
    fr, fg, fb = f[..., 0:1], f[..., 1:2], f[..., 2:3]

    def at(dr, dg, db):
        return lut[b0 + db, g0 + dg, r0 + dr]

    c00 = at(0, 0, 0) * (1.0 - fr) + at(1, 0, 0) * fr
    c10 = at(0, 1, 0) * (1.0 - fr) + at(1, 1, 0) * fr
    c01 = at(0, 0, 1) * (1.0 - fr) + at(1, 0, 1) * fr
    c11 = at(0, 1, 1) * (1.0 - fr) + at(1, 1, 1) * fr
    c0 = c00 * (1.0 - fg) + c10 * fg
    c1 = c01 * (1.0 - fg) + c11 * fg
    return np.clip(c0 * (1.0 - fb) + c1 * fb, 0.0, 1.0)


XMP_SPECS = {
    "01_Kissaten_Warm": {
        "name": "01 Kissaten Warm",
        "temp": "+6",
        "tint": "+3",
        "contrast": "+12",
        "highlights": "-32",
        "shadows": "+18",
        "whites": "-10",
        "blacks": "+14",
        "vibrance": "+4",
        "saturation": "-8",
        "sh_hue": "215",
        "sh_sat": "8",
        "hi_hue": "42",
        "hi_sat": "12",
        "grain": "14",
        "green_hue": "-24",
        "green_sat": "-26",
        "blue_sat": "-18",
        "gray": "False",
    },
    "02_Shibuya_Night": {
        "name": "02 Shibuya Night",
        "temp": "-10",
        "tint": "+4",
        "contrast": "+18",
        "highlights": "-40",
        "shadows": "+10",
        "whites": "-6",
        "blacks": "+6",
        "vibrance": "+6",
        "saturation": "-6",
        "sh_hue": "224",
        "sh_sat": "14",
        "hi_hue": "36",
        "hi_sat": "7",
        "grain": "16",
        "green_hue": "+16",
        "green_sat": "-28",
        "blue_sat": "+8",
        "gray": "False",
    },
    "03_Rainy_Alley": {
        "name": "03 Rainy Alley",
        "temp": "-4",
        "tint": "+2",
        "contrast": "+6",
        "highlights": "-26",
        "shadows": "+20",
        "whites": "-14",
        "blacks": "+16",
        "vibrance": "-4",
        "saturation": "-16",
        "sh_hue": "210",
        "sh_sat": "10",
        "hi_hue": "190",
        "hi_sat": "4",
        "grain": "18",
        "green_hue": "+10",
        "green_sat": "-34",
        "blue_sat": "-16",
        "gray": "False",
    },
    "04_Morning_Counter": {
        "name": "04 Morning Counter",
        "temp": "+3",
        "tint": "+1",
        "contrast": "+10",
        "highlights": "-24",
        "shadows": "+22",
        "whites": "+4",
        "blacks": "+8",
        "vibrance": "+6",
        "saturation": "-4",
        "sh_hue": "212",
        "sh_sat": "4",
        "hi_hue": "44",
        "hi_sat": "8",
        "grain": "10",
        "green_hue": "-14",
        "green_sat": "-18",
        "blue_sat": "-12",
        "gray": "False",
    },
    "05_Subtractive_Cinema": {
        "name": "05 Subtractive Cinema",
        "temp": "+2",
        "tint": "+2",
        "contrast": "+20",
        "highlights": "-36",
        "shadows": "+12",
        "whites": "-8",
        "blacks": "+4",
        "vibrance": "+8",
        "saturation": "-10",
        "sh_hue": "205",
        "sh_sat": "9",
        "hi_hue": "40",
        "hi_sat": "10",
        "grain": "12",
        "green_hue": "-28",
        "green_sat": "-30",
        "blue_sat": "-12",
        "gray": "False",
    },
    "06_Quiet_Mono": {
        "name": "06 Quiet Mono",
        "temp": "0",
        "tint": "0",
        "contrast": "+22",
        "highlights": "-28",
        "shadows": "+16",
        "whites": "+8",
        "blacks": "-8",
        "vibrance": "0",
        "saturation": "0",
        "sh_hue": "220",
        "sh_sat": "3",
        "hi_hue": "42",
        "hi_sat": "4",
        "grain": "20",
        "green_hue": "0",
        "green_sat": "0",
        "blue_sat": "0",
        "gray": "True",
    },
}


def write_xmp(path, slug, spec):
    path.parent.mkdir(parents=True, exist_ok=True)
    xml = f'''<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 7.0-c000">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about=""
    xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
    crs:PresetType="Normal"
    crs:Cluster=""
    crs:UUID="ACF-{slug}-V1"
    crs:SupportsAmount2="True"
    crs:SupportsAmount="True"
    crs:SupportsColor="True"
    crs:SupportsMonochrome="True"
    crs:SupportsHighDynamicRange="True"
    crs:SupportsNormalDynamicRange="True"
    crs:SupportsSceneReferred="True"
    crs:SupportsOutputReferred="True"
    crs:Version="16.0"
    crs:ProcessVersion="15.4"
    crs:ConvertToGrayscale="{spec["gray"]}"
    crs:IncrementalTemperature="{spec["temp"]}"
    crs:IncrementalTint="{spec["tint"]}"
    crs:Contrast2012="{spec["contrast"]}"
    crs:Highlights2012="{spec["highlights"]}"
    crs:Shadows2012="{spec["shadows"]}"
    crs:Whites2012="{spec["whites"]}"
    crs:Blacks2012="{spec["blacks"]}"
    crs:Clarity2012="-4"
    crs:Dehaze="+4"
    crs:Vibrance="{spec["vibrance"]}"
    crs:Saturation="{spec["saturation"]}"
    crs:HueAdjustmentGreen="{spec["green_hue"]}"
    crs:SaturationAdjustmentGreen="{spec["green_sat"]}"
    crs:SaturationAdjustmentBlue="{spec["blue_sat"]}"
    crs:SplitToningShadowHue="{spec["sh_hue"]}"
    crs:SplitToningShadowSaturation="{spec["sh_sat"]}"
    crs:SplitToningHighlightHue="{spec["hi_hue"]}"
    crs:SplitToningHighlightSaturation="{spec["hi_sat"]}"
    crs:GrainAmount="{spec["grain"]}"
    crs:GrainSize="25"
    crs:GrainFrequency="45"
    crs:ToneCurveName2012="Custom"
    crs:HasSettings="True">
   <crs:Name>
    <rdf:Alt>
     <rdf:li xml:lang="x-default">{spec["name"]}</rdf:li>
    </rdf:Alt>
   </crs:Name>
   <crs:Group>
    <rdf:Alt>
     <rdf:li xml:lang="x-default">Asia Cafe Film</rdf:li>
    </rdf:Alt>
   </crs:Group>
   <crs:ToneCurvePV2012>
    <rdf:Seq>
     <rdf:li>0, 10</rdf:li>
     <rdf:li>64, 58</rdf:li>
     <rdf:li>128, 128</rdf:li>
     <rdf:li>192, 196</rdf:li>
     <rdf:li>255, 246</rdf:li>
    </rdf:Seq>
   </crs:ToneCurvePV2012>
  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
'''
    ET.fromstring(xml)
    path.write_text(xml, encoding="utf-8")


def build_install_pdf(pdf_path):
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
    )
    styles = getSampleStyleSheet()
    title_s = ParagraphStyle("T", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=20, textColor=colors.HexColor("#1C1917"), spaceAfter=6)
    sub_s = ParagraphStyle("S", parent=styles["Normal"], fontName="Helvetica", fontSize=10.5, textColor=colors.HexColor("#6B655E"), spaceAfter=16)
    h2_s = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=13, textColor=colors.HexColor("#1C1917"), spaceBefore=14, spaceAfter=6)
    body_s = ParagraphStyle("B", parent=styles["Normal"], fontName="Helvetica", fontSize=9.8, leading=14.5, textColor=colors.HexColor("#292524"), spaceAfter=6)

    story = [
        Paragraph("Asia Café Film — LUT & Photo Preset Pack", title_s),
        Paragraph("18 Video LUTs (.cube, 33x33x33) + 6 Lightroom Presets (.xmp) · Built for Tokyo, Bangkok & everyday travel", sub_s),
        Paragraph("1. What Is Included", h2_s),
        Paragraph("Every one of the 6 looks (Kissaten Warm, Shibuya Night, Rainy Alley, Morning Counter, Subtractive Cinema, Quiet Mono) is provided in three camera-matched video pipelines plus Lightroom photo presets:", body_s),
    ]

    t = Table(
        [
            ["Folder", "Camera / Profile", "Recommended Use"],
            ["Video_LUTs/Nikon_N-Log", "Nikon Z50 II, Z6III, Z8, Zf, Z9 (10-bit N-Log)", "Apply directly at 100% on N-Log clips."],
            ["Video_LUTs/DJI_D-Log_M", "DJI Osmo Pocket 3 / 4 Pro, Action, Air (D-Log M)", "Apply directly at 100% on D-Log M clips."],
            ["Video_LUTs/Rec709_Standard", "iPhone, Sony/Fuji/Canon Standard Rec.709", "Apply at 55% to 85% intensity for best balance."],
            ["Photo_Presets/Lightroom_XMP", "Lightroom Classic, Lightroom CC & Mobile", "Import .xmp directly; tweak Exposure & WB first."],
        ],
        colWidths=[1.95 * inch, 2.55 * inch, 2.5 * inch],
    )
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1C1917")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#FAF8F4")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.6),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D6D3CD")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#FAF8F4"), colors.white]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)

    story += [
        Paragraph("2. Video LUT Installation", h2_s),
        Paragraph("<b>Final Cut Pro:</b> Add the Custom LUT effect to your clip, click the LUT dropdown, choose Choose Custom LUT, and select the folder matching your camera.", body_s),
        Paragraph("<b>DaVinci Resolve:</b> Open Project Settings > Color Management > Open LUT Folder. Copy the camera folder inside, click Update Lists, and apply on the final node.", body_s),
        Paragraph("<b>Premiere Pro:</b> Open Lumetri Color > Creative > Look > Browse, and select any .cube file. Adjust Intensity to taste.", body_s),
        Paragraph("3. Lightroom Desktop & Mobile Installation", h2_s),
        Paragraph("<b>Lightroom Classic / CC:</b> Go to Develop > Presets > '+' > Import Presets, and select all 6 .xmp files inside Photo_Presets/Lightroom_XMP/.", body_s),
        Paragraph("<b>Lightroom Mobile (iOS / Android):</b> Open any photo > Presets > three-dots menu > Import Presets > select the .xmp files directly from Files or Downloads.", body_s),
        Paragraph("4. Exposure & White Balance Tips", h2_s),
        Paragraph("Always balance Exposure and White Balance BEFORE the LUT node (or right after applying a Lightroom preset). For Nikon N-Log and DJI D-Log M, expose slightly bright (+0.3 to +0.7 EV) in dim interiors to keep shadows clean.", body_s),
        Paragraph("Support & Updates: https://travel.ejmercado.com/luts", sub_s),
    ]
    doc.build(story)


def save_jpg(arr, path, max_w=1400):
    path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.fromarray((np.clip(arr, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8))
    if im.width > max_w:
        im = im.resize((max_w, int(round(im.height * max_w / im.width))), Image.LANCZOS)
    im.save(path, format="JPEG", quality=86, optimize=True)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    DELIV.mkdir(parents=True, exist_ok=True)
    MEDIA.mkdir(parents=True, exist_ok=True)

    pts = make_grid()
    lin_nlog = soft_gamut(nlog_to_linear(pts) @ M2020_709.T)
    lin_dlogm = soft_gamut(dlogm_to_linear(pts) @ M_DGAMUT_TO_709.T)
    lin_709 = soft_gamut(srgb_to_linear(pts))

    baked_nlog = {}
    baked_dlogm = {}

    for slug, title, fn, _ in LOOKS:
        arr_n = fn(lin_nlog)
        arr_d = fn(lin_dlogm)
        arr_7_raw = fn(lin_709)
        arr_7 = np.clip(0.30 * pts + 0.70 * arr_7_raw, 0.0, 1.0)

        m_n = check_ramp(f"{slug}_NLog", arr_n)
        m_d = check_ramp(f"{slug}_DLogM", arr_d)
        m_7 = check_ramp(f"{slug}_Rec709", arr_7)

        write_cube(BUILD / "Video_LUTs" / "Nikon_N-Log" / f"{slug}_NLog.cube", f"{title} (Nikon N-Log)", arr_n)
        write_cube(BUILD / "Video_LUTs" / "DJI_D-Log_M" / f"{slug}_DLogM.cube", f"{title} (DJI D-Log M)", arr_d)
        write_cube(BUILD / "Video_LUTs" / "Rec709_Standard" / f"{slug}_Rec709.cube", f"{title} (Rec.709)", arr_7)
        write_xmp(BUILD / "Photo_Presets" / "Lightroom_XMP" / f"{slug}.xmp", slug, XMP_SPECS[slug])

        baked_nlog[slug] = arr_n
        baked_dlogm[slug] = arr_d
        print(f"OK {slug}: NLog={m_n:+.4f} DLogM={m_d:+.4f} Rec709={m_7:+.4f}")

    pdf_path = BUILD / "Install_and_Exposure_Guide.pdf"
    build_install_pdf(pdf_path)

    lic_path = BUILD / "LICENSE.txt"
    lic_path.write_text(
        "Asia Cafe Film — Personal & Commercial Creator License\n\n"
        "You may use these LUTs and Lightroom presets on unlimited personal and commercial video/photo projects.\n"
        "You may not resell, redistribute, or repackage the .cube or .xmp files themselves.\n",
        encoding="utf-8",
    )

    full_zip = DELIV / "Asia-Cafe-Film-Pack-v1.zip"
    with zipfile.ZipFile(full_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(BUILD.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(BUILD))

    sample_zip = DELIV / "Kissaten-Warm-Free-Sample.zip"
    with zipfile.ZipFile(sample_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(BUILD / "Video_LUTs" / "Rec709_Standard" / "01_Kissaten_Warm_Rec709.cube", "01_Kissaten_Warm_Rec709.cube")
        zf.write(BUILD / "Video_LUTs" / "Nikon_N-Log" / "01_Kissaten_Warm_NLog.cube", "01_Kissaten_Warm_NLog.cube")
        zf.write(BUILD / "Video_LUTs" / "DJI_D-Log_M" / "01_Kissaten_Warm_DLogM.cube", "01_Kissaten_Warm_DLogM.cube")
        zf.write(BUILD / "Photo_Presets" / "Lightroom_XMP" / "01_Kissaten_Warm.xmp", "01_Kissaten_Warm.xmp")
        zf.write(pdf_path, "Install_and_Exposure_Guide.pdf")
        zf.write(lic_path, "LICENSE.txt")

    frame_dir = Path("/Users/justinemmanuelmercado/Projects/youtube-workbench/data/color-grade-looks-2026-11-17/frames")
    frames_cache = {}
    for slug, _, _, frame_key in LOOKS:
        if frame_key not in frames_cache:
            im = Image.open(frame_dir / f"{frame_key}_log.png").convert("RGB")
            frames_cache[frame_key] = np.asarray(im, dtype=np.float64) / 255.0
        raw_log = frames_cache[frame_key]
        neutral = filmic(soft_gamut(nlog_to_linear(raw_log) @ M2020_709.T), pre=0.78, soften=0.98, black=0.02, white=0.98)
        graded = sample_cube(baked_nlog[slug], raw_log)
        save_jpg(neutral, MEDIA / f"{slug}_before.jpg")
        save_jpg(graded, MEDIA / f"{slug}_after.jpg")

    p4p_src = Path("/Users/justinemmanuelmercado/Projects/ai-pages/pages/pocket4p-baguio-spektrafilm-test-assets/s04-interior-log.jpg")
    if p4p_src.exists():
        p4p_arr = np.asarray(Image.open(p4p_src).convert("RGB"), dtype=np.float64) / 255.0
        p4p_neutral = filmic(soft_gamut(dlogm_to_linear(p4p_arr) @ M_DGAMUT_TO_709.T), pre=0.78, soften=0.98, black=0.02, white=0.98)
        p4p_graded = sample_cube(baked_dlogm["01_Kissaten_Warm"], p4p_arr)
        save_jpg(p4p_neutral, MEDIA / "pocket4p_before.jpg")
        save_jpg(p4p_graded, MEDIA / "pocket4p_after.jpg")

    print("Wrote:", full_zip, full_zip.stat().st_size)
    print("Wrote:", sample_zip, sample_zip.stat().st_size)


if __name__ == "__main__":
    main()
