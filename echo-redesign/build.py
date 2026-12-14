"""Builds the ECHO 'Bounce, not a bottom' cover in the city-map-poster structure.

Run: python3 build.py <fonts_dir>   -> writes echo_bounce_cover.svg next to this file.
"""
import base64, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fonts")
random.seed(7)

W, H = 1920, 1080
NAVY, ORANGE = "#043B72", "#F58220"
YELLOW, YELLOW2 = "#FFD21E", "#FFC21A"
G1, G2, G3, LIME = "#2BB24C", "#178A3A", "#0B5E2A", "#B6E33A"
PINK, MAGENTA, RED, CYAN = "#F47EB6", "#E8338A", "#E8312A", "#3FC8F0"
ROAD, INK, WHITE = "#4A4A52", "#111111", "#FFFFFF"
SW = 6  # main outline weight

out = []
add = out.append


def font_face(name, file):
    data = base64.b64encode(open(os.path.join(FONTS, file), "rb").read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{data}) format('woff2');}}"


def star(cx, cy, r_out, r_in, n, jitter=0.0, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + math.pi * i / n
        r = r_out if i % 2 == 0 else r_in
        if jitter and i % 2 == 0:
            r *= 1 + random.uniform(-jitter, jitter)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def sparkle(x, y, s, fill=WHITE):
    p = f"M{x},{y-s} Q{x},{y} {x+s*0.8},{y} Q{x},{y} {x},{y+s} Q{x},{y} {x-s*0.8},{y} Q{x},{y} {x},{y-s}Z"
    add(f'<path d="{p}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')


def spiky_leaf(x, y, s, rot, fill=RED):
    add(f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
        f'<path d="M0,0 L18,-40 L10,-38 L26,-80 L4,-46 L-2,-58 Z" fill="{fill}" stroke="{INK}" stroke-width="{3/s:.1f}" stroke-linejoin="round"/></g>')


def blossom(cx, cy, r, n=9):
    # cluster of scalloped pink blobs
    for i in range(n):
        a = random.uniform(0, 2 * math.pi)
        d = random.uniform(0, r * 0.75)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.7
        rr = random.uniform(r * 0.35, r * 0.55)
        col = random.choice([PINK, PINK, MAGENTA, "#F9A8CF"])
        add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{col}" stroke="{INK}" stroke-width="4"/>')
    for _ in range(10):
        a = random.uniform(0, 2 * math.pi); d = random.uniform(0, r)
        add(f'<circle cx="{cx + d*math.cos(a):.0f}" cy="{cy + d*math.sin(a)*0.7:.0f}" r="4" fill="{WHITE}"/>')


def tree_clump(cx, cy, r):
    for dx, dy, k, col in [(-0.6, 0.15, 0.6, G2), (0.55, 0.2, 0.62, G2), (0, -0.1, 0.8, G1), (-0.25, 0.3, 0.5, G1), (0.3, -0.35, 0.45, LIME)]:
        add(f'<circle cx="{cx+dx*r:.0f}" cy="{cy+dy*r:.0f}" r="{k*r:.0f}" fill="{col}" stroke="{INK}" stroke-width="5"/>')


# ---------------------------------------------------------------- road geometry
ROAD_D = "M-40,560 C220,470 380,330 560,330 C780,330 860,800 1100,800 C1350,800 1580,600 1960,590"


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def bez_d(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(3 * (u * u * (b - a) + 2 * u * t * (c - b) + t * t * (d - c)) for a, b, c, d in zip(p0, p1, p2, p3))


SEG3 = ((1100, 800), (1350, 800), (1580, 600), (1960, 590))

# ---------------------------------------------------------------- document
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add("<defs><style>" + font_face("Luckiest Guy", "LuckiestGuy.woff2") + font_face("Lobster", "Lobster.woff2") +
    ".lg{font-family:'Luckiest Guy',sans-serif}.lb{font-family:'Lobster',cursive}</style>")
add('<clipPath id="art"><rect x="70" y="70" width="1780" height="940"/></clipPath>')
add(f'<pattern id="halftone" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="4.2" fill="{INK}"/></pattern>')
add(f'<pattern id="halfwhite" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="3.6" fill="{WHITE}"/></pattern>')
add(f'<pattern id="zig" width="40" height="24" patternUnits="userSpaceOnUse"><rect width="40" height="24" fill="{G2}"/>'
    f'<polyline points="0,18 10,6 20,18 30,6 40,18" fill="none" stroke="{LIME}" stroke-width="4"/></pattern>')
add(f'<pattern id="chev" width="30" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="30" height="30" fill="{G1}"/>'
    f'<rect width="30" height="9" fill="{G3}"/></pattern>')
add(f'<pattern id="checker" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="{WHITE}"/>'
    f'<rect width="22" height="22" fill="{INK}"/><rect x="22" y="22" width="22" height="22" fill="{INK}"/></pattern>')
add("</defs>")

# outer navy frame + perforated stamp
add(f'<rect width="{W}" height="{H}" fill="{NAVY}"/>')
add(f'<rect x="44" y="44" width="{W-88}" height="{H-88}" fill="{WHITE}"/>')
step = 30
for x in range(44, W - 43, step):
    add(f'<circle cx="{x}" cy="44" r="10" fill="{NAVY}"/><circle cx="{x}" cy="{H-44}" r="10" fill="{NAVY}"/>')
for y in range(44, H - 43, step):
    add(f'<circle cx="44" cy="{y}" r="10" fill="{NAVY}"/><circle cx="{W-44}" cy="{y}" r="10" fill="{NAVY}"/>')

add('<g clip-path="url(#art)">')
add(f'<rect x="70" y="70" width="1780" height="940" fill="{YELLOW}"/>')

# --- monochrome skyline (variant B background)
random.seed(3)
x = 60
while x < 1880:
    w = random.randint(70, 130); h = random.randint(140, 330)
    top = 470 - h
    add(f'<g opacity="0.9"><rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{YELLOW2}" stroke="#E8961C" stroke-width="3"/>'
        f'<polygon points="{x},{top} {x+16},{top-12} {x+w+16},{top-12} {x+w},{top}" fill="#FFE07A" stroke="#E8961C" stroke-width="3"/>'
        f'<polygon points="{x+w},{top} {x+w+16},{top-12} {x+w+16},{top+h-12} {x+w},{top+h}" fill="#F2A91F" stroke="#E8961C" stroke-width="3"/>')
    for wy in range(top + 22, top + h - 10, 30):
        add(f'<line x1="{x+12}" y1="{wy}" x2="{x+w-12}" y2="{wy}" stroke="#E8961C" stroke-width="3"/>')
    add("</g>")
    x += w + random.randint(10, 40)
random.seed(7)
# soft clouds
for cx, cy, s in [(300, 150, 1.0), (1180, 120, 1.2), (1700, 200, 0.9)]:
    add(f'<g transform="translate({cx},{cy}) scale({s})" fill="#FFF3C4">'
        '<circle cx="-60" cy="10" r="38"/><circle cx="0" cy="-10" r="52"/><circle cx="60" cy="8" r="40"/><rect x="-98" y="10" width="196" height="38" rx="19"/></g>')

# white sun disc behind the earlier high
add(f'<circle cx="560" cy="300" r="150" fill="{WHITE}"/>')
# birds
for bx, by in [(720, 170), (760, 150), (800, 180), (690, 200)]:
    add(f'<path d="M{bx-14},{by} Q{bx-7},{by-10} {bx},{by} Q{bx+7},{by-10} {bx+14},{by}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')

# --- land below the road
land = ROAD_D + " L1960,1100 L-40,1100 Z"
add(f'<path d="{land}" fill="{G1}" stroke="{INK}" stroke-width="{SW}"/>')
# patterned fields inside the land
add(f'<path d="M560,420 C700,430 820,700 980,880 L980,1040 L300,1040 C340,860 420,520 560,420Z" fill="url(#zig)" stroke="{INK}" stroke-width="5"/>')
add(f'<path d="M1250,880 C1400,760 1600,700 1880,700 L1880,1040 L1200,1040Z" fill="url(#chev)" stroke="{INK}" stroke-width="5"/>')
# checker disc at the dip (the 'fast turnaround' motif)
add(f'<circle cx="1100" cy="965" r="120" fill="url(#checker)" stroke="{INK}" stroke-width="{SW}"/>')
# halftone patches
add(f'<circle cx="230" cy="900" r="110" fill="url(#halftone)" opacity="0.55"/>')
add(f'<circle cx="1640" cy="380" r="120" fill="url(#halfwhite)" opacity="0.8"/>')
# hills behind the road on the left (patterned), drawn before road so the road sits on top
add(f'<path d="M-40,560 C120,470 240,420 330,400 C250,380 120,400 -40,430Z" fill="{G2}" stroke="{INK}" stroke-width="5"/>')

# --- the road (the week's journey)
add(f'<path d="{ROAD_D}" fill="none" stroke="{INK}" stroke-width="112" stroke-linecap="butt"/>')
add(f'<path d="{ROAD_D}" fill="none" stroke="{WHITE}" stroke-width="100"/>')
add(f'<path d="{ROAD_D}" fill="none" stroke="{ROAD}" stroke-width="86"/>')
add(f'<path d="{ROAD_D}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-dasharray="38 30"/>')

# tree clumps and blossom framing
tree_clump(140, 1000, 90)
tree_clump(1780, 1010, 80)
tree_clump(900, 470, 55)
tree_clump(330, 640, 70)
add(f'<circle cx="520" cy="560" r="70" fill="url(#halfwhite)" opacity="0.9"/>')
blossom(130, 110, 120)
blossom(1800, 100, 110)
add(f'<path d="M70,230 Q140,170 210,120 M150,180 Q190,200 250,190" fill="none" stroke="#7A1F2B" stroke-width="10" stroke-linecap="round"/>')
add(f'<path d="M1850,210 Q1790,160 1730,130" fill="none" stroke="#7A1F2B" stroke-width="10" stroke-linecap="round"/>')

# --- milestone at the earlier high (plain painted stone, Indian highway style)
def milestone(x, y, s):
    add(f'<g transform="translate({x},{y}) scale({s})">'
        f'<path d="M-40,0 L-40,-80 A40,40 0 0 1 40,-80 L40,0Z" fill="{WHITE}" stroke="{INK}" stroke-width="{SW}"/>'
        f'<path d="M-40,-80 A40,40 0 0 1 40,-80 L40,-70 L-40,-70Z" fill="{ORANGE}" stroke="{INK}" stroke-width="{SW}"/>'
        f'<rect x="-6" y="-70" width="46" height="70" fill="#D9D9D9"/>'
        f'<path d="M-40,0 L-40,-80 A40,40 0 0 1 40,-80 L40,0Z" fill="none" stroke="{INK}" stroke-width="{SW}"/>'
        f'<rect x="-52" y="-6" width="104" height="14" rx="4" fill="#B9B9B9" stroke="{INK}" stroke-width="{SW}"/></g>')

milestone(600, 268, 1.0)
# flag on the crest: the earlier high
add(f'<line x1="470" y1="300" x2="470" y2="170" stroke="{INK}" stroke-width="7"/>')
add(f'<path d="M470,172 L545,192 L470,214Z" fill="{ORANGE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')

# --- auto rickshaw climbing back up
t = 0.37
px, py = bez(*SEG3, t)
dx, dy = bez_d(*SEG3, t)
ang = math.degrees(math.atan2(dy, dx))
# swoosh trail behind it, following the slope
add(f'<g transform="translate({px:.0f},{py:.0f}) rotate({ang:.1f})">')
add(f'<path d="M-150,-140 Q-300,-190 -470,-160 Q-330,-142 -150,-96Z" fill="{WHITE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
add(f'<path d="M-160,-195 Q-250,-215 -330,-200" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
# auto body (local coords: wheels touch y=0, facing right)
add(f'<g transform="translate(0,-34)" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round">')
add(f'<path d="M-140,-60 L-140,-175 Q-140,-235 -60,-240 L70,-240 Q95,-238 100,-215 L105,-175 Z" fill="{NAVY}"/>')            # canopy
add(f'<path d="M-140,-175 L-140,-40 L40,-40 L40,-175Z" fill="{ORANGE}"/>')                                                       # rear body
add(f'<path d="M-122,-160 L-30,-160 L-30,-95 L-122,-95Z" fill="#FFE7C2"/>')                                                       # side opening
add(f'<path d="M40,-175 L105,-175 Q150,-120 150,-60 L150,-40 L40,-40Z" fill="{ORANGE}"/>')                                       # nose
add(f'<path d="M52,-232 L96,-232 L104,-178 L52,-178Z" fill="{CYAN}"/>')                                                           # windscreen
add(f'<path d="M62,-224 L72,-186 M78,-224 L88,-186" stroke="{WHITE}" stroke-width="6"/>')
add(f'<rect x="-140" y="-70" width="290" height="16" fill="{NAVY}"/>')                                                             # stripe
add(f'<circle cx="138" cy="-102" r="13" fill="#FFF6B0"/>')                                                                         # headlight
add(f'<path d="M150,-50 L172,-50 L172,-38 L150,-38Z" fill="#9A9A9A"/>')
for wx, r in [(-95, 36), (115, 32)]:
    add(f'<circle cx="{wx}" cy="0" r="{r}" fill="{INK}"/><circle cx="{wx}" cy="0" r="{r*0.42:.0f}" fill="#BDBDBD"/>')
add("</g></g>")

# --- stickers
# hero title burst (ECHO) top-right over the skyline
add(f'<polygon points="{star(1470, 250, 205, 150, 14, 0.12, 0.1)}" fill="{CYAN}" stroke="{INK}" stroke-width="{SW}" transform="translate(14,14)"/>')
add(f'<polygon points="{star(1470, 250, 205, 150, 14, 0.12, 0.1)}" fill="{MAGENTA}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<g transform="rotate(-8 1470 250)">')
for i in range(12, 0, -2):  # 3D extrusion
    add(f'<text x="{1470+i}" y="{292+i}" text-anchor="middle" class="lg" font-size="150" fill="{INK}">ECHO</text>')
add(f'<text x="1470" y="292" text-anchor="middle" class="lg" font-size="150" fill="{WHITE}" stroke="{INK}" stroke-width="6" paint-order="stroke">ECHO</text>')
add(f'<text x="1470" y="345" text-anchor="middle" class="lb" font-size="44" fill="{YELLOW}" stroke="{INK}" stroke-width="8" paint-order="stroke">this week</text>')
add("</g>")

# "Bounce Back!!" over the climbing auto
add(f'<g transform="rotate(-12 1060 500)">')
add(f'<polygon points="{star(1060, 500, 125, 92, 12, 0.15)}" fill="{RED}" stroke="{INK}" stroke-width="{SW}"/>')
add(f'<text x="1066" y="486" text-anchor="middle" class="lb" font-size="66" fill="{INK}">Bounce</text>')
add(f'<text x="1060" y="480" text-anchor="middle" class="lb" font-size="66" fill="{WHITE}" stroke="{INK}" stroke-width="5" paint-order="stroke">Bounce</text>')
add(f'<text x="1066" y="552" text-anchor="middle" class="lb" font-size="66" fill="{INK}">Back!!</text>')
add(f'<text x="1060" y="546" text-anchor="middle" class="lb" font-size="66" fill="{WHITE}" stroke="{INK}" stroke-width="5" paint-order="stroke">Back!!</text>')
add("</g>")

# speech bubble at the crest: still below the earlier high
add(f'<g transform="rotate(-6 300 250)">')
add(f'<path d="M150,190 Q150,140 300,140 Q450,140 450,215 Q450,290 300,290 L330,330 L265,290 Q150,290 150,215Z" fill="{WHITE}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
add(f'<text x="300" y="208" text-anchor="middle" class="lg" font-size="40" fill="{INK}">PEAK ABHI</text>')
add(f'<text x="300" y="256" text-anchor="middle" class="lg" font-size="40" fill="{ORANGE}" stroke="{INK}" stroke-width="2">DOOR HAI!</text>')
add("</g>")

# little burst at the dip
add(f'<polygon points="{star(860, 690, 92, 66, 11, 0.12)}" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>')
add(f'<text x="860" y="706" text-anchor="middle" class="lg" font-size="36" fill="{INK}" transform="rotate(-10 860 690)">PHEW!</text>')

# energy bits
for x, y, s in [(1230, 560, 22), (1310, 640, 14), (700, 400, 18), (1700, 520, 16), (980, 620, 14), (420, 330, 14)]:
    sparkle(x, y, s)
for x, y, s, r in [(190, 640, 0.9, 20), (1620, 700, 0.7, -10), (360, 520, 0.8, -30), (1760, 640, 0.9, 15)]:
    spiky_leaf(x, y, s, r)

add("</g>")  # clip
add("</svg>")

open(os.path.join(HERE, "echo_bounce_cover.svg"), "w").write("\n".join(out))
print("ok")
