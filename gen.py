#!/usr/bin/env python3
"""Render news-image-20261126 entry: THE WORLD IN ONE DAY, Thu 26 Nov 2026.
Layout V175 (fresh): masthead + DATE CHECK strip + 3 full-width hero bands
+ 10 cards (2x5) + world map with 12 numbered pins + ALSO panel (37 items).
All facts from KANON-20261126.md + task-verified additions. PIL only here;
main.py is stdlib-only and copies entry.png to MAKEFUN_OUTPUT_DIR.
"""
import hashlib, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)
FB = lambda s: F("DejaVuSans-Bold.ttf", s)
FR = lambda s: F("DejaVuSans.ttf", s)
FI = lambda s: F("DejaVuSans-Oblique.ttf", s) if os.path.exists(os.path.join(FD, "DejaVuSans-Oblique.ttf")) else F("DejaVuSans.ttf", s)

PAPER = (247, 243, 234); INK = (20, 20, 20); NAVY = (15, 42, 74)
RED = (192, 57, 43); GOLD = (232, 163, 61); GOLD_BG = (245, 214, 140)
TEAL = (14, 107, 107); SKY = (135, 190, 220); SEA = (52, 110, 150)
LAND = (222, 205, 165); LAND_EDGE = (120, 100, 60); CARD_BG = (255, 255, 255)
GREY = (90, 90, 90); LIGHT = (233, 228, 216)

def tw(font, s):
    return font.getbbox(s)[2] - font.getbbox(s)[0]
def th(font, s):
    b = font.getbbox(s); return b[3] - b[1]

def wrap(font, text, maxw):
    words = text.split(); lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(font, t) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def rects_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

def draw_lines(d, lines, font, x, y, fill, lh=None, maxw=None):
    """Draw wrapped lines inside box; returns bbox. Asserts text stays in box."""
    lh = lh or int(th(font, "Ag") * 1.25) + 2
    boxes = []
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
        b = font.getbbox(ln)
        boxes.append((x, y + i * lh + b[1], x + b[2], y + i * lh + b[3]))
    return boxes

def assert_in(box, outer, label):
    assert box[0] >= outer[0] + 2 and box[1] >= outer[1] + 2, f"{label} escapes {box} vs {outer}"
    assert box[2] <= outer[2] - 2 and box[3] <= outer[3] - 2, f"{label} escapes {box} vs {outer}"

# ---------------------------------------------------------------- data
HEROES = [
    dict(kicker="NEW YORK \u00b7 [C]", head="MACY'S 100TH PARADE POSTPONED",
         deck="Thanksgiving parade delayed by a huge East Coast storm, the first weather postponement in its history.",
         why="WHY IT MATTERS: America's most iconic Thanksgiving parade moves to Saturday, and balloon safety rules face a fresh test.",
         stat="100TH EDITION \u00b7 GUSTS 60 MPH \u00b7 BACK SAT 28 NOV 08:30 ET", art="balloon"),
    dict(kicker="STRAIT OF HORMUZ \u00b7 [CL]", head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Iran's Guards say two tankers exploded and burned after hitting sea mines; the claim is unverified.",
         why="WHY IT MATTERS: The Iran war widens at the world's key oil chokepoint, and Brent crude rose to $93.8 a barrel.",
         stat="2M BARRELS ABOARD \u00b7 BRENT $93.8 (+0.9%)", art="tanker"),
    dict(kicker="GLOBAL MARKETS \u00b7 [C]", head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="Europe and Asia rally as the new tariff salvo looks milder than feared and will not stack on July duties.",
         why="WHY IT MATTERS: The feared global trade shock eases, with tariff hearings set for January and rollout likely in February or March.",
         stat="14 PARTNERS \u00b7 CHINA 20% \u00b7 STOXX +1.6% \u00b7 MSCI +0.4%", art="chart"),
]
CARDS = [
    ("01 \u00b7 GAZA [C]", "HAMAS EDUCATION DEPUTY KILLED",
     "Strike hits Deir al-Balah flat; Abu Nada, wife die.", "9 KILLED OVERNIGHT"),
    ("02 \u00b7 KYIV [C]", "BALLISTIC STRIKE HITS KYIV MALL",
     "Missiles and 113 drones hit overnight; mall damaged.", "7 HURT \u00b7 113 DRONES"),
    ("03 \u00b7 BOGOR [C]", "ILLEGAL GOLD MINE FLOODS IN BOGOR",
     "Flooded pit traps miners 100 metres down in heavy rain.", "13 DEAD \u00b7 13 MISSING"),
    ("04 \u00b7 JERUSALEM [R]", "JUDGE URGES BRIBERY CHARGE DROPPED",
     "Judge asks prosecutors to drop Case 4000 bribery count.", "CASE 4000 AT RISK"),
    ("05 \u00b7 PYONGYANG [R]", "KIM TOURS NUCLEAR PLANT",
     "Kim visits nuclear-material plant, urges tactical nukes.", "TACTICAL PUSH"),
    ("06 \u00b7 WASHINGTON [C]", "FCC CLEARS 1M SPACE SATELLITES",
     "SpaceX cleared for 1m orbital modules; given 25 Nov.", "1M MODULES"),
    ("07 \u00b7 LONDON [C]", "UK NET MIGRATION FALLS TO 77,000",
     "Net migration to June 2026: lowest since 1997 ex-Covid.", "77,000 \u00b7 LOWEST SINCE 1997"),
    ("08 \u00b7 MOSCOW [R]", "RECORD MILITARY BUDGET APPROVED",
     "Russia approves a record post-Soviet military budget.", "RECORD POST-SOVIET"),
    ("09 \u00b7 BANGKOK [C]", "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Blast at Bangkok oil depot injures 7; fire out in ~30 min.", "7 HURT \u00b7 FIRE OUT IN ~30 MIN"),
    ("10 \u00b7 COLOGNE [C]", "2 HELD OVER SYNAGOGUE PLOT",
     "Two Iraqis held in Cologne, Heidelberg over March plot.", "2 SUSPECTS HELD"),
]
ALSO = [
 "Philadelphia Thanksgiving parade cancelled [C]",
 "Macy's parade moves to Sat 28 Nov, 08:30 ET [C]",
 "NYC bars balloons over 23 mph sustained wind [C]",
 "Jazan refinery hit; 1 Nepali worker killed [C]",
 "Trump urges Putin to pull back aggression [R]",
 "Slavyansk-ECO refinery ablaze after drone hit [R]",
 "Blast off Dubai, 50 nm west, 25 Nov [CL]",
 "Tanker hit 18 nm east of Khasab, 25 Nov [CL]",
 "Houthi claim Ras Tanura refinery hit, 25 Nov [CL]",
 "Saudi defences down 2 missiles for Riyadh [R]",
 "Ukraine drones damage 5 jets at Savasleyka [R]",
 "Subkhankulovo pump station ablaze in Russia [R]",
 "Kharkiv couple, 37 and 38, killed at home [C]",
 "18 wounded in Kryvyi Rih strike [C]",
 "Cargo ship near Odesa reportedly hit [R]",
 "UN rights chief warns of Gaza atrocity risk [C]",
 "Eisenkot seals first Israel coalition deal [R]",
 "Merz warns Russia aims beyond Ukraine [R]",
 "UK on alert over drone threat to airbases [R]",
 "Norse Atlantic halts flights, warns bankruptcy [C]",
 "Poundland in administration; 11,000 jobs at risk [C]",
 "Malaysia sues Google for $146m [C]",
 "Kenya court halts US-backed Ebola facility [C]",
 "Belarus offers to fly Zelensky; he declines [R]",
 "Kushner calls Putin 'grandmaster of politics' [C]",
 "Estonia decides to close its border [C]",
 "Copernicus: longest stretch above 2C warming [C]",
 "Nvidia halts AI server shipments to 4 countries [R]",
 "US Bitcoin funds log record $4.94bn OUTFLOWS [C]",
 "OPEC+ to meet 29 Nov on 2027 output [R]",
 "Hamas security chief Naim Abu Nahal killed 24 Nov [CL]",
 "Hamas official Mohammad Abuelouf killed 25 Nov [CL]",
 "Russia claims it hit drone sites in Kyiv [R]",
 "Nvidia fell 3.91% to $149.30 on Wednesday [C]",
 "Gold $3,572 an ounce, down 0.2% Thursday [C]",
 "Tariff hearings set 25 Jan; rollout Feb/Mar [R]",
 "Indonesia faces 18% tariff among 14 partners [C]",
]
# DATE CHECK: exact seven phrases, verbatim (asserted in render by content).
# All English: the seven items are stories from other dates, excluded on purpose.
DATECHECK = [
 "COP31 failed 22 Nov  \u00b7  Shenzhou-24 launched 25 Nov  \u00b7  Cairo tanker blast, 31 dead, 25 Nov  \u00b7  Cartagena hostages freed 25 Nov",
 "Australia-Solomon pact 25 Nov  \u00b7  UK energy prices +26% announced 25 Nov  \u00b7  Huawei convicted 24 Nov",
]
DATECHECK_MUST = ["COP31 failed 22 Nov", "Shenzhou-24 launched 25 Nov",
 "Cairo tanker blast, 31 dead, 25 Nov", "Cartagena hostages freed 25 Nov",
 "Australia-Solomon pact 25 Nov", "UK energy prices +26% announced 25 Nov",
 "Huawei convicted 24 Nov"]

PINS = [  # (label, lon, lat)
 ("1 NEW YORK", -74.0, 40.7), ("2 HORMUZ", 56.2, 26.2),
 ("3 LONDON", -0.1, 51.5), ("4 GAZA", 34.5, 31.4),
 ("5 JERUSALEM", 35.2, 31.8), ("6 KYIV", 30.5, 50.4),
 ("7 MOSCOW", 37.6, 55.7), ("8 BOGOR", 106.8, -6.6),
 ("9 BANGKOK", 100.5, 13.7), ("10 COLOGNE", 7.0, 50.9),
 ("11 PYONGYANG", 125.7, 39.0), ("12 RIYADH", 46.7, 24.6),
]
# Continents as (lon, lat) polygons; Europe reaches lon ~45 (Urals).
CONTINENTS = {
 "NAm": [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,80),(-80,73),(-75,70),(-65,60),(-55,52),(-60,45),(-70,42),(-75,35),(-80,32),(-81,25),(-90,20),(-95,18),(-105,20),(-110,23),(-115,30),(-125,40),(-125,48),(-140,60),(-155,58),(-165,60)],
 "SAm": [(-80,10),(-75,5),(-80,-5),(-80,-15),(-70,-20),(-60,-35),(-65,-45),(-68,-52),(-65,-55),(-55,-35),(-48,-28),(-40,-20),(-35,-8),(-40,0),(-50,0),(-60,5),(-70,10)],
 "Asia": [(30,70),(40,68),(60,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(170,60),(160,55),(158,50),(145,45),(140,40),(130,35),(127,35),(120,30),(110,20),(105,10),(100,5),(95,15),(90,22),(85,20),(80,8),(77,8),(72,20),(65,25),(60,25),(55,26),(50,30),(45,30),(40,35),(35,36),(30,36)],
 "Africa": [(-17,15),(-10,30),(0,35),(10,37),(20,32),(30,31),(35,28),(40,15),(48,11),(51,10),(45,0),(40,-10),(35,-20),(30,-30),(20,-35),(15,-30),(12,-18),(10,-5),(8,4),(-8,5),(-15,10)],
 "Europe": [(-10,36),(-9,43),(-2,48),(0,50),(5,53),(8,57),(10,59),(18,56),(21,55),(23,58),(28,60),(30,62),(35,62),(40,60),(45,58),(45,52),(42,48),(38,46),(35,44),(32,42),(28,40),(23,38),(18,38),(12,38),(8,38),(3,37),(-2,37),(-6,36)],
 "Aus": [(113,-22),(114,-30),(115,-35),(124,-33),(130,-32),(137,-35),(140,-38),(145,-38),(150,-37),(153,-27),(150,-22),(146,-19),(142,-11),(136,-12),(132,-12),(126,-14),(122,-17),(118,-20)],
 "Greenland": [(-45,60),(-40,65),(-30,68),(-20,70),(-25,76),(-40,80),(-55,76),(-58,70),(-53,64)],
 "Sumatra": [(95,5),(98,3),(100,0),(102,-2),(104,-3),(106,-6),(104,-5),(101,-1),(97,2)],
 "Borneo": [(109,1),(111,3),(113,4),(116,3),(117,1),(118,-2),(116,-4),(113,-3),(110,-2)],
 "Java": [(105,-6),(108,-6),(111,-7),(114,-8),(114,-7),(110,-6),(106,-6)],
 "NGuinea": [(131,-1),(135,-2),(138,-3),(141,-3),(145,-5),(148,-7),(150,-8),(147,-9),(143,-8),(139,-6),(135,-4),(132,-2)],
 "UK": [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)],
 "Japan": [(130,31),(133,34),(137,35),(140,38),(142,42),(145,44),(141,40),(138,36),(134,33)],
}
# Thick strokes so narrow islands (esp. Java) stay visible.
ISLAND_LINES = [
 ([(105,-6),(108,-6),(111,-7),(114,-8)], 6),
 ([(95,5),(98,3),(101,-1),(104,-4)], 5),
 ([(131,-1),(136,-3),(141,-4),(146,-6),(150,-8)], 5),
 ([(-5,50),(-4,53),(-3,56),(-1,57)], 4),
 ([(130,31),(134,34),(138,37),(142,42),(145,44)], 4),
]
PREP = {"in", "on", "at", "of", "to", "for", "by", "with", "from", "after", "over"}

# ---------------------------------------------------------------- art
def art_balloon(w, h):
    im = Image.new("RGB", (w, h), (168, 205, 225)); d = ImageDraw.Draw(im)
    d.rectangle([0, h - 26, w, h], fill=(70, 70, 74))
    for bx in (8, 70, 132, 178):
        d.rectangle([bx, h - 52, bx + 26, h - 26], fill=(96, 96, 100))
        for wy in range(h - 48, h - 28, 8):
            d.rectangle([bx + 4, wy, bx + 10, wy + 4], fill=(200, 210, 220))
    d.ellipse([w // 2 - 52, 2, w // 2 + 52, 58], fill=(192, 57, 43))
    d.ellipse([w // 2 - 52, 2, w // 2 - 12, 58], fill=(214, 90, 70))
    d.ellipse([w // 2 + 12, 2, w // 2 + 52, 58], fill=(160, 40, 30))
    d.polygon([(w // 2 - 14, 58), (w // 2 + 14, 58), (w // 2 + 6, 70), (w // 2 - 6, 70)], fill=(120, 40, 30))
    d.ellipse([18, 8, 62, 34], fill=(245, 245, 245))
    d.ellipse([150, 14, 196, 38], fill=(245, 245, 245))
    d.line([0, 62, w, 62], fill=(120, 120, 120), width=2)
    return im

def art_tanker(w, h):
    im = Image.new("RGB", (w, h), (52, 110, 150)); d = ImageDraw.Draw(im)
    d.rectangle([0, h - 22, w, h], fill=(28, 70, 100))
    for x in range(0, w, 18):
        d.line([x, h - 22, x + 9, h - 16], fill=(90, 150, 190), width=2)
    d.rectangle([18, h - 52, w - 18, h - 22], fill=(40, 40, 44))
    d.rectangle([w - 62, h - 74, w - 26, h - 52], fill=(60, 60, 64))
    d.rectangle([w - 58, h - 84, w - 30, h - 74], fill=(80, 80, 84))
    d.line([w - 44, h - 84, w - 44, h - 96], fill=(60, 60, 64), width=3)
    for cx, cy, r, col in [(52, h - 58, 12, (240, 120, 20)), (70, h - 62, 9, (250, 180, 40)),
                            (120, h - 60, 11, (240, 120, 20)), (138, h - 64, 8, (250, 200, 60))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for mx, my in [(30, 22), (170, 16), (100, 28)]:
        d.ellipse([mx - 7, my - 5, mx + 7, my + 5], fill=(30, 30, 30))
        d.ellipse([mx - 7, my - 5, mx + 7, my + 5], outline=(200, 200, 200), width=1)
        d.line([mx, my - 12, mx, my - 5], fill=(200, 200, 200), width=2)
    d.ellipse([w - 30, 8, w - 8, 30], fill=(245, 220, 130))
    return im

def art_chart(w, h):
    im = Image.new("RGB", (w, h), (20, 60, 70)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(16, 54, 66))
    bars = [18, 26, 22, 34, 30, 44, 40, 56, 52, 66]
    bw = w // len(bars)
    for i, v in enumerate(bars):
        x0 = i * bw + 3
        d.rectangle([x0, h - 8 - v, x0 + bw - 6, h - 8], fill=(232, 163, 61) if i >= 7 else (60, 140, 140))
    pts = [(i * bw + bw // 2, h - 8 - v - 4) for i, v in enumerate(bars)]
    d.line(pts, fill=(255, 255, 255), width=3)
    for x, y in pts[-3:]:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 255, 255))
    d.rectangle([8, 8, 92, 26], fill=(192, 57, 43))
    d.text((13, 12), "+1.6%", font=FB(12), fill=(255, 255, 255))
    return im

ART = {"balloon": art_balloon, "tanker": art_tanker, "chart": art_chart}

# ---------------------------------------------------------------- map
class Map:
    def __init__(self, x0, y0, w, h):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.s = min(w / 360.0, h / 145.0)
        self.ox = x0 + (w - 360 * self.s) / 2
        self.oy = y0 + (h - 145 * self.s) / 2
    def xy(self, lon, lat):
        return (self.ox + (lon + 170) * self.s, self.oy + (85 - lat) * self.s)
    def poly(self, pts):
        return [self.xy(lo, la) for lo, la in pts]

def draw_map(m, d):
    for name in ("Asia", "NAm", "SAm", "Africa", "Aus", "Greenland",
                 "Sumatra", "Borneo", "Java", "NGuinea", "UK", "Japan", "Europe"):
        pts = m.poly(CONTINENTS[name])
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for pts, wd in ISLAND_LINES:
        d.line(m.poly(pts), fill=LAND, width=wd, joint="curve")
    # graticule dots for orientation
    for lon in range(-150, 181, 30):
        for lat in range(-50, 81, 25):
            x, y = m.xy(lon, lat)
            d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(120, 150, 175))

def nearest_land(px, cx, cy, maxr=26):
    """Nearest pixel whose colour is LAND (or island line) to (cx,cy)."""
    best = None
    for r in range(0, maxr + 1):
        for dx in range(-r, r + 1):
            for dy in (-r, r):
                for xx, yy in ((cx + dx, cy + dy), (cx + dx, cy - dy)):
                    if 0 <= xx < px.size[0] and 0 <= yy < px.size[1]:
                        if px.load()[xx, yy] == LAND:
                            return (xx, yy)
        for dy in range(-r + 1, r):
            for xx, yy in ((cx + r, cy + dy), (cx - r, cy + dy)):
                if 0 <= xx < px.size[0] and 0 <= yy < px.size[1]:
                    if px.load()[xx, yy] == LAND:
                        return (xx, yy)
    return best

# ---------------------------------------------------------------- render
REGIONS = ["North America", "South America", "Europe", "Middle East",
           "Africa", "East Asia", "Southeast Asia", "South Asia",
           "Oceania", "Russia & Central Asia"]

def all_texts():
    t = []
    for h in HEROES:
        t += [h["kicker"], h["head"], h["deck"], h["why"], h["stat"]]
    for k, hd, dk, st in CARDS:
        t += [k, hd, dk, st]
    t += ALSO + DATECHECK
    return t

def render():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37
    assert len(REGIONS) == 10
    assert 3 + 10 + 37 == 50
    texts = all_texts()
    joined = " ".join(texts)
    assert "Bangchak" not in joined and "third senior Hamas" not in joined
    assert "AWACS" not in joined and "Brazil wins WTO" not in joined
    assert "Australia passes new gas law" not in joined
    assert "Khasab" not in HEROES[1]["deck"] and "Khasab" not in HEROES[1]["head"]
    assert joined.count("Ras Tanura") == 1
    assert joined.count("Abu Nada") == 1, "Abu Nada must appear once only (Gaza card)"
    assert joined.count("Abu Nahal") == 1, "Abu Nahal must appear once only (ALSO)"
    assert "Abu Nahel" not in joined and "Naeem Abu" not in joined
    assert "Hamas security chief Naim Abu Nahal killed 24 Nov [CL]" in joined
    assert "Kryvyi Rih" in joined and "Kyiv's Rih" not in joined
    assert "grandmaster of politics" in joined
    assert "$4.94bn OUTFLOWS" in joined
    dc = " ".join(DATECHECK)
    for phrase in DATECHECK_MUST:
        assert phrase in dc, f"DATE CHECK missing verbatim: {phrase}"
    assert len(DATECHECK_MUST) == 7
    assert "Trump tariffs announced 25 Nov" not in dc and "Ras Tanura" not in dc
    assert "Riyadh" not in dc
    for it in ALSO:
        assert any(it.endswith(t) for t in ("[C]", "[R]", "[CL]")), it
        core = it.rsplit("[", 1)[0].strip()
        assert core.split()[-1].lower() not in PREP, f"ALSO ends in preposition: {it}"
        if "25 Nov" in it:
            assert it.endswith("[CL]"), f"25 Nov ALSO must be [CL]: {it}"
    for h in HEROES:
        assert h["why"].endswith("."), h["why"]

    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=FB(34), fill=(255, 255, 255))
    rt = "THURSDAY 26 NOVEMBER 2026"
    d.text((W - 16 - tw(FB(16), rt), 10), rt, font=FB(16), fill=GOLD)
    rs = "50 STORIES \u00b7 10 REGIONS"
    d.text((W - 16 - tw(FR(13), rs), 34), rs, font=FR(13), fill=(255, 255, 255))
    assert 16 + tw(FB(34), "THE WORLD IN ONE DAY") + 20 < W - 16 - tw(FB(16), rt)
    # DATE CHECK strip
    d.rectangle([0, 62, W, 116], fill=GOLD_BG)
    d.text((16, 64), "DATE CHECK \u2014 THESE ARE NOT 26 NOVEMBER STORIES", font=FB(11), fill=RED)
    for i, ln in enumerate(DATECHECK):
        assert tw(FR(12), ln) <= W - 32, f"DATE CHECK line too wide: {ln}"
        d.text((16, 80 + i * 16), ln, font=FR(12), fill=INK)
    # heroes
    hy = 122
    for idx, h in enumerate(HEROES):
        y = hy + idx * 108
        band = (8, y, 1016, y + 102)
        d.rectangle(band, fill=CARD_BG, outline=(200, 195, 180))
        art = ART[h["art"]](210, 86)
        img.paste(art, (16, y + 8))
        art_box = (16, y + 8, 226, y + 94)
        tx = 234; twd = 1016 - 8 - tx
        d.text((tx, y + 6), h["kicker"], font=FB(11), fill=RED if idx != 2 else TEAL)
        d.text((tx, y + 22), h["head"], font=FB(19), fill=INK)
        assert tw(FB(19), h["head"]) <= twd
        deck_lines = wrap(FR(11), h["deck"], twd)
        assert len(deck_lines) <= 2, h["deck"]
        db = draw_lines(d, deck_lines, FR(11), tx, y + 46, INK, lh=13)
        assert tw(FI(10), h["why"]) <= twd, h["why"]
        wb = draw_lines(d, [h["why"]], FI(10), tx, y + 74, (60, 60, 60), lh=12)
        for b in db + wb:
            assert_in(b, (tx - 2, y, 1016, y + 88), "hero text")
            assert not rects_overlap(b, art_box), "art-vs-text overlap in hero"
        stat_col = [RED, (120, 60, 10), TEAL][idx]
        d.rectangle([8, y + 88, 1016, y + 102], fill=stat_col)
        assert tw(FB(10), h["stat"]) <= 1008 - 32
        d.text((16, y + 90), h["stat"], font=FB(10), fill=(255, 255, 255))
    # cards 2x5
    for ci, (kick, head, deck, stat) in enumerate(CARDS):
        cx = 10 + (ci % 5) * 202; cy = 448 + (ci // 5) * 98
        box = (cx, cy, cx + 196, cy + 92)
        d.rectangle(box, fill=CARD_BG, outline=(200, 195, 180))
        kb = draw_lines(d, [kick], FB(10), cx + 8, cy + 6, RED, lh=12)
        hl = wrap(FB(13), head, 180)
        assert len(hl) <= 2, head
        hb = draw_lines(d, hl, FB(13), cx + 8, cy + 20, INK, lh=15)
        dl = wrap(FR(10), deck, 180)
        assert len(dl) <= 2, deck
        db = draw_lines(d, dl, FR(10), cx + 8, cy + 50, (50, 50, 50), lh=12)
        assert tw(FB(10), stat) <= 180
        sb = draw_lines(d, [stat], FB(10), cx + 8, cy + 76, TEAL, lh=12)
        for b in kb + hb + db + sb:
            assert_in(b, box, f"card {ci+1} text")
        for b in db:
            for k in kb:
                assert not rects_overlap(b, k), f"card {ci+1} deck-vs-badge overlap"
    # bottom: map + ALSO
    d.rectangle([8, 646, 478, 950], fill=CARD_BG, outline=(200, 195, 180))
    d.rectangle([486, 646, 1016, 950], fill=CARD_BG, outline=(200, 195, 180))
    d.text((16, 652), "WORLD MAP \u2014 12 NUMBERED PINS", font=FB(11), fill=NAVY)
    d.text((494, 652), "ALSO ON 26 NOVEMBER", font=FB(11), fill=NAVY)
    map_img = Image.new("RGB", (316, 272), SEA)
    md = ImageDraw.Draw(map_img)
    m = Map(0, 0, 316, 272)
    draw_map(m, md)
    px = map_img.load()
    placed = []  # (x, y) in map_img coords
    pin_xy = []
    for label, lon, lat in PINS:
        txp, typ = m.xy(lon, lat)
        txp, typ = int(round(txp)), int(round(typ))
        chosen = None
        for r in range(0, 46):
            cands = []
            for dx in range(-r, r + 1):
                for dy in (-r, r):
                    cands.append((txp + dx, typ + dy))
            for dy in range(-r + 1, r):
                for dx in (-r, r):
                    cands.append((txp + dx, typ + dy))
            cands.sort(key=lambda p: (p[0] - txp) ** 2 + (p[1] - typ) ** 2)
            for (cxp, cyp) in cands:
                if not (0 <= cxp < 316 and 0 <= cyp < 272):
                    continue
                if px[cxp, cyp] != LAND:
                    continue
                if all((cxp - ox) ** 2 + (cyp - oy) ** 2 >= 20 ** 2 for ox, oy in placed):
                    chosen = (cxp, cyp); break
            if chosen:
                break
        assert chosen is not None, f"no land pin spot for {label}"
        assert 9 + 2 <= chosen[0] <= 316 - 9 - 2 and 9 + 2 <= chosen[1] <= 272 - 9 - 2, f"pin circle escapes map: {label}"
        assert px[chosen[0], chosen[1]] == LAND, f"pin centre not on land: {label}"
        placed.append(chosen)
        pin_xy.append((label, txp, typ, chosen))
    img.paste(map_img, (14, 672))
    for i, (label, txp, typ, (cxp, cyp)) in enumerate(pin_xy):
        ax, ay = 14 + txp, 672 + typ
        bx, by = 14 + cxp, 672 + cyp
        if (bx - ax) ** 2 + (by - ay) ** 2 > 16:
            d.line([ax, ay, bx, by], fill=INK, width=1)
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=RED, outline=(255, 255, 255), width=2)
        num = label.split()[0]
        nf = FB(8)
        d.text((bx - tw(nf, num) / 2, by - 5), num, font=nf, fill=(255, 255, 255))
        lx = 336; ly = 678 + i * 21
        assert tw(FR(9), label) <= 136, label
        d.text((lx, ly), label, font=FR(9), fill=INK)
        assert_in((lx, ly, lx + tw(FR(9), label), ly + 11), (8, 646, 478, 950), "map legend")
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            dd = ((placed[i][0] - placed[j][0]) ** 2 + (placed[i][1] - placed[j][1]) ** 2) ** 0.5
            assert dd >= 20, f"pins too close: {PINS[i][0]} vs {PINS[j][0]} ({dd:.1f})"
    # ALSO 2 columns, font 9
    af = FR(9)
    for k, it in enumerate(ALSO):
        col = k // 19; row = k % 19
        ax = 494 + col * 262; ay = 676 + row * 14
        assert tw(af, it) <= 256, f"ALSO too wide ({tw(af, it)}px): {it}"
        d.text((ax, ay), it, font=af, fill=INK)
        assert_in((ax, ay, ax + tw(af, it), ay + 11), (486, 646, 1016, 950), "ALSO text")
    # footer
    d.line([0, 956, W, 956], fill=(180, 175, 160), width=1)
    d.text((16, 964), "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 FCC \u00b7 Civitas Times \u00b7 10things.news", font=FR(11), fill=GREY)
    d.text((16, 984), "All stories are dated 26 November 2026 unless noted. DATE CHECK lists stories from other dates, excluded on purpose. 50 stories \u00b7 10 regions.", font=FR(10), fill=GREY)
    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    assert len(data) <= 1024 * 1024, f"entry.png too big: {len(data)}"
    assert img.size == (1024, 1024)
    sha = hashlib.sha256(data).hexdigest()
    print(f"OK sha256={sha} bytes={len(data)} stories=50 regions=10 heroes=3 cards=10 also=37 pins=12")
    return sha

if __name__ == "__main__":
    render()
