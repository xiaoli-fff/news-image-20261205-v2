#!/usr/bin/env python3
"""Render the front page for Saturday 5 December 2026.

Reads nothing, reaches no network, reads no clock: every story, time and
pin is hardcoded below. Output is a deterministic 1024x1024 PNG.
Run: python3 draw_frontpage.py  -> writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (255, 255, 255)
INK = (26, 26, 26)
GREY = (107, 114, 128)
FAINT = (156, 163, 175)
RULE = (210, 214, 219)
RED = (176, 30, 36)
DARKRED = (140, 20, 26)
CREAM = (253, 240, 213)
MAPLAND = (223, 227, 230)
MAPLINE = (154, 163, 168)
GREEN = (21, 128, 61)
AMBER = (180, 83, 9)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_SPEC = font("DejaVuSans.ttf", 12)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans-Bold.ttf", 26)
F_DECK = font("DejaVuSans.ttf", 13)
F_CHIP = font("DejaVuSans-Bold.ttf", 10)
F_SECT = font("DejaVuSans-Bold.ttf", 13)
F_KEY = font("DejaVuSans.ttf", 11)
F_TICK_T = font("DejaVuSans-Bold.ttf", 10)
F_TICK_L = font("DejaVuSans.ttf", 9)
F_CELL_T = font("DejaVuSans-Bold.ttf", 10)
F_CELL_R = font("DejaVuSans.ttf", 9)
F_CELL_H = font("DejaVuSans-Bold.ttf", 10)
F_PIC = font("DejaVuSans-Bold.ttf", 7)
F_CHESS = font("DejaVuSans.ttf", 9)
F_CHESS_H = font("DejaVuSans-Bold.ttf", 12)
F_CHESS_B = font("DejaVuSans.ttf", 12)
F_CHESS_S = font("DejaVuSans-Bold.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 10)
F_FOOT_S = font("DejaVuSans.ttf", 9)

# ---------------------------------------------------------------- stories
# (region, utc_time, trust, headline)
# trust: 2 = confirmed by 2+ wires, 1 = one source, 0 = unconfirmed claim
REGIONS = [
    "Middle East", "Europe", "Asia", "India", "USA",
    "Latin America", "Africa", "Oceania", "Tech", "Sport",
]
REGION_SHORT = {
    "Middle East": "ME", "Europe": "EU", "Asia": "AS", "India": "IN",
    "USA": "US", "Latin America": "LA", "Africa": "AF", "Oceania": "OC",
    "Tech": "TE", "Sport": "SP",
}
REGION_COLOR = {
    "Middle East": (180, 83, 9), "Europe": (29, 78, 216),
    "Asia": (185, 28, 28), "India": (21, 128, 61),
    "USA": (15, 118, 110), "Latin America": (124, 58, 237),
    "Africa": (161, 98, 7), "Oceania": (3, 105, 161),
    "Tech": (190, 24, 93), "Sport": (68, 64, 60),
}

STORIES = [
    # Middle East
    ("Middle East", "07:07", 1, "Tanker ablaze off Fujairah"),
    ("Middle East", "08:00", 1, "Israel shells S. Syria again"),
    ("Middle East", "10:33", 2, "Storm floods 12 Gaza camps"),
    ("Middle East", "13:00", 1, "Iran signals openness to talks"),
    # Europe
    ("Europe", "01:15", 2, "Russian strikes kill 4; Kyiv hit"),
    ("Europe", "02:51", 1, "OSCE talks end in stalemate"),
    ("Europe", "03:00", 1, "Blast kills 5 at Sarov nuclear site"),
    ("Europe", "05:28", 1, "UK, France denounce fake transcript"),
    # Asia
    ("Asia", "00:05", 2, "Kim ends first China visit in 44 years"),
    ("Asia", "05:40", 1, "Joshua Wong appeals 10-year term"),
    ("Asia", "06:00", 1, "China water-cannons Philippine ship"),
    ("Asia", "10:21", 2, "Tunnel fire kills 26 in China"),
    # India
    ("India", "05:03", 2, "Cheetah births 4 cubs at Kuno"),
    ("India", "11:00", 2, "Narang takes over as IOA president"),
    ("India", "13:00", 1, "Winter Session set from Dec 21"),
    ("India", "15:00", 1, "Ladakh council polls draw 71.85%"),
    # USA
    ("USA", "12:00", 1, "US probes friendly fire in F-16 loss"),
    ("USA", "15:00", 1, "Senate Dems move to curb Iran war"),
    ("USA", "16:30", 1, "Trump seeks $1.5tn defence budget"),
    ("USA", "19:17", 2, "Fort Hood shooter executed by squad"),
    # Latin America
    ("Latin America", "00:09", 1, "Lula warns Mercosur over solo deals"),
    ("Latin America", "13:00", 1, "Brazil court reviews coup law"),
    ("Latin America", "14:00", 1, "Milei takes Mercosur presidency"),
    ("Latin America", "16:00", 1, "Gonzalez joins Coromoto pilgrimage"),
    # Africa
    ("Africa", "08:00", 2, "Gambia votes; Barrow seeks 3rd term"),
    ("Africa", "10:00", 1, "CAF vote: Hakimi won by 307 pts"),
    ("Africa", "12:00", 1, "Boat sinks off Tunisia; 23 dead"),
    ("Africa", "14:00", 1, "Sudan rows over Nyala drone hit"),
    # Oceania
    ("Oceania", "03:00", 0, "Virgin crew action may start today"),
    ("Oceania", "04:37", 2, "NZ recount confirms Labour win"),
    ("Oceania", "06:00", 1, "Sydney cools after 39C heatwave"),
    ("Oceania", "09:19", 1, "IOM expands early warning in Pacific"),
    # Tech
    ("Tech", "10:00", 1, "Huang 'can't recall' 200 times"),
    ("Tech", "14:00", 1, "StanChart cuts bitcoin target to $60k"),
    ("Tech", "17:00", 1, "Kiyosaki: greatest crash has begun"),
    ("Tech", "13:05", 2, "Bitcoin crashes to $41,399 low"),
    # Sport
    ("Sport", "00:37", 2, "Gukesh draws Game 9; Sindarov leads"),
    ("Sport", "14:20", 2, "Chelsea thrash Liverpool 3-0"),
    ("Sport", "18:30", 2, "Man Utd end winless run, 3-1"),
    ("Sport", "21:50", 2, "Brentford hold Man City 1-1"),
]

# (utc_time, short_label) — ten beats across the full day
TIMELINE = [
    ("00:09", "Lula warns"),
    ("01:15", "Kyiv hit"),
    ("04:37", "NZ recount"),
    ("08:00", "Gambia votes"),
    ("10:21", "Tunnel fire"),
    ("13:05", "Bitcoin $41,399"),
    ("14:20", "Chelsea 3-0"),
    ("16:30", "Trump budget"),
    ("19:17", "Fort Hood"),
    ("21:50", "Brentford 1-1"),
]

# (number, lon, lat, place, what happened)
PINS = [
    (1, 116.4, 39.9, "Beijing", "Kim ends China visit"),
    (2, 30.5, 50.5, "Kyiv", "strikes kill 4"),
    (3, 56.3, 25.1, "Fujairah", "tanker ablaze"),
    (4, 77.2, 28.6, "New Delhi", "Narang takes IOA"),
    (5, -97.8, 31.1, "Fort Hood", "shooter executed"),
    (6, -56.2, -34.9, "Montevideo", "Mercosur row"),
    (7, -16.6, 13.5, "Banjul", "Gambia votes"),
    (8, 175.6, -41.2, "Wairarapa", "Labour recount win"),
    (9, 6.1, 46.2, "Geneva", "chess Game 9 drawn"),
    (10, 114.2, 22.3, "Hong Kong", "Wong appeals term"),
]

TRUST_MARK = {2: "\u25cf", 1: "\u25d0", 0: "\u25cb"}
TRUST_COLOR = {2: GREEN, 1: AMBER, 0: GREY}

LEAD_HEAD = ["Kim ends China visit, Kyiv hit,", "bitcoin below $50,000"]
LEAD_DECK = (
    "North Korea's leader wraps up his first state visit to China in 44 years "
    "after talks with Xi Jinping. Russian strikes kill four overnight as Kyiv "
    "is hit and the Kaniv dam is targeted. Bitcoin crashes to $41,399 after "
    "an NSA post-quantum warning."
)
LEAD_CHIPS = ["FIRST STATE VISIT IN 44 YEARS", "MET XI IN BEIJING",
              "TOURED TIANJIN PORT"]

CHESS_CAPTION = [
    "Game 9: Gukesh goes all-in with the Modern Defence (1...g6);",
    "Sindarov misses the win in time trouble \u2014 draw in 41 moves.",
]
CHESS_SCORE = "Sindarov leads 5.5\u20133.5 \u00b7 Game 10 follows after Saturday's rest day"


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(d):
    d.text((24, 12), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=INK)
    d.text((1000, 16), "SATURDAY, 5 DECEMBER 2026", font=F_DATE,
           fill=RED, anchor="ra")
    d.text((24, 54),
           "40 stories \u00b7 10 regions \u00b7 2 illustrations \u00b7 All times UTC",
           font=F_SPEC, fill=GREY)
    d.line([(24, 70), (1000, 70)], fill=RULE, width=1)


def draw_lead(d):
    # red tag
    d.rounded_rectangle([24, 80, 118, 98], radius=3, fill=RED)
    d.text((71, 82), "LEAD STORY", font=F_TAG, fill=(255, 255, 255),
           anchor="ma")
    y = 104
    for line in LEAD_HEAD:
        d.text((24, y), line, font=F_HEAD, fill=INK)
        y += 31
    deck_lines = wrap_text(d, LEAD_DECK, F_DECK, 576)
    y = 170
    for line in deck_lines:
        d.text((24, y), line, font=F_DECK, fill=INK)
        y += 17
    # fact chips
    x = 24
    for chip in LEAD_CHIPS:
        w = d.textlength(chip, font=F_CHIP) + 16
        d.rounded_rectangle([x, 226, x + w, 248], radius=11,
                            outline=RED, width=1)
        d.text((x + 8, 231), chip, font=F_CHIP, fill=RED)
        x += w + 8
    draw_beijing(d, 616, 80, 1000, 250)


def draw_beijing(d, x0, y0, x1, y1):
    """Richer Beijing scene: sun, clouds, two-tier gate, lanterns, train."""
    d.rectangle([x0, y0, x1, y1], fill=CREAM, outline=RULE)
    # ground
    d.rectangle([x0, 212, x1, y1], fill=(207, 232, 192))
    d.line([(x0, 212), (x1, 212)], fill=(140, 180, 120), width=2)
    # sun with rays
    cx, cy, r = 682, 110, 24
    for k in range(8):
        import math
        a = math.pi * k / 4
        d.line([(cx + int((r + 4) * math.cos(a)),
                 cy + int((r + 4) * math.sin(a))),
                (cx + int((r + 12) * math.cos(a)),
                 cy + int((r + 12) * math.sin(a)))],
               fill=(226, 87, 76), width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(226, 87, 76))
    # clouds
    for (ccx, ccy, cw) in [(930, 100, 56), (952, 138, 44), (640, 150, 40)]:
        d.ellipse([ccx - cw // 2, ccy - 8, ccx + cw // 2, ccy + 8],
                  fill=(255, 255, 255))
    # birds
    for (bx, by) in [(880, 96), (906, 88), (858, 116)]:
        d.line([(bx - 6, by), (bx, by - 4), (bx + 6, by)], fill=INK, width=1)
    # gate: side walls, platform, body, two-tier roof
    d.rectangle([x0 + 30, 182, 700, 212], fill=(196, 60, 60))
    d.rectangle([864, 182, x1 - 30, 212], fill=(196, 60, 60))
    d.rectangle([690, 200, 874, 212], fill=(120, 30, 30))
    d.rectangle([700, 152, 864, 200], fill=(176, 42, 42))
    for px in (716, 748, 780, 812, 844):
        d.rectangle([px, 152, px + 4, 200], fill=(255, 255, 255))
    for wx in (708, 740, 772, 804, 836):
        d.pieslice([wx, 168, wx + 20, 196], 180, 360, fill=(255, 209, 102))
        d.rectangle([wx, 182, wx + 20, 196], fill=(255, 209, 102))
    # lower roof
    d.polygon([(688, 152), (876, 152), (862, 136), (702, 136)],
              fill=(140, 20, 26))
    d.rectangle([688, 150, 876, 154], fill=(212, 175, 55))
    # upper roof
    d.polygon([(712, 136), (852, 136), (838, 118), (726, 118)],
              fill=(140, 20, 26))
    d.rectangle([712, 134, 852, 138], fill=(212, 175, 55))
    d.line([(782, 118), (782, 106)], fill=(212, 175, 55), width=3)
    d.ellipse([778, 102, 786, 110], fill=(212, 175, 55))
    # flag poles on roof corners
    for fx in (700, 864):
        d.line([(fx, 136), (fx, 118)], fill=INK, width=2)
        d.polygon([(fx, 118), (fx + 14, 122), (fx, 126)], fill=RED)
    # red lanterns
    for lx in (664, 900):
        d.line([(lx, 152), (lx, 168)], fill=INK, width=1)
        d.ellipse([lx - 7, 168, lx + 7, 182], fill=RED)
        d.ellipse([lx - 2, 172, lx + 2, 178], fill=(212, 175, 55))
    # armoured train along the bottom
    ty = 218
    d.rectangle([648, ty, 700, ty + 22], fill=(31, 58, 95))
    d.polygon([(648, ty), (648, ty + 22), (660, ty + 22)], fill=(31, 58, 95))
    for cx0 in (700, 760, 820, 880):
        d.rectangle([cx0 + 2, ty, cx0 + 58, ty + 22], fill=(31, 58, 95))
        for wx in (cx0 + 8, cx0 + 24, cx0 + 40):
            d.rectangle([wx, ty + 5, wx + 12, ty + 14], fill=(255, 209, 102))
    d.line([(648, ty + 22), (940, ty + 22)], fill=INK, width=2)
    for wx in (664, 692, 724, 752, 784, 812, 844, 872, 904, 928):
        d.ellipse([wx - 4, ty + 22, wx + 4, ty + 30], fill=INK)
    # smoke puffs
    for (sx, sy, sr) in [(668, 208, 6), (678, 198, 8), (690, 190, 6)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                  fill=(200, 200, 200))


CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-75, 62), (-60, 55), (-55, 47), (-70, 44), (-75, 38), (-80, 32),
     (-85, 30), (-90, 21), (-95, 16), (-105, 20), (-110, 23), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-80, 9), (-75, 10), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -27), (-55, -35), (-65, -41), (-70, -50),
     (-73, -54), (-70, -40), (-72, -25), (-78, -15), (-80, -5)],
    # Africa
    [(-17, 15), (-10, 31), (-5, 35), (10, 37), (20, 32), (32, 31),
     (35, 28), (43, 12), (51, 11), (48, 2), (40, -10), (35, -20),
     (32, -28), (20, -35), (15, -27), (12, -18), (13, -10), (9, 4),
     (-8, 5), (-13, 8), (-17, 15)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65),
     (20, 70), (15, 70), (5, 60), (0, 58), (-5, 50), (-10, 43), (-9, 37)],
    # Asia
    [(30, 62), (40, 68), (60, 69), (80, 73), (100, 77), (120, 76),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 56), (158, 50),
     (142, 45), (140, 40), (130, 35), (127, 35), (122, 38), (120, 32),
     (110, 20), (108, 10), (105, 8), (100, 8), (97, 15), (92, 22),
     (88, 22), (80, 15), (75, 8), (72, 20), (66, 25), (60, 25), (57, 26),
     (52, 28), (48, 30), (43, 12), (38, 20), (35, 28), (32, 31), (30, 36),
     (27, 37), (23, 36), (26, 40), (28, 45), (30, 50), (30, 60)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-2, 51)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
     (141, 41), (142, 44), (140, 42), (138, 38), (136, 36), (133, 34)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -41), (172, -43), (168, -46)],
]


def project(lon, lat, mx0, my0, mw, mh):
    x = mx0 + (lon + 180.0) / 360.0 * mw
    y = my0 + (78.0 - lat) / (78.0 + 58.0) * mh
    return x, y


def draw_map(d):
    d.text((24, 262), "WORLD MAP \u2014 TEN PLACES THAT MATTERED",
           font=F_SECT, fill=INK)
    mx0, my0, mw, mh = 24, 286, 440, 166
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=(245, 247, 248),
                outline=RULE)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx0, my0, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=MAPLAND, outline=MAPLINE)
    for num, lon, lat, place, what in PINS:
        px, py = project(lon, lat, mx0, my0, mw, mh)
        # keep the whole pin inside the map frame
        px = min(max(px, mx0 + 10), mx0 + mw - 10)
        py = min(max(py, my0 + 10), my0 + mh - 10)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py - 1), str(num), font=F_PIC, fill=(255, 255, 255),
               anchor="mm")
    # key list on the right
    y = 286
    for num, lon, lat, place, what in PINS:
        d.ellipse([486, y + 2, 500, y + 16], fill=RED)
        d.text((493, y + 3), str(num), font=F_PIC, fill=(255, 255, 255),
               anchor="mm")
        d.text((506, y), f"{place} \u2014 {what}", font=F_KEY, fill=INK)
        y += 16


def draw_timeline(d):
    d.text((24, 462), "THE DAY IN TEN BEATS \u2014 UTC",
           font=F_SECT, fill=INK)
    y_line = 496
    d.line([(48, y_line), (976, y_line)], fill=RULE, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        x = 60 + i * (904 // 9)
        d.ellipse([x - 5, y_line - 5, x + 5, y_line + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((x, y_line - 22), t, font=F_TICK_T, fill=INK, anchor="ma")
        lines = wrap_text(d, label, F_TICK_L, 96)
        ly = y_line + 10
        for line in lines:
            d.text((x, ly), line, font=F_TICK_L, fill=GREY, anchor="ma")
            ly += 11


CHESS_PIECES = {
    # (row 0 = rank 8, col 0 = file a): glyph
    (0, 0): "\u265c", (0, 3): "\u265b", (0, 6): "\u265a", (0, 7): "\u265c",
    (1, 0): "\u265f", (1, 1): "\u265f", (1, 4): "\u265f", (1, 5): "\u265f",
    (1, 6): "\u265d", (1, 7): "\u265f",
    (2, 3): "\u265e", (2, 6): "\u265f",
    (3, 3): "\u2659",
    (4, 2): "\u2657", (4, 4): "\u2659",
    (5, 2): "\u2658", (5, 7): "\u2659",
    (6, 0): "\u2659", (6, 1): "\u2659", (6, 3): "\u2655", (6, 5): "\u2659",
    (6, 6): "\u2659",
    (7, 0): "\u2656", (7, 4): "\u2654", (7, 6): "\u2658", (7, 7): "\u2656",
}


def draw_chess(d):
    bx, by, sq = 24, 548, 9
    d.text((112, 548), "SECOND PICTURE \u2014 THE CHESS BOARD",
           font=F_CHESS_H, fill=INK)
    for r in range(8):
        for c in range(8):
            light = (r + c) % 2 == 0
            d.rectangle([bx + c * sq, by + r * sq,
                         bx + (c + 1) * sq, by + (r + 1) * sq],
                        fill=(240, 217, 181) if light else (181, 136, 99))
    d.rectangle([bx, by, bx + 8 * sq, by + 8 * sq], outline=INK, width=1)
    for (r, c), glyph in CHESS_PIECES.items():
        cx = bx + c * sq + sq // 2
        cy = by + r * sq + sq // 2
        black_piece = glyph in "\u265a\u265b\u265c\u265d\u265e\u265f"
        if black_piece:
            d.text((cx, cy - 1), glyph, font=F_CHESS, fill=(0, 0, 0),
                   anchor="mm")
        else:
            d.text((cx, cy - 1), glyph, font=F_CHESS, fill=(255, 255, 255),
                   anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0))
    # caption to the right of the board
    y = 570
    for line in CHESS_CAPTION:
        d.text((112, y), line, font=F_CHESS_B, fill=INK)
        y += 16
    d.text((112, y + 4), CHESS_SCORE, font=F_CHESS_S, fill=RED)


def draw_grid(d):
    d.text((24, 630),
           "FORTY STORIES \u2014 SATURDAY 5 DECEMBER 2026 \u00b7 ALL TIMES UTC",
           font=F_SECT, fill=INK)
    d.line([(24, 650), (1000, 650)], fill=RULE, width=1)
    # round-robin order: story k of every region, then story k+1, ...
    by_region = {}
    for s in STORIES:
        by_region.setdefault(s[0], []).append(s)
    ordered = []
    for k in range(4):
        for region in REGIONS:
            ordered.append(by_region[region][k])
    col_x = [24, 268, 512, 756]
    row_y0 = 658
    row_h = 29
    for i, (region, t, trust, headline) in enumerate(ordered):
        row, col = divmod(i, 4)
        x = col_x[col]
        y = row_y0 + row * row_h
        # pictogram: coloured square with 2-letter region code
        d.rounded_rectangle([x, y + 1, x + 13, y + 14], radius=2,
                            fill=REGION_COLOR[region])
        d.text((x + 6, y + 2), REGION_SHORT[region], font=F_PIC,
               fill=(255, 255, 255), anchor="ma")
        d.text((x + 17, y), f"5 Dec {t} \u00b7 {region}", font=F_CELL_T,
               fill=INK)
        d.text((x + 232, y), TRUST_MARK[trust], font=F_CELL_T,
               fill=TRUST_COLOR[trust], anchor="ra")
        lines = wrap_text(d, headline, F_CELL_H, 232)[:2]
        hy = y + 13
        for line in lines:
            d.text((x, hy), line, font=F_CELL_H, fill=INK)
            hy += 12


def draw_footer(d):
    d.line([(24, 956), (1000, 956)], fill=RULE, width=1)
    d.text((24, 964),
           "\u25cf Confirmed by 2+ wires    \u25d0 One source    "
           "\u25cb Unconfirmed claim",
           font=F_FOOT, fill=INK)
    d.text((24, 982),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera \u00b7 "
           "Sky News \u00b7 CCTV \u00b7 Xinhua \u00b7 Chess.com \u2014 "
           "All times UTC, 5 Dec 2026",
           font=F_FOOT_S, fill=GREY)
    d.text((24, 998),
           "THE WORLD IN ONE PAGE \u00b7 40 stories \u00b7 10 regions \u00b7 "
           "2 illustrations",
           font=F_FOOT_S, fill=GREY)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_map(d)
    draw_timeline(d)
    draw_chess(d)
    draw_grid(d)
    draw_footer(d)
    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    render()
    print("wrote", OUT)
