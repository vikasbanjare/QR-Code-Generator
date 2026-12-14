"""ECHO 'tightening the load' cover, redrawn in the city-map-poster style and palette.

Same elements and composition as the original render: orange truck, three steel coils on
wooden blocks, three chains, a worker pulling a chain binder, a ghat road with white
barrier blocks on a cliff, distant hills, gravel ground, ECHO badge. Nothing added.

Run: python3 build_truck.py <fonts_dir>  -> echo_truck_cover.svg
"""
import base64, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fonts")
random.seed(11)

W, H = 1920, 1080
# map design-system palette
YELLOW = "#FFD21E"
FRAME = "#0E8A45"
G1, G2, G3, LIME = "#2BB24C", "#178A3A", "#0B5E2A", "#B6E33A"
ORANGE, ORANGE_D, RED = "#F26B21", "#C9562E", "#E8312A"
BLUE, BLUE_D = "#1E88D6", "#1A5FA8"
TERRA, TERRA_L = "#C9562E", "#E7A06A"
SKIN, SKIN_D = "#A86B45", "#8B5A3C"
PINK = "#F47EB6"
ROAD = "#4A4A52"
INK, WHITE = "#111111", "#FFFFFF"
STEEL, STEEL_L, STEEL_D = "#9AA3AE", "#C9D0D8", "#6E7783"
WOOD, WOOD_D = "#F2C27A", "#D9984E"
ECHO_ORANGE, ECHO_NAVY = "#F58220", "#043B72"
SW = 6

o = []
add = o.append


def ff(name, file):
    d = base64.b64encode(open(os.path.join(FONTS, file), "rb").read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{d}) format('woff2');}}"


def poly(pts, fill, sw=SW, extra=""):
    p = " ".join(f"{x},{y}" for x, y in pts)
    add(f'<polygon points="{p}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')


def limb(points, color, width):
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width+12}" stroke-linecap="round" stroke-linejoin="round"/>')
    add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def bez(p, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(*p))


def bez_d(p, t):
    u = 1 - t
    a, b, c, d = p
    return tuple(3 * (u * u * (b[i] - a[i]) + 2 * u * t * (c[i] - b[i]) + t * t * (d[i] - c[i])) for i in range(2))


# ------------------------------------------------------------------ document + stamp frame
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add("<defs><style>" + ff("Poppins", "Poppins800.woff2") + ".pp{font-family:'Poppins',sans-serif;font-weight:800}</style>")
add('<clipPath id="art"><rect x="70" y="70" width="1780" height="940"/></clipPath>')
add('<pattern id="gravel" width="22" height="22" patternUnits="userSpaceOnUse">'
    '<rect width="22" height="22" fill="#D9D3C7"/><circle cx="5" cy="6" r="3" fill="#A9A296"/><circle cx="16" cy="15" r="2.4" fill="#8E877B"/>'
    '<circle cx="15" cy="4" r="1.6" fill="#FFFFFF"/></pattern>')
add(f'<pattern id="tone" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="3" fill="{INK}" opacity="0.35"/></pattern>')
add(f'<pattern id="strata" width="60" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(-18)">'
    f'<rect width="60" height="26" fill="{TERRA_L}"/><path d="M0,20 L60,20" stroke="{TERRA}" stroke-width="5"/>'
    f'<path d="M10,8 L34,8" stroke="{TERRA}" stroke-width="4" stroke-linecap="round"/></pattern>')
add("</defs>")

add(f'<rect width="{W}" height="{H}" fill="{FRAME}"/>')
add(f'<rect x="44" y="44" width="{W-88}" height="{H-88}" fill="{WHITE}"/>')
for x in range(44, W - 43, 30):
    add(f'<circle cx="{x}" cy="44" r="10" fill="{FRAME}"/><circle cx="{x}" cy="{H-44}" r="10" fill="{FRAME}"/>')
for y in range(44, H - 43, 30):
    add(f'<circle cx="44" cy="{y}" r="10" fill="{FRAME}"/><circle cx="{W-44}" cy="{y}" r="10" fill="{FRAME}"/>')

add('<g clip-path="url(#art)">')
add(f'<rect x="70" y="70" width="1780" height="940" fill="{YELLOW}"/>')
S = 1780 / 1920
add(f'<g transform="translate(70,{70 - (1080*S - 940)/2:.1f}) scale({S:.4f})">')

# ------------------------------------------------------------------ background
add(f'<rect width="{W}" height="{H}" fill="{YELLOW}"/>')
# distant forested hills (centre)
add(f'<path d="M980,600 Q1030,330 1140,300 Q1240,280 1330,330 L1330,600Z" fill="{G2}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<path d="M1000,600 Q1060,420 1160,400 Q1260,390 1320,430 L1320,600Z" fill="{G1}" stroke="{INK}" stroke-width="4"/>')
for cx, cy, r in [(1080, 380, 26), (1150, 340, 30), (1230, 350, 24), (1110, 450, 22), (1260, 440, 26)]:
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{G3}" opacity="0.55"/>')

# cliff
cliff = [(1050, 640), (1170, 430), (1290, 300), (1400, 235), (1560, 170), (1720, 120), (1920, 50), (1920, 820), (1340, 830)]
poly(cliff, "url(#strata)")
for pts in [[(1150, 520), (1230, 600), (1290, 760)], [(1450, 380), (1500, 520), (1470, 700)], [(1650, 600), (1720, 720)], [(1820, 640), (1870, 780)]]:
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    add(f'<path d="{d}" fill="none" stroke="{TERRA}" stroke-width="7" stroke-linecap="round"/>')
add(f'<path d="M1060,640 L1180,440 L1300,320 L1330,700 L1340,830Z" fill="url(#tone)"/>')

# ghat road with barrier blocks
ROADP = ((1395, 232), (1640, 215), (1880, 300), (1820, 420))
ROADQ = ((1820, 420), (1770, 500), (1640, 520), (1960, 610))
rd = "M1395,232 C1640,215 1880,300 1820,420 C1770,500 1640,520 1960,610"
add(f'<path d="{rd}" fill="none" stroke="{INK}" stroke-width="98" stroke-linecap="round"/>')
add(f'<path d="{rd}" fill="none" stroke="{ROAD}" stroke-width="86" stroke-linecap="round"/>')
add(f'<path d="{rd}" fill="none" stroke="{WHITE}" stroke-width="5" stroke-dasharray="1 0" transform="translate(0,0)" opacity="0"/>')
# white edge line on the inner side
add(f'<path d="M1395,262 C1620,248 1830,320 1785,415 C1745,485 1620,540 1960,640" fill="none" stroke="{WHITE}" stroke-width="5"/>')
# barrier blocks on the outer edge
for seg in (ROADP, ROADQ):
    for i in range(14):
        t = (i + 0.5) / 14
        x, y = bez(seg, t)
        dx, dy = bez_d(seg, t)
        n = math.hypot(dx, dy)
        nx, ny = -dy / n, dx / n  # left normal
        if seg is ROADP:
            nx, ny = -nx, -ny
        bx, by = x + nx * 52, y + ny * 52
        ang = math.degrees(math.atan2(dy, dx))
        add(f'<rect x="-15" y="-11" width="30" height="22" rx="3" fill="{WHITE}" stroke="{INK}" stroke-width="4" '
            f'transform="translate({bx:.0f},{by:.0f}) rotate({ang:.0f})"/>')

# dry grass tufts and shrubs on the cliff
def tuft(x, y, s, col):
    add(f'<path d="M{x-24*s},{y} L{x-14*s},{y-34*s} L{x-6*s},{y-8*s} L{x},{y-44*s} L{x+7*s},{y-8*s} L{x+16*s},{y-32*s} L{x+24*s},{y}Z" '
        f'fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')

for x, y, s in [(1230, 470, 1.1), (1330, 380, 1.0), (1420, 600, 1.3), (1500, 330, 1.0), (1560, 470, 1.2), (1620, 640, 1.3),
                (1700, 560, 1.1), (1760, 700, 1.4), (1850, 640, 1.2), (1880, 800, 1.3), (1400, 790, 1.4), (1550, 790, 1.2),
                (1660, 330, 1.0), (1880, 470, 1.0), (1300, 560, 1.0)]:
    tuft(x, y, s, random.choice([LIME, "#F2B33D", LIME]))

def shrub(cx, cy, r):
    for dx, dy, k, col in [(-0.5, 0.2, 0.6, G2), (0.5, 0.2, 0.6, G2), (0, -0.2, 0.75, G1)]:
        add(f'<circle cx="{cx+dx*r:.0f}" cy="{cy+dy*r:.0f}" r="{k*r:.0f}" fill="{col}" stroke="{INK}" stroke-width="4"/>')

for cx, cy, r in [(1330, 245, 34), (1545, 175, 36), (1690, 125, 34), (1600, 150, 28), (1210, 410, 26), (1440, 690, 34),
                  (1580, 720, 30), (1850, 900, 30), (1900, 700, 28)]:
    shrub(cx, cy, r)

# gravel ground
poly([(250, 830), (1920, 800), (1920, 1080), (250, 1080)], "url(#gravel)", sw=0)
add(f'<line x1="250" y1="830" x2="1920" y2="800" stroke="{INK}" stroke-width="{SW}"/>')
for x, y in [(1520, 815), (1660, 812), (1780, 815), (1880, 820)]:
    add(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="12" fill="#B9B2A6" stroke="{INK}" stroke-width="4"/>')
# truck shadow
add(f'<path d="M330,1000 L1180,960 L1250,1010 L330,1080Z" fill="{INK}" opacity="0.28"/>')

# ------------------------------------------------------------------ steel coils
def coil(fx, fy, rx, ry, length, hrx, hry):
    bx = fx - length
    add(f'<path d="M{fx},{fy-ry} L{bx},{fy-ry} A{rx},{ry} 0 0 0 {bx},{fy+ry} L{fx},{fy+ry}Z" fill="{STEEL}" stroke="{INK}" stroke-width="{SW}"/>')
    # top shade band and highlight
    add(f'<path d="M{fx},{fy-ry+18} L{bx},{fy-ry+18}" stroke="{STEEL_L}" stroke-width="16"/>')
    add(f'<path d="M{fx},{fy+ry-30} L{bx},{fy+ry-30}" stroke="{STEEL_D}" stroke-width="40" opacity="0.6"/>')
    add(f'<ellipse cx="{fx}" cy="{fy}" rx="{rx}" ry="{ry}" fill="{STEEL_L}" stroke="{INK}" stroke-width="{SW}"/>')
    for k in (0.88, 0.76, 0.64, 0.52):
        add(f'<ellipse cx="{fx + (1-k)*hrx*0.25:.0f}" cy="{fy}" rx="{rx*k:.0f}" ry="{ry*k:.0f}" fill="none" stroke="{STEEL}" stroke-width="3"/>')
    add(f'<ellipse cx="{fx+hrx*0.18:.0f}" cy="{fy+8}" rx="{hrx}" ry="{hry}" fill="#2F343C" stroke="{INK}" stroke-width="{SW}"/>')
    add(f'<ellipse cx="{fx+hrx*0.45:.0f}" cy="{fy+14}" rx="{hrx*0.62:.0f}" ry="{hry*0.8:.0f}" fill="#4A515C"/>')


coil(975, 460, 95, 170, 170, 40, 72)
coil(765, 400, 122, 215, 200, 52, 92)
coil(460, 330, 160, 265, 230, 70, 122)

# wooden blocks
for pts in [[(258, 520), (410, 512), (420, 585), (262, 590)], [(560, 548), (622, 545), (626, 600), (562, 604)],
            [(628, 560), (752, 556), (756, 612), (630, 616)], [(838, 582), (980, 578), (984, 628), (840, 632)]]:
    poly(pts, WOOD)
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pts
    add(f'<path d="M{x1+10},{y1+20} L{x2-12},{y2+20}" stroke="{WOOD_D}" stroke-width="4"/>')

# ------------------------------------------------------------------ truck bed
poly([(265, 572), (1345, 646), (1345, 762), (265, 800)], ORANGE)
poly([(265, 572), (1345, 646), (1345, 664), (265, 594)], ORANGE_D, sw=4)
for i in range(1, 12):
    t = i / 12
    x = 265 + t * 1080
    ytop = 594 + t * 70
    ybot = 800 - t * 38
    add(f'<line x1="{x:.0f}" y1="{ytop:.0f}" x2="{x:.0f}" y2="{ybot:.0f}" stroke="{ORANGE_D}" stroke-width="7"/>')
add(f'<path d="M265,700 L1345,708" stroke="{ORANGE_D}" stroke-width="5"/>')
# lower toolbox and chassis
poly([(370, 800), (895, 782), (895, 905), (370, 940)], ORANGE)
add(f'<path d="M640,792 L640,922" stroke="{ORANGE_D}" stroke-width="6"/>')
poly([(300, 800), (1345, 762), (1345, 785), (300, 825)], "#2B2B30", sw=4)

def wheel(cx, cy, r):
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2B2B30" stroke="{INK}" stroke-width="{SW}"/>')
    for k in range(16):
        a = 2 * math.pi * k / 16
        add(f'<line x1="{cx+r*0.82*math.cos(a):.0f}" y1="{cy+r*0.82*math.sin(a):.0f}" x2="{cx+r*0.97*math.cos(a):.0f}" '
            f'y2="{cy+r*0.97*math.sin(a):.0f}" stroke="#55555C" stroke-width="5"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r*0.55:.0f}" fill="{STEEL_L}" stroke="{INK}" stroke-width="5"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r*0.22:.0f}" fill="{STEEL_D}" stroke="{INK}" stroke-width="4"/>')
    for k in range(8):
        a = 2 * math.pi * k / 8
        add(f'<circle cx="{cx+r*0.36*math.cos(a):.0f}" cy="{cy+r*0.36*math.sin(a):.0f}" r="5" fill="{INK}"/>')

wheel(1110, 888, 102)
wheel(990, 905, 116)

# ------------------------------------------------------------------ cab
poly([(-20, -20), (215, -20), (228, 560), (275, 600), (275, 1010), (-20, 1010)], ORANGE)
poly([(-20, 70), (182, 86), (198, 395), (-20, 412)], "#2F343C")
add(f'<path d="M30,120 L120,330 M70,105 L160,300" stroke="{STEEL}" stroke-width="10" opacity="0.6"/>')
add(f'<path d="M40,110 L105,118 L112,140" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
add(f'<path d="M100,420 L104,460 L60,470" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
add(f'<rect x="70" y="140" width="84" height="190" rx="18" fill="#2F343C" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<rect x="178" y="518" width="30" height="46" rx="6" fill="#2F343C" stroke="{INK}" stroke-width="5"/>')
add(f'<path d="M-20,640 L250,640" stroke="{ORANGE_D}" stroke-width="7"/>')
add(f'<path d="M60,1010 L60,850 Q60,690 200,680 Q330,690 345,850 L345,1010Z" fill="#2B2B30" stroke="{INK}" stroke-width="{SW}"/>')
wheel(200, 970, 135)

# ------------------------------------------------------------------ chains + binder
def chain(d):
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
    add(f'<path d="{d}" fill="none" stroke="#8A9099" stroke-width="11" stroke-dasharray="15 9" stroke-linecap="round"/>')
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="15 9" stroke-dashoffset="-12" stroke-linecap="round"/>')

chain("M330,10 C420,110 470,250 520,420 L600,660")
chain("M600,165 C700,215 760,330 800,450 L908,705")
chain("M860,268 C930,300 970,380 1000,470 L1058,612")
add(f'<rect x="580" y="630" width="34" height="40" rx="8" fill="{STEEL}" stroke="{INK}" stroke-width="5"/>')
add(f'<rect x="900" y="688" width="44" height="84" rx="10" fill="{STEEL}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<path d="M928,718 L1122,586" stroke="{INK}" stroke-width="24" stroke-linecap="round"/>')
add(f'<path d="M928,718 L1122,586" stroke="{STEEL_L}" stroke-width="13" stroke-linecap="round"/>')

# ------------------------------------------------------------------ worker
limb([(1300, 770), (1385, 880), (1445, 1000)], BLUE_D, 66)   # back leg
limb([(1250, 775), (1215, 890), (1180, 1005)], BLUE_D, 66)   # front leg
add(f'<path d="M1150,1000 L1225,996 Q1240,1040 1220,1044 L1120,1044 Q1112,1012 1150,1000Z" fill="#2B2B30" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<path d="M1415,990 L1475,992 Q1490,1035 1470,1040 L1385,1040 Q1378,1004 1415,990Z" fill="#2B2B30" stroke="{INK}" stroke-width="{SW}"/>')
# torso
add(f'<path d="M1160,590 Q1230,560 1305,585 Q1345,660 1345,765 L1215,780 Q1190,690 1160,590Z" fill="{BLUE}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<path d="M1300,600 Q1335,670 1335,760 L1290,764 Q1295,680 1280,610Z" fill="{BLUE_D}"/>')
add(f'<path d="M1210,700 L1340,692" stroke="{INK}" stroke-width="5"/>')
# arms
limb([(1255, 610), (1205, 650), (1132, 600)], BLUE, 44)      # back arm
limb([(1195, 610), (1160, 655), (1098, 612)], BLUE, 46)      # front arm
for hx, hy in [(1128, 596), (1095, 606)]:
    add(f'<circle cx="{hx}" cy="{hy}" r="20" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>')
# head (profile facing left)
add(f'<path d="M1185,575 L1205,575 L1210,600 L1182,604Z" fill="{SKIN_D}" stroke="{INK}" stroke-width="5"/>')
add(f'<path d="M1150,520 Q1150,490 1185,486 Q1225,488 1226,528 Q1226,568 1196,582 Q1168,586 1158,566 L1150,552 L1158,546 Z" fill="{SKIN}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<path d="M1160,552 Q1180,588 1212,568 Q1222,548 1218,532 L1200,540 Q1185,560 1166,548Z" fill="#2B2B30"/>')
add(f'<path d="M1146,522 Q1150,478 1190,474 Q1236,476 1232,528 L1214,524 Q1206,504 1184,502 Q1160,504 1156,524Z" fill="{INK}"/>')
add(f'<ellipse cx="1206" cy="532" rx="9" ry="13" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>')
add(f'<path d="M1160,524 L1176,522" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
add(f'<ellipse cx="1176" cy="540" rx="9" ry="6" fill="{PINK}" opacity="0.85"/>')

add("</g>")  # scene

# ------------------------------------------------------------------ ECHO badge (kept from the original)
add(f'<rect x="1610" y="92" width="214" height="82" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>')
add(f'<text x="1632" y="155" class="pp" font-size="58" fill="{ECHO_ORANGE}" letter-spacing="1">ECH</text>')
cx, cy = 1778, 133
for r, col in [(28, ECHO_ORANGE), (21, ECHO_NAVY), (14, ECHO_ORANGE), (7, ECHO_NAVY)]:
    add(f'<path d="M{cx-r},{cy} A{r},{r} 0 1 1 {cx+r*0.2:.1f},{cy+r*0.98:.1f}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')

add("</g></svg>")
open(os.path.join(HERE, "echo_truck_cover.svg"), "w").write("\n".join(o))
print("ok")
