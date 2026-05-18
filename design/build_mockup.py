#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Galaxy Watch Ultra watch face UI mockup generator."""
import math
import cairosvg

FONT = "WenQuanYi Zen Hei"
W = 480
CX = CY = 240
R = 240

# ---- calendar data (May 2026) ----
YEAR, MONTH = 2026, 5
FIRST_OFFSET = 5          # 2026-05-01 is Friday (Sun=0..Sat=6)
DAYS_IN_MONTH = 31
TODAY = 18
HOLIDAYS = {5: "어린이날", 24: "부처님", 25: "대체휴일"}

RED = "#FF453A"
BLUE = "#4AA3FF"
ORANGE = "#FF8A00"
GREEN = "#30D158"
AMBER = "#FFD60A"
DIM = "#8A8A8F"
WHITE = "#F2F2F4"

COL_X = [102 + 46 * c for c in range(7)]      # 102..378
ROW_Y = [156 + 28 * r for r in range(6)]      # 156..296

p = []
p.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" '
         f'width="960" height="960">')
p.append(f'<defs><clipPath id="face"><circle cx="{CX}" cy="{CY}" r="{R}"/>'
         f'</clipPath></defs>')
p.append(f'<rect width="{W}" height="{W}" fill="#232325"/>')
p.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#000000"/>')
p.append(f'<g clip-path="url(#face)" font-family="{FONT}">')


def txt(x, y, s, size, fill, anchor="middle", bold=False):
    w = ' font-weight="bold"' if bold else ''
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-size="{size}" fill="{fill}"{w}>{s}</text>')


# ---------- heart icon ----------
def icon_heart(x, y):
    d = ("M0,7 C0,7 -8,0.5 -8,-3 C-8,-6 -5.4,-7 -3.4,-6 "
         "C-2,-5.2 -0.6,-3.7 0,-2.6 C0.6,-3.7 2,-5.2 3.4,-6 "
         "C5.4,-7 8,-6 8,-3 C8,0.5 0,7 0,7 Z")
    return (f'<g transform="translate({x},{y}) scale(1.05)">'
            f'<path d="{d}" fill="{RED}"/></g>')


# ---------- footprint icon ----------
def icon_steps(x, y):
    g = [f'<g transform="translate({x},{y})" fill="{GREEN}">']
    g.append('<ellipse cx="0" cy="3.2" rx="4.3" ry="6.3"/>')
    g.append('<ellipse cx="0.6" cy="-4.6" rx="3.7" ry="3.2"/>')
    for tx, ty in [(-2.5, -8.7), (0.6, -9.3), (3.4, -8.4)]:
        g.append(f'<circle cx="{tx}" cy="{ty}" r="1.25"/>')
    g.append('</g>')
    return ''.join(g)


# ---------- sun icon ----------
def icon_sun(x, y):
    g = [f'<g transform="translate({x},{y})">']
    g.append(f'<circle cx="0" cy="0" r="4.7" fill="{AMBER}"/>')
    for a in range(0, 360, 45):
        r1, r2 = 6.6, 9.4
        x1 = r1 * math.cos(math.radians(a))
        y1 = r1 * math.sin(math.radians(a))
        x2 = r2 * math.cos(math.radians(a))
        y2 = r2 * math.sin(math.radians(a))
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" '
                 f'y2="{y2:.1f}" stroke="{AMBER}" stroke-width="1.7" '
                 f'stroke-linecap="round"/>')
    g.append('</g>')
    return ''.join(g)


# ---------- calendar (event) icon ----------
def icon_cal(x, y):
    g = [f'<g transform="translate({x},{y})">']
    g.append(f'<rect x="-8" y="-6" width="16" height="15" rx="2.6" '
             f'fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    g.append(f'<rect x="-8" y="-6" width="16" height="4.6" rx="2.3" '
             f'fill="{ORANGE}"/>')
    for bx in (-3.6, 3.6):
        g.append(f'<line x1="{bx}" y1="-9" x2="{bx}" y2="-5" '
                 f'stroke="{ORANGE}" stroke-width="1.9" '
                 f'stroke-linecap="round"/>')
    g.append(f'<circle cx="0" cy="3.2" r="1.7" fill="{ORANGE}"/>')
    g.append('</g>')
    return ''.join(g)


# ---------- battery glyph ----------
def battery(gx, gy, pct, color):
    g = [f'<g transform="translate({gx},{gy})">']
    g.append(f'<rect x="-15" y="-7" width="28" height="14" rx="3.2" '
             f'fill="none" stroke="#7E7E82" stroke-width="2"/>')
    g.append(f'<rect x="13" y="-3.4" width="3.4" height="6.8" rx="1.3" '
             f'fill="#7E7E82"/>')
    fw = 22.5 * pct
    g.append(f'<rect x="-12.3" y="-4.3" width="{fw:.1f}" height="8.6" '
             f'rx="1.6" fill="{color}"/>')
    g.append('</g>')
    return ''.join(g)


# =================== TIME / DATE ===================
p.append(txt(CX, 57, "10:24", 46, WHITE, bold=True))
p.append(txt(CX, 80, "5월 18일 월요일", 14, "#9D9DA2"))

# =================== MONTH HEADER ==================
p.append(txt(CX, 107, "2026년 5월", 20, WHITE, bold=True))

# =================== WEEKDAY ROW ===================
wk = ["일", "월", "화", "수", "목", "금", "토"]
for c, name in enumerate(wk):
    col = RED if c == 0 else BLUE if c == 6 else DIM
    p.append(txt(COL_X[c], 131, name, 13, col))

# =================== DAY GRID ======================
for idx in range(42):
    day = idx - FIRST_OFFSET + 1
    if day < 1 or day > DAYS_IN_MONTH:
        continue
    col, row = idx % 7, idx // 7
    x, y = COL_X[col], ROW_Y[row]
    is_holiday = day in HOLIDAYS
    if day == TODAY:
        p.append(f'<circle cx="{x}" cy="{y-6}" r="13.5" fill="{ORANGE}"/>')
        p.append(txt(x, y, str(day), 16, "#000000", bold=True))
    else:
        if is_holiday or col == 0:
            col_fill = RED
        elif col == 6:
            col_fill = BLUE
        else:
            col_fill = "#EAEAEC"
        p.append(txt(x, y, str(day), 16, col_fill,
                     bold=(col == 0 or is_holiday)))
    if is_holiday and day != TODAY:
        p.append(txt(x, y + 11, HOLIDAYS[day], 7, RED))

# =================== DIVIDER =======================
p.append('<line x1="150" y1="306" x2="330" y2="306" '
         'stroke="#2C2C2E" stroke-width="1"/>')

# =================== ROW 1 STATS ===================
def stat(x, value, label, icon):
    s = [icon(x, 322)]
    s.append(txt(x, 345, value, 17, WHITE, bold=True))
    s.append(txt(x, 356, label, 8.5, DIM))
    return ''.join(s)

p.append(stat(124, "72", "심박수", icon_heart))
p.append(stat(240, "8,432", "걸음수", icon_steps))
p.append(stat(356, "21°", "맑음", icon_sun))

# =================== EVENT BAR =====================
p.append('<rect x="96" y="361" width="288" height="34" rx="12" '
         'fill="#1B1B1D"/>')
p.append(f'<rect x="96" y="361" width="5" height="34" rx="2" '
         f'fill="{ORANGE}"/>')
p.append(icon_cal(122, 378))
p.append(txt(142, 374, "다음 일정", 8.5, DIM, anchor="start"))
p.append(txt(142, 388, "13:30  주간 회의", 13, WHITE, anchor="start"))
p.append('<circle cx="366" cy="378" r="3.4" fill="#E0533B"/>')

# =================== ROW 2 BATTERY =================
def batt_item(x, label, pct, color):
    s = [battery(x - 28, 417, pct, color)]
    s.append(txt(x + 6, 412, label, 9, DIM, anchor="start"))
    s.append(txt(x + 6, 425, f"{int(pct*100)}%", 15, WHITE,
                 anchor="start", bold=True))
    return ''.join(s)

p.append(batt_item(158, "워치", 0.88, GREEN))
p.append(batt_item(322, "폰", 0.36, AMBER))

p.append('</g>')  # end clipped content

# =================== BEZEL ========================
p.append(f'<circle cx="{CX}" cy="{CY}" r="{R-3}" fill="none" '
         f'stroke="#3A3A3D" stroke-width="6"/>')
# Galaxy Watch Ultra orange accent arc (upper-right bezel)
a1, a2, ra = math.radians(-52), math.radians(-8), 236
x1 = CX + ra * math.cos(a1); y1 = CY + ra * math.sin(a1)
x2 = CX + ra * math.cos(a2); y2 = CY + ra * math.sin(a2)
p.append(f'<path d="M{x1:.1f},{y1:.1f} A{ra},{ra} 0 0 1 {x2:.1f},{y2:.1f}" '
         f'fill="none" stroke="{ORANGE}" stroke-width="6" '
         f'stroke-linecap="round"/>')
p.append(f'<circle cx="{CX}" cy="{CY}" r="{R-7}" fill="none" '
         f'stroke="#0C0C0D" stroke-width="2"/>')
p.append('</svg>')

svg = ''.join(p)
svg_path = "/home/user/flutter_chatgpt_example/design/watchface_mockup.svg"
png_path = "/home/user/flutter_chatgpt_example/design/watchface_mockup.png"
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg)
cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=png_path,
                 output_width=960, output_height=960)
print("wrote", svg_path)
print("wrote", png_path)
