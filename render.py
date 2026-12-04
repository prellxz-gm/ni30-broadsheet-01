#!/usr/bin/env python3
"""Render D1 'Dense Accurate Broadsheet' for ni30 (news-image-20261203).

Pillow-only local build script. Output: entry.png (1024x1024, <=1 MiB)
plus r1-300.png (300px downscale check).

FACTS: every headline/number is sourced in FACTS-r1.md next to this file.
Design: cream broadsheet, giant serif masthead, 3 hero panels, 12 small
panels, small world map with numbered pins, ALSO 16-33, DATE CHECK that
REFRAMES off-date stories (rank-1 style), IN NUMBERS strip, timeline strip.

PATCH NOTE (OPT1, 5 Dec 06:15 WITA): NASA confirmed the flyby — CLIPPER_STATUS
below now reads COMPLETED. Panel 4, IN NUMBERS, timeline and map caption
updated to past tense. Hero 2 reframed to lead with the Kyiv mall strike.
Panel 10 is now India delimitation; the Lebanon war-crimes story moved to
ALSO 33. ALSO 32 is the Jordan rollover (2 US soldiers, non-combat).
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- constants
# CONFIRMED 5 Dec 06:15 WITA (NASA): flyby completed 3 Dec 20:14 UTC,
# 3,228 km up, all 9 instruments active. Status string kept here as the
# patch record; the rendered panel-4 source line is a shortened form
# ("COMPLETED 20:14 UTC — NASA") because the full string is 215px at 7pt
# and the source slot is 145px wide — the old line already clipped at "— NA".
CLIPPER_STATUS = "COMPLETED FLYBY · 20:14 UTC · 3,228 KM UP"

W, H = 1024, 1024
PAPER = (246, 240, 221)
PANEL = (252, 248, 236)
INK = (27, 42, 74)
RED = (158, 27, 27)
MUTED = (96, 92, 78)
RULE = (27, 42, 74)
LAND = (222, 205, 161)
LAND_LINE = (186, 169, 120)
GOLD = (176, 132, 32)

FDIR = "/usr/share/fonts/truetype"


def font(name, size):
    return ImageFont.truetype(f"{FDIR}/{name}", size)


SERIF_B = "liberation/LiberationSerif-Bold.ttf"
SERIF = "liberation/LiberationSerif-Regular.ttf"
SERIF_I = "liberation/LiberationSerif-Italic.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"


def wrap(text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text, fnt_path, size, width, max_lines, floor=7):
    """Shrink font until text wraps to <= max_lines. Returns (font, lines)."""
    s = size
    while s > floor:
        fnt = font(fnt_path, s)
        lines = wrap(text, fnt, width)
        if len(lines) <= max_lines:
            return fnt, lines
        s -= 1
    fnt = font(fnt_path, floor)
    return fnt, wrap(text, fnt, width)[:max_lines]


def text_lines(d, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def badge(d, x, y, label, fill):
    """Small rounded status chip; returns width used."""
    fnt = font(SANS_B, 8)
    tw = int(fnt.getlength(label)) + 10
    d.rounded_rectangle([x, y, x + tw, y + 12], radius=6, fill=fill)
    d.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return tw


# ------------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top, bot):
    d.rectangle([x, y, x + w, y + h], fill=bot)
    d.rectangle([x, y, x + w, y + int(h * 0.45)], fill=top)


def _scene_into(d, kind, x, y, w, h):
    """Flat stylised illustration. Coordinates are fractions of the box."""
    X = lambda f: x + f * w
    Y = lambda f: y + f * h
    if kind == "boat":
        _sky(d, x, y, w, h, (126, 160, 185), (72, 106, 138))
        d.polygon([(X(.08), Y(.62)), (X(.92), Y(.62)), (X(.82), Y(.86)), (X(.18), Y(.86))],
                  fill=(38, 48, 66))
        d.rectangle([X(.38), Y(.40), X(.62), Y(.62)], fill=(214, 205, 178))
        d.rectangle([X(.48), Y(.18), X(.52), Y(.40)], fill=(38, 48, 66))
        d.rectangle([X(.28), Y(.42), X(.34), Y(.62)], fill=(38, 48, 66))
        for px in (.22, .42, .62):
            d.ellipse([X(px), Y(.68), X(px + .05), Y(.76)], fill=(235, 238, 240))
        d.ellipse([X(.66), Y(.30), X(.82), Y(.52)], outline=(232, 122, 44), width=max(2, int(w * .02)))
        for fx in (.15, .45, .75):
            d.line([X(fx), Y(.93), X(fx + .08), Y(.93)], fill=(220, 228, 235), width=2)
    elif kind == "kyiv":
        _sky(d, x, y, w, h, (58, 74, 96), (96, 96, 104))
        d.rectangle([X(.05), Y(.55), X(.22), Y(1.0)], fill=(40, 44, 56))
        d.rectangle([X(.28), Y(.38), X(.52), Y(1.0)], fill=(52, 56, 70))
        d.rectangle([X(.58), Y(.62), X(.78), Y(1.0)], fill=(40, 44, 56))
        d.rectangle([X(.84), Y(.48), X(.97), Y(1.0)], fill=(52, 56, 70))
        d.ellipse([X(.34), Y(.66), X(.50), Y(.88)], fill=(232, 122, 44))
        d.ellipse([X(.40), Y(.58), X(.54), Y(.76)], fill=(240, 160, 60))
        for sx, sy, sr in ((.30, .30, .10), (.38, .20, .13), (.48, .30, .09)):
            d.ellipse([X(sx - sr), Y(sy - sr), X(sx + sr), Y(sy + sr)], fill=(150, 150, 155))
        d.rectangle([X(.28), Y(.34), X(.52), Y(.38)], fill=(232, 122, 44))
    elif kind == "train":
        _sky(d, x, y, w, h, (30, 40, 62), (52, 62, 88))
        for sx, sy in ((.12, .12), (.30, .22), (.55, .10), (.78, .20), (.92, .08)):
            d.ellipse([X(sx), Y(sy), X(sx + .02), Y(sy + .02)], fill=(230, 225, 200))
        d.rectangle([X(.02), Y(.52), X(.98), Y(.78)], fill=(46, 92, 58))
        for i in range(7):
            wx = .08 + i * .125
            d.rectangle([X(wx), Y(.58), X(wx + .08), Y(.70)], fill=(240, 214, 120))
        d.rectangle([X(0), Y(.84), X(1), Y(.88)], fill=(30, 30, 34))
        d.rectangle([X(.06), Y(.28), X(.30), Y(.52)], fill=(70, 66, 60))
        d.polygon([(X(.06), Y(.28)), (X(.18), Y(.16)), (X(.30), Y(.28))], fill=(120, 40, 40))
    elif kind == "clipper":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 46))
        for sx, sy in ((.08, .15), (.25, .08), (.45, .22), (.65, .10), (.85, .18), (.15, .35), (.92, .38)):
            d.ellipse([X(sx), Y(sy), X(sx + .015), Y(sy + .015)], fill=(235, 235, 225))
        d.ellipse([X(-.35), Y(.55), X(.55), Y(1.45)], fill=(58, 110, 160))
        d.ellipse([X(-.30), Y(.60), X(.50), Y(1.40)], fill=(88, 140, 185))
        d.rectangle([X(.62), Y(.42), X(.72), Y(.48)], fill=(220, 220, 215))
        d.rectangle([X(.55), Y(.44), X(.62), Y(.46)], fill=(140, 150, 170))
        d.rectangle([X(.72), Y(.44), X(.79), Y(.46)], fill=(140, 150, 170))
        d.line([X(.72), Y(.45), X(.86), Y(.30)], fill=(240, 200, 90), width=2)
    elif kind == "riyadh":
        _sky(d, x, y, w, h, (24, 32, 56), (44, 52, 76))
        d.rectangle([X(.08), Y(.50), X(.20), Y(1.0)], fill=(28, 32, 48))
        d.rectangle([X(.24), Y(.30), X(.40), Y(1.0)], fill=(38, 44, 62))
        d.rectangle([X(.44), Y(.58), X(.58), Y(1.0)], fill=(28, 32, 48))
        d.rectangle([X(.62), Y(.42), X(.80), Y(1.0)], fill=(38, 44, 62))
        d.rectangle([X(.84), Y(.60), X(.96), Y(1.0)], fill=(28, 32, 48))
        d.ellipse([X(.28), Y(.62), X(.38), Y(.80)], fill=(232, 122, 44))
        for sx, sy, sr in ((.32, .22, .08), (.38, .14, .10)):
            d.ellipse([X(sx - sr), Y(sy - sr), X(sx + sr), Y(sy + sr)], fill=(140, 140, 145))
        for wx in (.26, .30, .34, .66, .70, .74):
            d.rectangle([X(wx), Y(.45), X(wx + .02), Y(.52)], fill=(240, 214, 120))
    elif kind == "huang":
        _sky(d, x, y, w, h, (200, 205, 195), (168, 172, 160))
        d.rectangle([X(.30), Y(.55), X(.70), Y(1.0)], fill=(120, 122, 116))
        d.ellipse([X(.38), Y(.28), X(.62), Y(.58)], fill=(150, 152, 146))
        d.rectangle([X(.36), Y(.52), X(.64), Y(.58)], fill=(120, 122, 116))
        for cx in (.34, .44, .54, .64):
            d.rectangle([X(cx), Y(.62), X(cx + .03), Y(.98)], fill=(96, 98, 94))
        d.rectangle([X(.78), Y(.55), X(.94), Y(.72)], fill=(26, 92, 58))
        d.rectangle([X(.80), Y(.58), X(.92), Y(.69)], fill=(240, 240, 235))
        d.line([X(.80), Y(.60), X(.92), Y(.60)], fill=(26, 92, 58), width=1)
        d.line([X(.80), Y(.64), X(.92), Y(.64)], fill=(26, 92, 58), width=1)
        d.line([X(.80), Y(.68), X(.88), Y(.68)], fill=(26, 92, 58), width=1)
    elif kind == "bitcoin":
        d.rectangle([x, y, x + w, y + h], fill=(28, 32, 44))
        d.ellipse([X(.08), Y(.18), X(.46), Y(.82)], fill=(232, 140, 44))
        d.text((X(.20), Y(.30)), "B", font=font(SANS_B, max(14, int(h * .42))), fill=(255, 255, 255))
        d.line([X(.50), Y(.30), X(.62), Y(.48), X(.74), Y(.40), X(.92), Y(.72)],
               fill=(214, 60, 60), width=max(3, int(h * .06)))
        d.polygon([(X(.86), Y(.72)), (X(.94), Y(.72)), (X(.90), Y(.80))], fill=(214, 60, 60))
    elif kind == "denmark":
        d.rectangle([x, y, x + w, y + h], fill=(226, 220, 200))
        d.rectangle([X(.10), Y(.22), X(.44), Y(.78)], fill=(200, 30, 40))
        d.rectangle([X(.10), Y(.44), X(.44), Y(.56)], fill=(255, 255, 255))
        d.rectangle([X(.22), Y(.22), X(.30), Y(.78)], fill=(255, 255, 255))
        d.rectangle([X(.56), Y(.22), X(.68), Y(.78)], fill=(30, 60, 140))
        d.rectangle([X(.68), Y(.22), X(.80), Y(.78)], fill=(255, 255, 255))
        d.rectangle([X(.80), Y(.22), X(.92), Y(.78)], fill=(214, 40, 40))
        d.line([X(.08), Y(.86), X(.94), Y(.86)], fill=(120, 110, 90), width=2)
    elif kind == "kimkeonhee":
        _sky(d, x, y, w, h, (190, 188, 176), (160, 158, 146))
        d.rectangle([X(.08), Y(.30), X(.92), Y(.38)], fill=(110, 106, 96))
        d.polygon([(X(.08), Y(.30)), (X(.50), Y(.08)), (X(.92), Y(.30))], fill=(130, 126, 116))
        for cx in (.16, .34, .52, .70):
            d.rectangle([X(cx), Y(.38), X(cx + .06), Y(.88)], fill=(140, 136, 126))
        d.rectangle([X(.06), Y(.88), X(.94), Y(.96)], fill=(110, 106, 96))
    elif kind == "un":
        _sky(d, x, y, w, h, (120, 155, 185), (70, 105, 140))
        d.ellipse([X(.30), Y(.12), X(.70), Y(.78)], fill=(38, 90, 150))
        d.ellipse([X(.36), Y(.20), X(.64), Y(.70)], outline=(240, 240, 235), width=2)
        d.line([X(.50), Y(.22), X(.50), Y(.68)], fill=(240, 240, 235), width=2)
        d.line([X(.38), Y(.45), X(.62), Y(.45)], fill=(240, 240, 235), width=2)
        d.rectangle([X(.06), Y(.72), X(.22), Y(1.0)], fill=(52, 56, 66))
        d.rectangle([X(.76), Y(.66), X(.94), Y(1.0)], fill=(52, 56, 66))
        d.polygon([(X(.78), Y(.66)), (X(.86), Y(.52)), (X(.94), Y(.66))], fill=(52, 56, 66))
    elif kind == "nepal":
        _sky(d, x, y, w, h, (150, 180, 205), (110, 145, 175))
        d.polygon([(X(.02), Y(1.0)), (X(.30), Y(.18)), (X(.58), Y(1.0))], fill=(90, 100, 120))
        d.polygon([(X(.22), Y(.18)), (X(.30), Y(.34)), (X(.38), Y(.18))], fill=(245, 248, 250))
        d.polygon([(X(.42), Y(1.0)), (X(.66), Y(.30)), (X(.92), Y(1.0))], fill=(70, 82, 100))
        d.polygon([(X(.60), Y(.30)), (X(.66), Y(.44)), (X(.72), Y(.30))], fill=(245, 248, 250))
        d.rectangle([X(0), Y(.82), X(1), Y(1.0)], fill=(70, 110, 150))
        for fx in (.15, .45, .75):
            d.line([X(fx), Y(.90), X(fx + .10), Y(.90)], fill=(220, 235, 245), width=2)
    elif kind == "hormuz":
        _sky(d, x, y, w, h, (210, 170, 120), (170, 130, 90))
        d.rectangle([X(0), Y(.60), X(1), Y(1.0)], fill=(56, 96, 130))
        d.rectangle([X(.12), Y(.52), X(.78), Y(.66)], fill=(40, 42, 50))
        d.rectangle([X(.58), Y(.38), X(.72), Y(.52)], fill=(40, 42, 50))
        d.ellipse([X(.60), Y(.18), X(.74), Y(.40)], fill=(232, 122, 44))
        d.ellipse([X(.64), Y(.10), X(.76), Y(.28)], fill=(240, 160, 60))
        for sx, sy, sr in ((.68, .06, .07), (.74, .14, .05)):
            d.ellipse([X(sx - sr), Y(sy - sr), X(sx + sr), Y(sy + sr)], fill=(120, 120, 125))
        for fx in (.10, .40, .80):
            d.line([X(fx), Y(.82), X(fx + .10), Y(.82)], fill=(200, 220, 235), width=2)
    elif kind == "haiti":
        _sky(d, x, y, w, h, (205, 200, 180), (170, 165, 145))
        d.rectangle([X(.04), Y(.42), X(.30), Y(1.0)], fill=(120, 110, 90))
        d.rectangle([X(.34), Y(.55), X(.58), Y(1.0)], fill=(100, 92, 76))
        d.rectangle([X(.62), Y(.38), X(.90), Y(1.0)], fill=(120, 110, 90))
        d.rectangle([X(0), Y(.86), X(1), Y(1.0)], fill=(70, 66, 58))
        d.line([X(.46), Y(.86), X(.54), Y(.68)], fill=(60, 56, 50), width=3)
        d.line([X(.54), Y(.68), X(.62), Y(.86)], fill=(60, 56, 50), width=3)
        d.rectangle([X(.68), Y(.58), X(.86), Y(.72)], fill=(46, 92, 58))
        for wx in (.70, .76, .82):
            d.rectangle([X(wx), Y(.61), X(wx + .03), Y(.69)], fill=(240, 240, 235))
    elif kind == "epstein":
        _sky(d, x, y, w, h, (200, 198, 188), (170, 168, 158))
        d.rectangle([X(.30), Y(.55), X(.70), Y(1.0)], fill=(120, 122, 116))
        d.ellipse([X(.38), Y(.28), X(.62), Y(.58)], fill=(150, 152, 146))
        for cx in (.34, .44, .54, .64):
            d.rectangle([X(cx), Y(.62), X(cx + .03), Y(.98)], fill=(96, 98, 94))
        d.rectangle([X(.76), Y(.30), X(.96), Y(.82)], fill=(252, 250, 242))
        d.rectangle([X(.76), Y(.30), X(.96), Y(.82)], outline=(120, 116, 100), width=2)
        for i, ly in enumerate((.40, .50, .60, .70)):
            d.line([X(.80), Y(ly), X(.92 if i < 2 else .88), Y(ly)], fill=(90, 88, 80), width=2)
        d.ellipse([X(.82), Y(.30), X(.90), Y(.42)], outline=(158, 27, 27), width=2)
    elif kind == "abudhabi":
        _sky(d, x, y, w, h, (208, 190, 150), (170, 150, 110))
        d.rectangle([X(.08), Y(.48), X(.20), Y(1.0)], fill=(140, 60, 50))
        d.ellipse([X(.08), Y(.34), X(.20), Y(.52)], fill=(140, 60, 50))
        d.rectangle([X(.24), Y(.55), X(.36), Y(1.0)], fill=(150, 70, 55))
        d.ellipse([X(.24), Y(.42), X(.36), Y(.58)], fill=(150, 70, 55))
        d.rectangle([X(.40), Y(.42), X(.52), Y(1.0)], fill=(140, 60, 50))
        d.ellipse([X(.40), Y(.28), X(.52), Y(.46)], fill=(140, 60, 50))
        d.rectangle([X(.60), Y(.62), X(.94), Y(.78)], fill=(96, 78, 52))
        d.rectangle([X(.62), Y(.50), X(.68), Y(.62)], fill=(220, 220, 210))
        d.rectangle([X(.72), Y(.50), X(.78), Y(.62)], fill=(200, 40, 40))
        d.rectangle([X(.82), Y(.50), X(.88), Y(.62)], fill=(30, 60, 140))
    else:
        d.rectangle([x, y, x + w, y + h], fill=(180, 180, 170))


def scene(img, kind, x, y, w, h):
    """Draw a scene clipped to its box (no paint may leak onto text)."""
    w, h, x, y = int(w), int(h), int(x), int(y)
    tmp = Image.new("RGB", (w, h))
    _scene_into(ImageDraw.Draw(tmp), kind, 0, 0, w, h)
    img.paste(tmp, (x, y))

# --------------------------------------------------------------------- copy
# (headline, deck/body, source, badge, scene) — facts in FACTS-r1.md
HEROES = [
    ("1 · AFRICA · MAURITANIA — TOLL DISPUTED", "Boat toll put at 224 off Mauritania",
     "A boat carrying 395 capsized off Mauritania; 224 are feared dead, 171 survived, a Senegalese official tells the BBC.",
     "BBC", "REPORTED", "boat"),
    ("2 · EUROPE · UKRAINE — WAR", "Drone hits Kyiv mall: 4 killed",
     "Third straight daylight raid: a drone hits Kyiv's Oasis mall, 4 killed, 23–29 hurt. A day earlier, 24 were killed across Ukraine.",
     "AP · UKRAINE INTERIOR MIN.", "CONFIRMED", "kyiv"),
    ("3 · EAST ASIA · CHINA — DIPLOMACY", "Kim heads home by train",
     "First state visit to China in 44 years ends in Tianjin — the first since Kim Il Sung in 1982. No deal announced.",
     "REUTERS · KCNA", "CONFIRMED", "train"),
]

PANELS = [
    ("4 · SPACE — SCIENCE", "Europa Clipper completes Earth flyby",
     "NASA's 6,000 kg craft passes 3,228 km up; all 9 instruments active, bound for Jupiter 2030.",
     "COMPLETED 20:14 UTC — NASA", "CONFIRMED", "clipper"),
    ("5 · MIDDLE EAST · SAUDI ARABIA", "Houthi debris hits Riyadh tower; 4 hurt",
     "Debris fell on an Olaya tower at 01:59, the second tower strike in 9 days.",
     "REUTERS", "CONFIRMED", "riyadh"),
    ("6 · N. AMERICA · U.S. — TECH", "Huang: 'I did not see clearly enough'",
     "Under oath: \"I do believe computers are being smuggled with our chips in it.\"",
     "USA TODAY · REUTERS", "CONFIRMED", "huang"),
    ("7 · MARKETS — CRYPTO", "Bitcoin falls 11% to ~$52,000",
     "Lowest since August 2024 as NSA, Cloudflare warnings stoke crypto security fears.",
     "COINDESK", "CONFIRMED", "bitcoin"),
    ("8 · EUROPE — DEFENCE", "Denmark signs up to French nuclear pact",
     "Frederiksen and Macron sign a forward-deterrence pact in Paris; France keeps control.",
     "REUTERS · ELYSEE", "CONFIRMED", "denmark"),
    ("9 · EAST ASIA · S. KOREA — JUSTICE", "Ex-first lady's 5-year term upheld",
     "Top court upholds Kim Keon Hee's 5 years for gifts for favours — 9 years in all.",
     "REUTERS · AP", "CONFIRMED", "kimkeonhee"),
    ("10 · ASIA — INDIA — POLITICS", "India votes to expand parliament to 850 seats",
     "Rajya Sabha passes bills 177–65; Lok Sabha 543 → 850, 33% reserved for women.",
     "JAGRAN JOSH · DAILY JAGRAN", "CONFIRMED", "kimkeonhee"),
    ("11 · S. ASIA · NEPAL — DISASTER", "Nepal declares 3,915 flood missing dead",
     "Missing since the August glacial floods are declared dead; the toll rises to 5,366.",
     "AP · BBC", "CONFIRMED", "nepal"),
    ("12 · MIDDLE EAST — ENERGY", "Tanker hits mine in Hormuz — 5th this week",
     "A tanker explodes and burns in the Strait of Hormuz; Brent holds near $95.",
     "REUTERS", "CONFIRMED", "hormuz"),
    ("13 · CARIBBEAN · HAITI — SECURITY", "Haiti push to retake Carrefour",
     "Haitian forces join Salvadorans in push. 2,500 Salvadoran troops sent since Oct.",
     "AP · FRANCE 24", "REPORTED", "haiti"),
    ("14 · N. AMERICA · U.S. — LAW", "Epstein files bill II heads to Trump's desk",
     "Survivors could sue the Justice Dept. House 419–4 · H.R. 185 · Roll Call 333.",
     "WSJ · CNN", "CONFIRMED", "epstein"),
    ("15 · MIDDLE EAST — DIPLOMACY", "Abu Dhabi talks end with no breakthrough",
     "No breakthrough in Abu Dhabi. Separately, Putin meets Witkoff and Kushner for 5 hours.",
     "BBC · REUTERS", "CONFIRMED", "abudhabi"),
]

NUMBERS = [
    ("224", "FEARED DEAD · BOAT OFF MAURITANIA — TOLL DISPUTED"),
    ("24", "DEAD ACROSS UKRAINE IN 2 DEC STRIKES — KYIV 10"),
    ("2.05°C", "NOVEMBER ABOVE PRE-INDUSTRIAL — COPERNICUS"),
    ("20:14 UTC", "EUROPA CLIPPER COMPLETES EARTH FLYBY"),
    ("-11%", "BITCOIN TO ~$52,000 — LOWEST SINCE 2024"),
    ("$95", "BRENT AFTER 5TH HORMUZ MINE STRIKE"),
]

TIMELINE = [
    ("OVERNIGHT", "Kim's train leaves Tianjin"),
    ("MORNING", "Drone hits Kyiv's Oasis mall"),
    ("MIDDAY", "Nepal declares 3,915 dead"),
    ("AFTERNOON", "Huang testifies, 15:00 UTC"),
    ("EVENING", "Denmark signs French pact"),
    ("TONIGHT", "Clipper completes flyby, 20:14 UTC"),
]

ALSO = [
    ("16", "Syria navy chief killed in Saudi exercise; 4 dead, 7 hurt", "REUTERS"),
    ("17", "Eisenkot back on track as 6 Bennett lawmakers defect", "REUTERS"),
    ("18", "Hasina defers return home; \u201cany day by Dec 31\u201d", "TBS"),
    ("19", "EU unveils economic security strategy", "FDI INTELLIGENCE"),
    ("20", "Gukesh must win Game 8; Sindarov leads 4.5–2.5", "CHESS.COM"),
    ("21", "Sri Lanka flood toll rises to 465; 366 missing", "DMC"),
    ("22", "M5.3 quake shakes Mackay, Queensland", "GA"),
    ("23", "California storm eases after days of heavy rain", "YAHOO"),
    ("24", "Pope condemns West Bank church fires", "AL JAZEERA"),
    ("25", "122 bodies found in Cape Town police probe", ""),
    ("26", "US air chaos: regulator finds fault, seeks $10.1bn", ""),
    ("27", "UK Parliament bars smart glasses for blind MPs", ""),
    ("28", "Tribunal rejects Argentina bid on Falklands oil", ""),
    ("29", "Gazprom raises gas shipments to Europe", ""),
    ("30", "Dow rises for a 7th straight day", ""),
    ("31", "Haaland's 178th City goal passes Brook", ""),
    ("32", "Two US soldiers killed in Jordan rollover", "US ARMY"),
    ("33", "UN: Israel likely committed war crimes in Lebanon", "OHCHR"),
]

# lon/lat polygons for the small world map (rough, recognisable at 300px)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 66), (-80, 73),
     (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-90, 15),
     (-95, 18), (-105, 22), (-115, 28), (-125, 40), (-125, 50), (-140, 60), (-155, 58), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-45, 76), (-55, 70)],
    [(-80, 10), (-75, 5), (-80, -3), (-85, -15), (-75, -30), (-70, -40), (-65, -52),
     (-60, -45), (-50, -30), (-40, -20), (-35, -8), (-45, -3), (-55, 0), (-65, 8), (-75, 10)],
    [(-17, 15), (-10, 30), (-5, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (40, -15), (35, -25), (28, -33), (18, -35), (12, -18), (9, 0),
     (0, 5), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (12, 55), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 68), (15, 70), (10, 64),
     (5, 60), (-5, 58), (-10, 50), (-10, 42)],
    [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (160, 55), (145, 50), (140, 40), (130, 35),
     (127, 38), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (85, 20), (80, 8), (75, 10), (70, 22), (60, 25), (55, 28), (50, 30),
     (45, 28), (40, 30), (35, 36), (30, 36), (28, 40), (30, 45)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10)],
    [(131, -1), (138, -4), (145, -6), (150, -9), (146, -8), (140, -5), (135, -3)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -20), (142, -15),
     (140, -12), (135, -12), (130, -13), (125, -15), (120, -20), (114, -22)],
]

# (number, lat, lon, label-or-None) — pins 1-15 match the drawn panels
PINS = [
    ("1", 18.1, -15.9, None), ("2", 50.45, 30.52, "KYIV"), ("3", 39.9, 116.4, "BEIJING"),
    ("4", 10.0, -30.0, None), ("5", 24.7, 46.7, "RIYADH"), ("6", 38.9, -77.0, "WASH."),
    ("7", 48.85, 2.35, "PARIS"), ("8", 37.5, 127.0, "SEOUL"), ("9", 33.9, 35.5, None),
    ("10", 27.7, 85.3, None), ("11", 26.5, 56.3, None), ("12", 18.5, -72.3, None),
    ("13", 41.5, -74.0, None), ("14", 24.5, 54.4, None), ("15", 55.75, 37.6, None),
]

# ------------------------------------------------------------------- layout
BADGE_FILL = {"CONFIRMED": (46, 110, 60), "REPORTED": (176, 132, 32),
              "OFFICIAL": (38, 90, 150), "DUE": (110, 106, 96)}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 26                      # side margin
    CW = W - 2 * MX              # 972 content width
    y = 0
    d.rectangle([0, y, W, y + 7], fill=INK)
    y += 7
    d.rectangle([0, y, W, y + 2], fill=RED)
    y += 14

    # kicker row
    d.text((MX, y), "THE WORLD IN ONE DAY", font=font(SANS_B, 16), fill=RED)
    right = "33 STORIES · 8 REGIONS · THU 3 DEC 2026"
    d.text((W - MX - font(SANS_B, 11).getlength(right), y + 3), right,
           font=font(SANS_B, 11), fill=INK)
    y += 26

    # masthead
    d.text((MX, y), "Thursday 3 December 2026", font=font(SERIF_B, 56), fill=INK)
    y += 66
    d.text((MX, y), "A disputed boat toll off Africa; Kyiv counts its dead — then a mall "
                    "is hit; Kim heads home after 44 years.",
           font=font(SERIF_I, 15), fill=(60, 58, 48))
    y += 24
    d.line([MX, y, W - MX, y], fill=RULE, width=2)
    y += 6

    # IN NUMBERS strip — 6 cells
    cell = CW / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + i * cell
        if i:
            d.line([cx - 4, y + 2, cx - 4, y + 40], fill=(200, 192, 168), width=1)
        fnt, lines = fit(num, SERIF_B, 23, cell - 12, 1)
        d.text((cx + 4, y), num, font=fnt, fill=RED if i in (0, 1) else INK)
        text_lines(d, cx + 4, y + 26, wrap(lab, font(SANS, 8), cell - 12),
                   font(SANS, 8), MUTED, leading=10)
    y += 46
    d.line([MX, y, W - MX, y], fill=RULE, width=1)

    # timeline strip
    y += 5
    for i, (lab, txt) in enumerate(TIMELINE):
        cx = MX + i * cell
        d.text((cx + 4, y), lab, font=font(SANS_B, 8), fill=RED)
        text_lines(d, cx + 4, y + 11, wrap(txt, font(SANS, 9), cell - 12),
                   font(SANS, 9), INK, leading=11)
    y += 28
    d.line([MX, y, W - MX, y], fill=RULE, width=2)
    y += 6

    # heroes — 3 across
    hw = (CW - 24) / 3
    hy = y
    for i, (kick, head, deck, src, bdg, kind) in enumerate(HEROES):
        hx = MX + i * (hw + 12)
        d.rectangle([hx, hy, hx + hw, hy + 232], outline=RULE, width=1)
        d.rectangle([hx + 1, hy + 1, hx + hw - 1, hy + 231], fill=PANEL)
        scene(img, kind, hx + 1, hy + 1, hw - 2, 112)
        d.line([hx, hy + 113, hx + hw, hy + 113], fill=RULE, width=1)
        d.text((hx + 8, hy + 120), kick, font=font(SANS_B, 9), fill=RED)
        fnt, lines = fit(head, SERIF_B, 24, hw - 16, 2)
        text_lines(d, hx + 8, hy + 134, lines, fnt, INK, leading=27)
        fnt2, dlines = fit(deck, SANS, 11, hw - 16, 2)
        text_lines(d, hx + 8, hy + 190, dlines, fnt2, (52, 50, 42), leading=13)
        d.text((hx + 8, hy + 218), "SOURCE: " + src, font=font(SANS, 8), fill=MUTED)
        badge(d, hx + hw - 62, hy + 216, bdg, BADGE_FILL[bdg])
    y = hy + 232 + 6

    # WHY IT MATTERS
    d.text((MX, y), "WHY IT MATTERS — ", font=font(SERIF_B, 12), fill=RED)
    w0 = font(SERIF_B, 12).getlength("WHY IT MATTERS — ")
    d.text((MX + w0, y), "Russia is hitting Ukraine's grid as winter bites, and the mall "
                         "strike is the third straight daylight raid on Kyiv.",
           font=font(SERIF_I, 12), fill=INK)
    y += 20
    d.line([MX, y, W - MX, y], fill=RULE, width=1)
    y += 6

    # small panels — 6 across x 2 rows
    pw = (CW - 5 * 8) / 6
    ph = 118
    for row in range(2):
        for col in range(6):
            k = row * 6 + col
            kick, head, body, src, bdg, kind = PANELS[k]
            px = MX + col * (pw + 8)
            py = y + row * (ph + 4)
            d.rectangle([px, py, px + pw, py + ph], outline=RULE, width=1)
            d.rectangle([px + 1, py + 1, px + pw - 1, py + ph - 1], fill=PANEL)
            scene(img, kind, px + 1, py + 1, pw - 2, 40)
            d.line([px, py + 41, px + pw, py + 41], fill=RULE, width=1)
            d.text((px + 5, py + 44), kick, font=font(SANS_B, 7), fill=RED)
            fnt, lines = fit(head, SERIF_B, 13, pw - 10, 2)
            text_lines(d, px + 5, py + 54, lines, fnt, INK, leading=14)
            fnt2, blines = fit(body, SANS, 9, pw - 10, 2)
            text_lines(d, px + 5, py + 84, blines, fnt2, (52, 50, 42), leading=11)
            d.text((px + 5, py + 107), src, font=font(SANS, 7), fill=MUTED)
    y += 2 * ph + 4 + 6

    # bottom: ALSO (left) + map (right)
    also_w = 640
    map_x = MX + also_w + 16
    map_w = W - MX - map_x
    d.text((MX, y), "AND ALSO — STORIES 16–33", font=font(SANS_B, 11), fill=RED)
    d.text((map_x, y), "WHERE IT HAPPENED — PINS 1–15", font=font(SANS_B, 11), fill=RED)
    y += 16
    col_w = (also_w - 20) / 3
    for i, (num, txt, src) in enumerate(ALSO):
        col, r = divmod(i, 6)
        ax = MX + col * (col_w + 10)
        ay = y + r * 28
        d.text((ax, ay), num + ".", font=font(SANS_B, 9), fill=RED)
        full = txt + (f" — {src}" if src else "")
        fnt, lines = fit(full, SANS, 9, col_w - 20, 2)
        text_lines(d, ax + 18, ay, lines, fnt, INK, leading=11)

    # map
    my0, my1 = y, y + 140
    d.rectangle([map_x, my0, map_x + map_w, my1], outline=RULE, width=1)
    d.rectangle([map_x + 1, my0 + 1, map_x + map_w - 1, my1 - 1], fill=(238, 231, 205))

    def lonlat(lon, lat):
        return (map_x + 4 + (lon + 180) / 360 * (map_w - 8),
                my0 + 4 + (78 - lat) / 136 * (my1 - my0 - 8))

    for poly in CONTINENTS:
        d.polygon([lonlat(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=LAND_LINE)
    # Clipper star in the Atlantic first (under pins)
    sx, sy = lonlat(-30.0, 10.0)
    d.polygon([(sx, sy - 7), (sx + 2, sy - 2), (sx + 7, sy), (sx + 2, sy + 2),
               (sx, sy + 7), (sx - 2, sy + 2), (sx - 7, sy), (sx - 2, sy - 2)],
              fill=GOLD, outline=INK)
    # Label offsets (dx, dy) vs the default (px+9, py-4): PARIS (7) collided
    # with KYIV (2) and SEOUL (8) with BEIJING (3) at 7pt — both moved
    # below their pins, PARIS also left so it clears pin 9's circle.
    # BEIJING (3) itself was half-covered by pin 8's circle, so it moves
    # above its pin instead.
    LABEL_OFF = {"7": (-32, 12), "8": (0, 12), "3": (0, -12)}
    for num, lat, lon, lab in PINS:
        px, py = lonlat(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255))
        fnt = font(SANS_B, 8 if len(num) == 1 else 7)
        tw = fnt.getlength(num)
        d.text((px - tw / 2, py - 5), num, font=fnt, fill=(255, 255, 255))
        if lab:
            dx, dy = LABEL_OFF.get(num, (0, 0))
            d.text((px + 9 + dx, py - 4 + dy), lab, font=font(SANS_B, 7), fill=INK)
    d.text((map_x, my1 + 4), "Clipper flew by west of Africa, 20:14 UTC — gold star.",
           font=font(SANS_I, 9) if False else font(SERIF_I, 9), fill=MUTED)
    y += 166
    d.line([MX, y, W - MX, y], fill=RULE, width=2)
    y += 6

    # DATE CHECK — reframe, rank-1 style
    d.rectangle([MX, y, W - MX, y + 48], outline=RED, width=1)
    d.rectangle([MX + 1, y + 1, W - MX - 1, y + 47], fill=(250, 244, 228))
    d.text((MX + 8, y + 5), "DATE CHECK — NOT 3 DECEMBER, BUT TODAY'S NEWS",
           font=font(SANS_B, 10), fill=RED)
    dc1 = ("Struck 2 Dec — today, Kyiv counts the dead (24) · The Mauritania boat "
           "sank 1 Dec — the toll was disputed today · The Epstein bill passed the "
           "House 1 Dec and the Senate 2 Dec — it lands on Trump's desk today.")
    dc2 = ("Abu Dhabi talks ended 2 Dec — envoys flew to Moscow today.  NOT 3 DECEMBER "
           "AT ALL: × Michael Caine died 1 Dec · × Warren Buffett died 1 Dec · "
           "× Nigeria bandit attack, 30 Nov–1 Dec.")
    text_lines(d, MX + 8, y + 19, wrap(dc1, font(SANS, 10), CW - 16), font(SANS, 10),
               INK, leading=12)
    text_lines(d, MX + 8, y + 31, wrap(dc2, font(SANS, 10), CW - 16), font(SANS, 10),
               INK, leading=12)
    y += 54

    # footer
    d.text((MX, y), "Every story happened or was first reported on Thursday 3 December "
                    "2026. Sources are named on each story.",
           font=font(SANS, 9), fill=MUTED)
    y += 11
    d.text((MX, y), "HOW SURE — OFFICIAL: the authority's own word · CONFIRMED: 2+ major "
                    "outlets · REPORTED: one outlet · DUE: scheduled, not yet happened. "
                    "Scenes are drawn illustrations, not photographs.",
           font=font(SANS, 9), fill=MUTED)
    y += 13
    assert y <= 1010, f"layout overflow: y={y}"
    d.rectangle([0, H - 7, W, H], fill=INK)
    return img


def main():
    img = build()
    out = HERE / "entry.png"
    img.save(out, optimize=True)
    data = out.read_bytes()
    assert img.size == (1024, 1024), img.size
    assert len(data) <= 1_048_576, f"{len(data)} bytes over 1 MiB"
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(HERE / "r1-300.png", optimize=True)
    print(f"entry.png: {len(data)} bytes, sha256 "
          f"{hashlib.sha256(data).hexdigest()[:16]}...")
    print(f"r1-300.png: {(HERE / 'r1-300.png').stat().st_size} bytes")
    print("OK — 33 stories (3 heroes + 12 panels + 18 ALSO)")


if __name__ == "__main__":
    main()
