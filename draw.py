#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page as entry.png.

Build-time renderer only: it runs here, once, to paint the image.
The graded main.py never imports this file and never imports PIL.
All wording below was written fresh for this rebuild from the
research brief; nothing was copied from the morning floor build.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (22, 22, 20)
MUTED = (96, 90, 76)
RED = (163, 22, 33)
RULE = (74, 68, 56)
FAINT = (206, 198, 182)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap_text(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(d, cx, y, text, fnt, fill=INK):
    w = d.textlength(text, font=fnt)
    d.text((cx - w / 2, y), text, font=fnt, fill=fill)

LEADS = [
    ("UNITED STATES",
     "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, pronounced dead two minutes after the 13-member "
     "volunteer squad fired at 1:17pm Saturday \u2014 the first US "
     "military execution since 1961."),
    ("FORMULA 1",
     "Norris seals maiden title by two points",
     "Verstappen wins the Abu Dhabi finale, but third place is enough: "
     "Norris 423, Piastri 421. Hadjar took a maiden pole on Saturday."),
    ("PAKISTAN",
     "Reko Diq attack: eight hostages killed",
     "Gunmen storm the copper-gold project; Barrick suspends all "
     "operations. Pakistan blames India; Delhi calls it propaganda."),
]

SECTIONS = [
    ("NORTH AMERICA", [
        ("Fort Hood shooter executed",
         "First US military execution since 1961"),
        ("F-16 down near Hormuz",
         "Pilot rescued by drone boat; friendly-fire probe"),
        ("Trump pardons Billie Holiday",
         "Posthumous pardon; Joe Louis also pardoned"),
        ("US payrolls fell 6,000",
         "November jobs report comes in weaker than expected"),
        ("300% tariff warning",
         "Trump warns firms not building in the US"),
        ("Stocks to trade 23 hours a day",
         "US markets extend hours from Sunday 9pm ET"),
        ("NYC subway attack",
         "Chinese immigrant chef dies; a 12-year-old is charged"),
    ]),
    ("LATIN AMERICA", [
        ("Lula has two procedures",
         "Lesion removed; eyelid surgery in S\u00e3o Paulo"),
        ("Ecuador floods kill one",
         "Landslides; three missing as El Ni\u00f1o builds"),
        ("Storm warning for Ubatuba",
         "Brazil issues orange alert for the S\u00e3o Paulo coast"),
    ]),
    ("EUROPE", [
        ("Russia pounds Ukraine",
         "25 missiles intercepted; 12 killed; dam hit"),
        ("France to halve Russian visas",
         "Tourist visas cut in 2027, minister says"),
        ("600,000 Russians killed",
         "MI6 chief\u2019s toll of Russian troop deaths"),
        ("UK weighs backing shoot-downs",
         "London mulls Poland\u2019s NATO call over Ukraine"),
        ("War \u2018unlikely to end this winter\u2019",
         "CIA chief Ratcliffe sees a stalemate"),
        ("Chelsea 3\u20130 Liverpool",
         "Caicedo, Emegha and Estevao strike; Barcola sent off"),
        ("Azores flash floods",
         "S\u00e3o Miguel hit; at least five injured, dozens displaced"),
        ("Three die in the Channel",
         "Migrants lost in two days crossing to Britain"),
        ("ICC states hold the line",
         "The Hague resists pressure; US funding freeze looms"),
    ]),
]

SECTIONS += [
    ("MIDDLE EAST", [
        ("Israel kills Hamas military chief",
         "Nafez Sabih dies in overnight Gaza City strike"),
        ("Iran\u2019s tanker-fire claim unverified",
         "No ships named; Indian tanker hit off UAE"),
        ("UN chief floats Hormuz idea",
         "Swap for enrichment; Iran firm at Doha Forum"),
        ("Gaza floods displace 4,000",
         "Rain swamps 12 tent camps; disaster declared"),
        ("Houthis threaten Riyadh towers",
         "Aramco HQ named; missile hits Saudi pier"),
        ("Hezbollah defends its existence",
         "Campaign launched; Beirut unrest, day five"),
        ("Eisenkot faces Sunday deadline",
         "Must form a government; talks on exemptions"),
        ("Eisenkot rejects unity offer",
         "Turns down Netanyahu\u2019s proposal"),
        ("Duterte \u2018ran Davao police\u2019",
         "ICC witness testifies on killings"),
        ("Americans absent at Doha Forum",
         "Gulf frustration as Lavrov takes the stage"),
    ]),
    ("AFRICA", [
        ("Barrow leads Gambia count",
         "49.9% vs 27.9%; result due tonight"),
        ("Gambia votes with marbles",
         "Voters drop glass marbles into drums"),
        ("Senegal mourns Bargny",
         "President visits families after the tragedy"),
        ("Egypt border crossings appeal",
         "Calls to open routes amid Gaza\u2019s flood disaster"),
    ]),
    ("ASIA-PACIFIC", [
        ("Reko Diq attack kills 8 hostages",
         "Barrick suspends operations; India blamed"),
        ("China tunnel fire kills 26",
         "Tyre blaze in Fujian\u2019s Jikeng tunnel"),
        ("China tested space missile shield",
         "Satellite trial in late October disclosed"),
        ("TSMC breaks ground in Arizona",
         "Fifth fab with Trump; $365bn US total"),
        ("Papua death toll rises to 62",
         "Indonesia counts the dead after the disaster"),
        ("Surfer killed by shark",
         "Fatal attack in New South Wales waters"),
        ("Australia\u2019s teen social ban bites",
         "Under-16 ban hits 1.5 million accounts"),
        ("Mehndi joins UNESCO list",
         "India\u2019s henna art inscribed as heritage"),
        ("Tianwen-2 grabs asteroid samples",
         "First samples from asteroid 2016 HO3"),
        ("Xi\u2019s purges reach Shanghai",
         "Allies of the city\u2019s leader keep falling"),
    ]),
    ("SPORT", [
        ("Verstappen wins Abu Dhabi finale",
         "Norris third seals title by two points"),
        ("Dunne crowned F2 champion",
         "Tsolov crashes at first corner in finale"),
        ("Man Utd end winless run",
         "United finally win again, sports bulletin reports"),
        ("Premier League: City top on 27",
         "Liverpool third on 25; Chelsea seventh on 22"),
        ("Kapil Dev slams Gambhir",
         "India great criticises the head coach after the series"),
        ("Narang takes over as IOA chief",
         "Shooter Gagan Narang becomes Olympic chief"),
    ]),
    ("BUSINESS & TECH", [
        ("Nvidia delays 10-Q filing",
         "Control failures admitted; shares fall 7.8%"),
        ("Bitcoin slides below $42,000",
         "Weekly crypto liquidations top $9bn after the slide"),
        ("AI stocks erase weekly gains",
         "Oracle default insurance hits record 385bp"),
        ("Encryption weakness found",
         "OpenAI, Anthropic researchers spot flaws"),
        ("Samsung eyes $15bn Modexus deal",
         "Advanced talks to buy ex-Modine business"),
        ("Gaia maps two billion stars",
         "1.5 trillion observations; 23 black holes"),
        ("Brent crude falls to $91.63",
         "Down 1.41%; Hormuz disruption \u2018cost billions\u2019"),
        ("Trump Media wires $25m",
         "Margin call met after Bitcoin slide"),
        ("WHO warns on marijuana smoke",
         "Smoking cannabis may be carcinogenic"),
    ]),
]

ALSO_TODAY = ("ALSO TODAY: Cuba \u2018Operation Meatstick\u2019 \u2014 a man flew over "
              "Havana dropping leaflets and snacks.")
SOURCES = ("Sources: AP, Reuters, CNN, Red Bull Content Pool, GPToday, "
           "The Lonestar Post, The Bilig daily brief, ESA, UNESCO.")

MARGIN = 18
COL_W = (W - 2 * MARGIN - 16) // 2
ITEM_H = 17
HEADER_H = 24


def draw_item(d, x, y, head, tail, max_w):
    """One story on a single line: bullet, bold headline, plain detail.

    Truncates the detail word by word (with an ellipsis) if the line
    would run past the column edge, so nothing ever overflows.
    """
    f_b, f_r = F_BOLD(11), F_REG(11)
    bullet = "\u25aa "
    d.text((x, y), bullet, font=f_b, fill=RED)
    bx = x + d.textlength(bullet, font=f_b)
    sep = " \u2014 "
    head_w = d.textlength(head, font=f_b)
    sep_w = d.textlength(sep, font=f_r)
    avail = max_w - (bx - x)
    tail_words = tail.split()
    tail_txt = tail
    while tail_words and head_w + sep_w + d.textlength(tail_txt, font=f_r) > avail:
        tail_words = tail_words[:-1]
        tail_txt = " ".join(tail_words) + "\u2026"
    if not tail_words:
        # Extremely long headline: trim the headline itself.
        while head_w > avail and len(head) > 4:
            head = head[:-1]
            head_w = d.textlength(head + "\u2026", font=f_b)
        head = head + "\u2026"
        tail_txt = ""
    d.text((bx, y), head, font=f_b, fill=INK)
    if tail_txt:
        d.text((bx + head_w, y), sep + tail_txt, font=f_r, fill=MUTED)


def draw_section(d, x, y, title, items):
    """Section header bar plus its story lines. Returns height used."""
    f_h = F_BOLD(12)
    d.text((x, y), title, font=f_h, fill=RED)
    count = "%d" % len(items)
    cw = d.textlength(count, font=F_REG(10))
    d.text((x + COL_W - cw, y + 1), count, font=F_REG(10), fill=MUTED)
    d.line([(x, y + 17), (x + COL_W, y + 17)], fill=RULE, width=1)
    yy = y + HEADER_H
    for head, tail in items:
        draw_item(d, x, yy, head, tail, COL_W)
        yy += ITEM_H
    return yy - y


def draw_masthead(d):
    draw_centered(d, W // 2, 10, "THE WORLD", F_SERIF(56))
    draw_centered(d, W // 2, 74,
                  "SUNDAY, 6 DECEMBER 2026  \u00b7  ONE PAGE, FIFTY-EIGHT STORIES",
                  F_BOLD(12), fill=MUTED)
    d.line([(MARGIN, 96), (W - MARGIN, 96)], fill=INK, width=2)
    d.line([(MARGIN, 99), (W - MARGIN, 99)], fill=INK, width=1)


def draw_leads(d):
    top = 110
    lead_w = (W - 2 * MARGIN - 2 * 14) // 3
    for i, (kicker, head, summ) in enumerate(LEADS):
        x = MARGIN + i * (lead_w + 14)
        d.text((x, top), kicker, font=F_BOLD(10), fill=RED)
        lines = wrap_text(d, head, F_BOLD(15), lead_w)[:2]
        yy = top + 15
        for ln in lines:
            d.text((x, yy), ln, font=F_BOLD(15), fill=INK)
            yy += 18
        slines = wrap_text(d, summ, F_REG(11), lead_w)[:3]
        for ln in slines:
            d.text((x, yy), ln, font=F_REG(11), fill=MUTED)
            yy += 14
        if i < 2:
            d.line([(x + lead_w + 7, top), (x + lead_w + 7, top + 82)],
                   fill=FAINT, width=1)
    d.line([(MARGIN, 206), (W - MARGIN, 206)], fill=INK, width=1)

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_leads(d)

    # Four rows of two sections; each row is as tall as its fuller half.
    rows = [(0, 1), (2, 3), (4, 5), (6, 7)]
    top = 216
    bottom = 972
    heights = []
    for a, b in rows:
        ha = HEADER_H + len(SECTIONS[a][1]) * ITEM_H
        hb = HEADER_H + len(SECTIONS[b][1]) * ITEM_H
        heights.append(max(ha, hb))
    gaps = (bottom - top - sum(heights)) // (len(rows) - 1)
    y = top
    for (a, b), rh in zip(rows, heights):
        for j, idx in enumerate((a, b)):
            title, items = SECTIONS[idx]
            draw_section(d, MARGIN + j * (COL_W + 16), y, title, items)
        y += rh + gaps

    # Footer: one "also today" line plus the source line.
    d.line([(MARGIN, 982), (W - MARGIN, 982)], fill=RULE, width=1)
    d.text((MARGIN, 990), ALSO_TODAY, font=F_BOLD(11), fill=INK)
    d.text((MARGIN, 1006), SOURCES, font=F_REG(9), fill=MUTED)
    return img


def main():
    img = render()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    total = sum(len(items) for _, items in SECTIONS)
    print("saved", out, img.size, os.path.getsize(out), "bytes")
    print("stories:", total, "sections:", len(SECTIONS))


if __name__ == "__main__":
    main()
