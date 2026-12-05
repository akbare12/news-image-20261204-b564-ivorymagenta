#!/usr/bin/env python3
"""Render the 4 Dec 2026 world-news sheet: ivory ground, magenta accents,
black left rail (map, date check, also list), teal masthead at the foot."""
from PIL import Image, ImageDraw, ImageFont
import os, math
S = 2
W = H = 1024
IVORY = (251, 243, 223); PAPER = (255, 252, 244); INK = (24, 22, 28)
BLACK = (16, 16, 20); MAG = (214, 0, 109); MAGD = (160, 0, 82)
TEAL = (0, 109, 119); TEALD = (0, 74, 84); GOLD = (232, 163, 23)
SKY = (126, 200, 227); SAND = (240, 217, 168); GREY = (90, 86, 96)
FD = "/usr/share/fonts/truetype/noto/"
def font(size, kind="reg"):
    names = {"black": "NotoSansDisplay-Black.ttf", "bold": "NotoSans-Bold.ttf",
             "reg": "NotoSans-Regular.ttf", "cond": "NotoSans-CondensedBold.ttf",
             "scond": "NotoSans-SemiCondensedBold.ttf", "med": "NotoSans-Medium.ttf"}
    return ImageFont.truetype(FD + names[kind], int(size * S))
img = Image.new("RGB", (W * S, H * S), IVORY)
d = ImageDraw.Draw(img)
def R(x, y, x2, y2, fill=None, outline=None, w=1, rad=0):
    box = [x * S, y * S, x2 * S, y2 * S]
    if rad: d.rounded_rectangle(box, rad * S, fill=fill, outline=outline, width=int(w * S))
    else: d.rectangle(box, fill=fill, outline=outline, width=int(w * S))
def LN(pts, fill, w=2):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(w * S), joint="curve")
def EL(x, y, x2, y2, fill=None, outline=None, w=1):
    d.ellipse([x * S, y * S, x2 * S, y2 * S], fill=fill, outline=outline, width=int(w * S))
def POLY(pts, fill, outline=None):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=outline)
def T(x, y, s, f, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=f, fill=fill, anchor=anchor)
def tw(s, f): return d.textlength(s, font=f) / S
def wrap(s, f, maxw):
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if tw(trial, f) <= maxw or not cur: cur = trial
        else: lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines
def block(x, y, s, f, maxw, lh, fill=INK, maxlines=9):
    for i, line in enumerate(wrap(s, f, maxw)[:maxlines]):
        T(x, y + i * lh, line, f, fill)
    return y + min(len(wrap(s, f, maxw)), maxlines) * lh
def chip(x, y, n, fill=MAG):
    EL(x, y, x + 24, y + 24, fill=fill)
    T(x + 12, y + 12, str(n), font(13, "bold"), (255, 255, 255), "mm")
def flame(cx, cy, r, col=(240, 110, 30)):
    POLY([(cx, cy - r), (cx + r * .62, cy + r * .35), (cx + r * .3, cy + r),
          (cx - r * .3, cy + r), (cx - r * .62, cy + r * .35)], col)
    EL(cx - r * .28, cy + r * .18, cx + r * .28, cy + r * .95, fill=GOLD)
def ship(x, y, w, hull=(30, 60, 90)):
    POLY([(x, y), (x + w, y), (x + w * .88, y + w * .16), (x + w * .12, y + w * .16)], hull)
    R(x + w * .18, y - w * .13, x + w * .55, y, fill=(210, 90, 60))
    R(x + w * .62, y - w * .24, x + w * .78, y, fill=PAPER, outline=INK, w=1)
def factory(x, y, w, h, col=(70, 74, 88)):
    R(x, y + h * .45, x + w, y + h, fill=col)
    R(x + w * .08, y, x + w * .2, y + h * .5, fill=col)
    R(x + w * .68, y + h * .12, x + w * .8, y + h * .5, fill=col)
    for i in range(4): R(x + w * (.1 + i * .22), y + h * .62, x + w * (.2 + i * .22), y + h * .8, fill=GOLD)
def icon(key, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    if key == "sarov":
        factory(x + 6, y + 16, w - 12, h - 24); flame(cx + 12, cy - 8, 15)
        EL(cx - 24, cy - 26, cx - 8, cy - 10, outline=GOLD, w=3)
    elif key == "ukraine":
        factory(x + 4, y + 22, w - 8, h - 30, (96, 84, 70))
        LN([(cx - 22, y + 12), (cx + 22, y + 12)], INK, 3); EL(cx - 6, y + 6, cx + 6, y + 18, fill=MAG)
        LN([(cx, y + 18), (cx + 8, y + 34)], MAG, 2)
    elif key == "gaza":
        R(x + 2, cy + 12, x + w - 2, y + h - 4, fill=SKY)
        for i, tx in enumerate([x + 8, cx - 12, x + w - 34]):
            POLY([(tx, cy + 14), (tx + 13, cy - 12), (tx + 26, cy + 14)], PAPER, INK)
        LN([(x + 4, cy + 24), (cx, cy + 18), (x + w - 4, cy + 24)], TEAL, 3)
    elif key == "row":
        R(x + 6, y + 10, cx + 4, cy + 6, fill=PAPER, outline=INK, w=2, rad=6)
        R(cx - 4, cy - 2, x + w - 6, y + h - 10, fill=(255, 226, 238), outline=MAG, w=2, rad=6)
        LN([(x + 14, y + 22), (cx - 6, y + 22)], GREY, 3); LN([(cx + 6, cy + 12), (x + w - 16, cy + 12)], MAG, 3)
        LN([(x + 10, y + h - 12), (x + w - 10, y + 10)], MAG, 4)
    elif key == "rbi":
        T(cx - 16, cy - 4, "%", font(38, "black"), TEALD, "mm")
        LN([(x + 10, y + h - 12), (cx + 8, cy + 8), (x + w - 14, y + 14)], MAG, 5)
        POLY([(x + w - 14, y + 8), (x + w - 4, y + 20), (x + w - 22, y + 24)], MAG)
    elif key == "btc":
        EL(cx - 24, cy - 26, cx + 10, cy + 8, fill=GOLD, outline=(160, 105, 0), w=2)
        T(cx - 7, cy - 9, "B", font(26, "black"), (120, 74, 0), "mm")
        LN([(x + 6, cy + 2), (cx, cy + 16), (cx + 14, cy + 10), (x + w - 8, y + h - 10)], MAG, 4)
    elif key == "chip":
        R(cx - 20, cy - 20, cx + 20, cy + 20, fill=INK, rad=4)
        R(cx - 11, cy - 11, cx + 11, cy + 11, fill=TEAL, rad=3)
        for i in range(-1, 2):
            LN([(cx + i * 13, cy - 20), (cx + i * 13, cy - 30)], INK, 3)
            LN([(cx + i * 13, cy + 20), (cx + i * 13, cy + 30)], INK, 3)
            LN([(cx - 20, cy + i * 13), (cx - 30, cy + i * 13)], INK, 3)
            LN([(cx + 20, cy + i * 13), (cx + 30, cy + i * 13)], INK, 3)
    elif key == "court":
        LN([(cx, y + 10), (cx, y + h - 16)], INK, 4); LN([(x + 12, y + 18), (x + w - 12, y + 18)], INK, 4)
        for sx in (x + 16, x + w - 16):
            LN([(sx, y + 18), (sx - 11, cy + 8)], INK, 2); LN([(sx, y + 18), (sx + 11, cy + 8)], INK, 2)
            POLY([(sx - 13, cy + 8), (sx + 13, cy + 8), (sx, cy + 20)], GOLD)
        R(cx - 16, y + h - 14, cx + 16, y + h - 6, fill=INK)
    elif key == "sub":
        EL(x + 4, cy - 13, x + w - 4, cy + 15, fill=(38, 52, 72))
        R(cx - 8, cy - 26, cx + 14, cy - 10, fill=(38, 52, 72))
        POLY([(x + w - 8, cy), (x + w - 1, cy - 16), (x + w - 1, cy + 16)], (38, 52, 72))
        for i in range(4): EL(x + 16 + i * 14, cy - 4, x + 22 + i * 14, cy + 2, fill=SKY)
        LN([(x + 4, cy + 24), (cx, cy + 18), (x + w - 4, cy + 24)], TEAL, 3)
    elif key == "shield":
        POLY([(cx, y + 6), (x + w - 12, y + 16), (x + w - 12, cy + 8), (cx, y + h - 6),
              (x + 12, cy + 8), (x + 12, y + 16)], TEAL)
        LN([(cx - 13, cy), (cx - 3, cy + 12), (cx + 15, cy - 14)], (255, 255, 255), 5)
        LN([(x + 6, y + 10), (cx - 16, cy - 12)], MAG, 3); flame(cx - 18, cy - 14, 8)
    elif key == "oecd":
        EL(cx - 26, cy - 26, cx + 26, cy + 26, outline=TEALD, w=3)
        LN([(cx - 26, cy), (cx + 26, cy)], TEALD, 2); LN([(cx, cy - 26), (cx, cy + 26)], TEALD, 2)
        LN([(x + 8, y + h - 10), (cx - 2, cy + 12), (cx + 12, cy + 2), (x + w - 8, y + 12)], MAG, 4)
    elif key == "power":
        POLY([(cx + 6, y + 4), (cx - 16, cy + 6), (cx - 2, cy + 6), (cx - 8, y + h - 4),
              (cx + 18, cy - 8), (cx + 3, cy - 8)], GOLD, (160, 105, 0))
        R(x + 8, y + h - 16, x + w - 8, y + h - 8, fill=INK)
        R(x + 8, y + h - 16, x + 8 + (w - 16) * 700 / 1600, y + h - 8, fill=MAG)
    elif key == "fleet":
        R(x, cy + 18, x + w, y + h, fill=SKY)
        ship(x + 8, cy + 16, 86); ship(x + w - 120, cy + 2, 104, (52, 52, 64))
        flame(x + w - 66, cy - 26, 10)
def hero_scene(kind, x, y, w, h):
    if kind == "papua":
        R(x, y, x + w, y + h, fill=(250, 214, 165))
        EL(x + w - 58, y + 8, x + w - 22, y + 44, fill=GOLD)
        POLY([(x, y + h), (x + 62, y + 34), (x + 118, y + h)], (58, 96, 74))
        POLY([(x + 74, y + h), (x + 150, y + 20), (x + w, y + h)], (38, 74, 62))
        POLY([(x + 136, y + 38), (x + 150, y + 20), (x + 166, y + 40), (x + 156, y + 34), (x + 146, y + 42)], PAPER)
        for hx in (x + 26, x + 96, x + 168):
            R(hx, y + h - 34, hx + 34, y + h - 8, fill=(122, 82, 52))
            POLY([(hx - 4, y + h - 34), (hx + 17, y + h - 52), (hx + 38, y + h - 34)], (84, 52, 34))
        for i in range(5): flame(x + 34 + i * 42, y + h - 14, 7, GOLD)
    elif kind == "hormuz":
        R(x, y, x + w, y + h, fill=(255, 226, 196))
        R(x, y + h - 38, x + w, y + h, fill=(24, 96, 120))
        LN([(x + 4, y + h - 24), (x + 60, y + h - 30), (x + 120, y + h - 24), (x + w - 4, y + h - 30)], SKY, 3)
        ship(x + 18, y + h - 52, 128); ship(x + 128, y + h - 66, 92, (52, 52, 64))
        flame(x + 66, y + h - 78, 24); flame(x + 168, y + h - 88, 18)
        for mx in (x + 34, x + 196):
            EL(mx, y + h - 26, mx + 18, y + h - 8, fill=INK)
            for a in range(0, 360, 60):
                LN([(mx + 9, y + h - 17), (mx + 9 + 13 * math.cos(math.radians(a)),
                    y + h - 17 + 13 * math.sin(math.radians(a)))], INK, 3)
        R(x + 8, y + 6, x + 92, y + 34, fill=(255, 252, 244), outline=MAG, w=3, rad=4)
        T(x + 50, y + 20, "CLAIM", font(19, "black"), MAG, "mm")
    else:
        R(x, y, x + w, y + h, fill=(226, 238, 246))
        LN([(x + 26, y + 14), (x + 26, y + h - 22), (x + w - 14, y + h - 22)], INK, 3)
        R(x + 52, y + h - 62, x + 104, y + h - 22, fill=TEAL)
        T(x + 78, y + 1, "+90k", font(16, "bold"), TEALD, "ma")
        T(x + 78, y + h - 18, "forecast", font(12, "bold"), GREY, "ma")
        R(x + 138, y + h - 30, x + 190, y + h - 22, fill=MAG)
        T(x + 164, y + h - 58, "-6k", font(24, "black"), MAG, "ma")
        T(x + 164, y + h - 18, "actual", font(12, "bold"), GREY, "ma")
HEROES = [
 (1, "INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari", "papua",
  "Announced Fri: 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest 1-2 Dec.", "Reuters · AP — OFFICIAL"),
 (5, "IRAN · HORMUZ — CLAIM", "IRGC claims 3 tankers mined", "hormuz",
  "3 tankers burned overnight: 2 north of Khasab, 1 near Musandam. Unverified claim.", "AP · Arab News — CLAIM"),
 (7, "UNITED STATES · JOBS", "Payrolls fall 6,000 in November", "jobs",
  "Forecast was +90,000. Jobless rate 4.1% to 4.0% as workforce shrank; Oct revised +144,000.", "Reuters · BLS — OFFICIAL")]
SCENES = [
 (2, "RUSSIA · SAROV", "Sarov: 5 die at arms centre", "sarov",
  "Thu-night gunpowder blast disclosed Fri; radiation normal, no public threat.", "Reuters · AP"),
 (3, "UKRAINE · WAR", "Ukraine hits Sverdlov plant", "ukraine",
  "Explosives plant at Dzerzhinsk hit overnight; 2 sites damaged by drones.", "Reuters · Ukraine GS"),
 (4, "GAZA · AID", "Gaza sites 'disaster zones'", "gaza",
  "Committee Fri urged higher ground; 22,500 tents flooded/damaged (Thu).", "Anadolu · ANTARA"),
 (6, "RUSSIA · UK/FRANCE", "Transcript row deepens", "row",
  "UK envoy in Moscow Fri called it fake; France summoned Russian official.", "Reuters · AP"),
 (8, "INDIA · RATES", "RBI hikes rate to 6.00%", "rbi",
  "50bp, MPC 5-1; Oct inflation 6.09% over 6% cap; 'calibrated tightening'.", "RBI · Reuters"),
 (9, "MARKETS · CRYPTO", "Bitcoin near $51,100 Fri", "btc",
  "Tested $50,000, lowest since Aug 2024; US spot ETFs lost $715.6m Thu.", "CoinDesk · Reuters"),
 (10, "TECH · OPENAI", "OpenAI ~$50bn, flat", "chip",
  "WSJ: flat 2 months, year to Nov ~20% below Q4 target; Nvidia -4% early.", "WSJ · Investopedia"),
 (11, "S. KOREA · COURT", "Yoon cut 30 to 23 years", "court",
  "Seoul appeals court Fri in N. Korea drone case; Kim 23y, Yeo 10y.", "Reuters · Yonhap"),
 (12, "N. KOREA · SUB", "8,700t nuclear sub near done", "sub",
  "S. Korean intel Fri: exterior in final stage; reactor fitted unclear.", "Reuters · Yonhap"),
 (13, "SAUDI · HOUTHI", "Saudi intercepts missile", "shield",
  "Houthi cruise missile toward Riyadh Fri, 2nd night; injuries were Thu.", "Al Jazeera · SPA"),
 (14, "OECD · GROWTH", "OECD: 3.2% growth in 2026", "oecd",
  "Forecast Fri also sees 3.3% in 2027-2028.", "OECD · Reuters"),
 (15, "UKRAINE · KYIV", "Kyiv power 700/1,600 MW", "power",
  "Mayor Fri: city in mourning, sometimes only 700 MW of 1,600 needed.", "Reuters · SRN News")]
WIDE = (16, "FRANCE · SHADOW FLEET", "Paris targets Russia's 'shadow fleet'", "fleet",
        "France and Britain led Friday's conference with about 40 nations on sanctions for fuel ships.", "Reuters · Le Monde")
ALSO = [
 "EU duties Fri: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 years — Reuters · MLex",
 "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA",
 "Abby Choi's ex-husband and 2 ex-in-laws jailed for life in Hong Kong — AP · BBC",
 "Ethiopia: amended constitution takes effect 8 Dec — Abay Times · Fana",
 "Estonia: would close the Baltic to Russia if it attacks EU/NATO — RND · DW",
 "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi — SANA · MEE",
 "Trump: Putin not expected at Florida G20, 14-15 Dec — AP · NY Post",
 "Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m — Reuters · AP",
 "Japan weighs 70tn yen ($439bn) five-year defence budget — Reuters",
 "France to back Tesla assisted-driving approval in the EU — Reuters",
 "6 EU public banks plan at least 500m euros of defence funds — Reuters",
 "Kioxia files US listing; buyback up to 25% for 2.2tn yen — Reuters",
 "Sensex closes +429.57 (+0.52%) at 83,796.94 on Fri — BusinessLine",
 "Verstappen fastest in Abu Dhabi FP1, 1:26.381 — BBC · F1i",
 "Real Madrid extend captain Fede Valverde to 30 June 2031 — Reuters",
 "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomons — USGS"]
def draw_map(x, y, w, h):
    R(x, y, x + w, y + h, fill=(18, 44, 54), rad=8)
    land = (196, 222, 205)
    blobs = [[(18, 34), (52, 16), (92, 22), (104, 44), (88, 62), (66, 58), (52, 76), (34, 66), (16, 52)],
             [(62, 84), (84, 80), (92, 104), (80, 136), (68, 140), (58, 108)],
             [(128, 30), (150, 20), (162, 34), (152, 52), (134, 50), (124, 40)],
             [(128, 58), (158, 54), (172, 78), (160, 118), (142, 126), (128, 92)],
             [(160, 24), (226, 14), (262, 34), (250, 62), (214, 66), (196, 88), (178, 62), (158, 44)],
             [(196, 92), (224, 88), (238, 104), (222, 116), (198, 110)],
             [(228, 118), (258, 114), (266, 132), (240, 142), (226, 132)]]
    for b in blobs: POLY([(x + px * w / 276, y + py * h / 150) for px, py in b], land)
    pins = [(1, 246, 96), (2, 176, 34), (3, 188, 44), (4, 164, 62), (5, 186, 66),
            (6, 140, 40), (7, 52, 48), (8, 204, 72), (9, 104, 78), (10, 30, 52),
            (11, 238, 52), (12, 250, 44), (13, 172, 78)]
    for n, px, py in pins:
        cx, cy = x + px * w / 276, y + py * h / 150
        EL(cx - 10, cy - 10, cx + 10, cy + 10, fill=MAG, outline=(255, 255, 255), w=1.5)
        T(cx, cy, str(n), font(11, "bold"), (255, 255, 255), "mm")
# ticker on top
R(0, 0, W, 36, fill=TEALD)
R(0, 0, 128, 36, fill=MAG)
T(64, 18, "FRIDAY WIRE", font(16, "black"), (255, 255, 255), "mm")
T(140, 18, "PAPUA TOLL 64   ·   HORMUZ CLAIM: 3 TANKERS   ·   US PAYROLLS -6,000   ·   RBI 6.00%   ·   BTC ~$51,100",
  font(16.5, "bold"), (255, 255, 255), "lm")
# black left rail
R(0, 36, 292, 918, fill=BLACK)
T(12, 46, "WORLD MAP · PINS = STORY NUMBERS", font(13.5, "cond"), (140, 230, 220))
draw_map(8, 68, 276, 150)
R(8, 226, 284, 340, fill=MAGD, outline=MAG, w=2.5, rad=8)
T(18, 234, "DATE CHECK", font(19, "black"), GOLD)
checks = ["Friday 4 December 2026 only.",
          "Papua: toll announced Fri; unrest 1-2 Dec.",
          "Sarov: Thu-night blast, disclosed Fri.",
          "Gaza tents figure Thu; child died Wed.",
          "Hormuz 3 tankers: CLAIM, unverified.",
          "Houthi debris injuries were Thursday."]
for i, c in enumerate(checks):
    T(18, 260 + i * 14.5, "· " + c, font(12.5, "scond"), (255, 250, 235))
R(0, 344, 292, 918, fill=(12, 54, 60))
T(12, 350, "ALSO ON FRIDAY · 16 MORE", font(17, "black"), (140, 230, 220))
for i, s in enumerate(ALSO):
    yy = 376 + i * 33.5
    T(12, yy, str(17 + i), font(13, "black"), MAG)
    block(42, yy - 1, s, font(12.8, "scond"), 240, 14.5, (255, 250, 235), 2)
# hero row, right grid
R(292, 36, W, 282, fill=MAG)
R(292, 282, W, 918, fill=(233, 220, 196))
cols = [(300, 232), (540, 232), (780, 236)]
for (n, kick, head, kind, body, src), (x, w) in zip(HEROES, cols):
    R(x, 44, x + w, 276, fill=PAPER, outline=INK, w=2, rad=10)
    hero_scene(kind, x + 6, 50, w - 12, 68)
    chip(x + 10, 124, n)
    T(x + 42, 128, kick, font(14.5, "cond"), MAGD)
    yy = block(x + 12, 150, head, font(23, "black"), w - 24, 25, INK, 2)
    block(x + 12, yy + 2, body, font(14.2, "med"), w - 24, 16.5, (52, 48, 58), 3)
    T(x + 12, 258, src, font(12, "bold"), TEALD)
# 12 scene cards, 2 wide columns x 6 rows
for i, (n, kick, head, kind, body, src) in enumerate(SCENES):
    x = 300 + (i % 2) * 364; w = 352; y = 284 + (i // 2) * 88
    dark = (i // 2) % 2 == 1
    R(x, y, x + w, y + 82, fill=BLACK if dark else PAPER, outline=MAG if dark else (210, 196, 170), w=1.5, rad=9)
    R(x + 5, y + 5, x + 75, y + 77, fill=(252, 238, 214), rad=7)
    icon(kind, x + 7, y + 9, 66, 64)
    chip(x + 84, y + 6, n, MAG if dark else TEAL)
    T(x + 114, y + 9, kick, font(13, "cond"), (255, 170, 210) if dark else MAGD)
    T(x + w - 10, y + 10, src, font(11, "bold"), (140, 230, 220) if dark else TEALD, "ra")
    T(x + 84, y + 30, head, font(18.5, "bold"), (255, 250, 235) if dark else INK)
    block(x + 84, y + 52, body, font(13, "med"), w - 94, 15, (240, 234, 220) if dark else (52, 48, 58), 2)
# wide scene, the 13th
n, kick, head, kind, body, src = WIDE
R(300, 812, 1016, 912, fill=TEALD, outline=MAG, w=2, rad=10)
R(308, 820, 560, 904, fill=(255, 238, 246), rad=8)
icon(kind, 316, 826, 240, 72)
chip(574, 822, n, MAG); T(606, 825, kick, font(14.5, "cond"), (255, 170, 210))
T(1006, 826, src, font(12, "bold"), (140, 230, 220), "ra")
T(574, 848, head, font(20, "black"), (255, 255, 255))
block(574, 874, body, font(14.5, "med"), 428, 17, (240, 248, 246), 2)
# teal masthead at the foot
R(0, 918, W, H, fill=TEAL)
R(0, 918, W, 926, fill=MAG)
T(18, 934, "THE WORLD IN ONE DAY · 32 STORIES · SOURCES ON EVERY CARD", font(16, "cond"), (190, 240, 235))
T(16, 954, "Friday 4 December 2026", font(47, "black"), (255, 255, 255))
T(1006, 946, "3 HEROES", font(19, "black"), GOLD, "ra")
T(1006, 970, "13 SCENES · 16 ALSO", font(16, "bold"), (255, 255, 255), "ra")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
small = img.resize((W, H), Image.LANCZOS).quantize(colors=256, method=Image.FASTOCTREE)
small.save(out, optimize=True)
print(out, os.path.getsize(out))
