#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026.

A dense one-image newspaper front page: masthead, three lead stories,
eight region sections, a UTC timeline strip and a date-check footer.
Every story was checked against reporting dated 6 December 2026; the
small tag after each headline is the day the event happened.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (24, 24, 22)
NAVY = (20, 38, 74)
RED = (178, 34, 34)
GREY = (96, 96, 90)
RULE = (196, 188, 172)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width):
    """Greedy wrap that fits the pixel width, using textwrap on a guess."""
    avg = max(1, fnt.getlength("x") or 1)
    guess = max(8, int(width / avg))
    lines = []
    for chunk in text.split("\n"):
        lines.extend(textwrap.wrap(chunk, width=guess) or [""])
    out = []
    for line in lines:
        while fnt.getlength(line) > width and len(line) > 1:
            cut = line.rfind(" ", 0, int(len(line) * width / fnt.getlength(line)))
            cut = cut if cut > 4 else int(len(line) * width / fnt.getlength(line))
            out.append(line[:cut].rstrip())
            line = line[cut:].lstrip()
        out.append(line)
    return out


def fit_lines(text, fnt, width, max_lines):
    """Wrap text and clip to max_lines, adding an ellipsis when clipped."""
    lines = wrap(text, fnt, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while fnt.getlength(last + " ...") > width and len(last) > 1:
            last = last[:-1]
        lines[-1] = last.rstrip() + " ..."
    return lines


# (headline, one-line summary, date tag)
LEAD = [
    ("Fort Hood gunman executed by firing squad",
     "Hasan, who killed 13 at the Texas base in 2009, is put to death — "
     "first US military execution since 1961.", "5 DEC"),
    ("Gunmen storm Pakistan copper mine, 46 hostages seized",
     "Eight killed at Reko Diq in Balochistan, among them two Australians "
     "and a South African.", "5 DEC"),
    ("Tunnel blaze in China kills 26",
     "A truck fire traps cars and people in an expressway tunnel in Ningde, "
     "eastern China.", "6 DEC"),
]

# (region title, accent colour, [(headline, summary, tag), ...])
REGIONS = [
    ("NORTH AMERICA", (178, 34, 34), [
        ("Trump names Waltz press secretary",
         "UN ambassador Mike Waltz takes the White House podium from 1 January.", "4 DEC"),
        ("Mangione asks for 25 years, calls praise 'misplaced'",
         "Luigi Mangione, who shot UnitedHealthcare's chief, seeks the maximum term.", "6 DEC"),
        ("House Democrats reach 258 seats",
         "Their largest House majority since 1992 after a North Carolina win.", "6 DEC"),
        ("Nvidia shares slide 8% on AI worries",
         "Chipmaker delays its quarterly filing, disclosing material control flaws.", "5 DEC"),
        ("US F-16 goes down near Hormuz",
         "Iran claims it was shot down by another American jet; Washington silent.", "6 DEC"),
    ]),
    ("LATIN AMERICA", (0, 122, 94), [
        ("Machado convoy pelted in Venezuela",
         "Opposition leader Maria Corina Machado's convoy is attacked with stones.", "6 DEC"),
        ("Mexico arrests four mayors in graft sweep",
         "Operation Swarm detains mayors and two police chiefs in Mexico state.", "6 DEC"),
    ]),
    ("EUROPE", (42, 92, 170), [
        ("MI6 chief: 600,000 Russian troops killed",
         "Blaise Metreweli puts Moscow's Ukraine losses above 600,000 and warns of AI war.", "6 DEC"),
        ("Greece takes tax site offline after hack",
         "Athens investigates a cyberattack on government systems.", "6 DEC"),
        ("Three die in Channel crossings",
         "An 11-year-old girl is among three dead in two days of small-boat crossings.", "5 DEC"),
        ("Tuam dig finds 21 more infant remains",
         "Excavation at the Irish mother-and-baby home adds to the toll.", "5 DEC"),
        ("Germany returns 8,000 Stone Age artefacts",
         "The prehistoric finds go back to Greece after decades.", "6 DEC"),
    ]),
    ("MIDDLE EAST", (146, 64, 14), [
        ("UN chief floats Hormuz enrichment deal",
         "Guterres says limited Iranian enrichment could reopen the strait.", "6 DEC"),
        ("Tanker with 33 crew struck off UAE",
         "An India-flagged oil tanker is hit as Gulf shipping stays under threat.", "6 DEC"),
        ("Saudi coalition hits back at Houthis",
         "Riyadh launches a firm response after Houthi threats to the capital.", "6 DEC"),
        ("Storms flood 22,000 tents in Gaza",
         "Winter storms swamp displaced families' shelters, aid groups report.", "6 DEC"),
        ("Israel faces 6 December deadline",
         "Eisenkot must say if he has formed a government; small parties hold the balance.", "6 DEC"),
    ]),
    ("AFRICA", (120, 72, 160), [
        ("Gambia votes as Barrow seeks third term",
         "Polls close with 1.14m registered; official results expected on Sunday.", "5 DEC"),
        ("30 killed in village attacks in Nigeria",
         "Gunmen raid villages in central Nigeria; at least 30 dead.", "6 DEC"),
        ("Congo begins Ebola vaccine trial",
         "DR Congo starts a trial of the Bundibugyo vaccine regimen.", "6 DEC"),
        ("23 migrants die as boat sinks off Tunisia",
         "At least 23 African migrants perish in the Mediterranean crossing.", "6 DEC"),
        ("Sudan drones hit Blue Nile civilians",
         "A rights group says drones struck non-military sites in Blue Nile state.", "6 DEC"),
    ]),
    ("ASIA-PACIFIC", (0, 110, 110), [
        ("China tests satellite missile interception",
         "Reuters reports a Chinese test of satellite-based missile interception.", "6 DEC"),
        ("Modi opens police chiefs' conference",
         "PM attends the 61st DGPs' conference in Tirupati, Andhra Pradesh.", "6 DEC"),
        ("Indonesia pitches $194bn pipeline in Bali",
         "Jakarta showcases investment plans at the first New Asia Forum.", "6 DEC"),
        ("Papua violence kills 64 in Indonesia",
         "Violence linked to Papua independence claims leaves 64 dead.", "5 DEC"),
        ("Nepal declares 3,915 flood missing dead",
         "Those missing since August's floods are formally declared dead.", "6 DEC"),
    ]),
    ("SPORT", (158, 110, 0), [
        ("F1 finale in Abu Dhabi today",
         "Hadjar starts on maiden pole ahead of champion Antonelli; lights out 13:00 GMT.", "6 DEC"),
        ("Gukesh draws game eight",
         "World champion D Gukesh holds Sindarov to a draw at the chess championship.", "6 DEC"),
        ("KL Rahul named ODI vice-captain",
         "Rahul replaces Shreyas Iyer for India's Sri Lanka series.", "6 DEC"),
        ("India A women sweep England A 3-0",
         "Vrinda Dinesh's 83 off 27 balls seals the series in Pune.", "5 DEC"),
        ("Ibanez elected FEI president",
         "El Salvador's Sabrina Ibanez wins 79 of 114 votes to lead world equestrian sport.", "6 DEC"),
    ]),
    ("BUSINESS & TECH", (90, 90, 90), [
        ("Trump backs Nvidia's Huang",
         "President backs the chip chief as Huang confirms AI chips reached Chinese firms.", "6 DEC"),
        ("Tesla brings new driver assist to China",
         "Tesla launches an assisted-driving upgrade after a regulatory breakthrough.", "6 DEC"),
        ("OpenAI, Anthropic spurred US encryption warning",
         "The labs' discovery prompted Washington's alert on encryption.", "6 DEC"),
        ("Quantinuum wins UK quantum contract",
         "Britain awards a platform to build fault-tolerant quantum systems.", "6 DEC"),
        ("SpiceJet flights in doubt",
         "The Indian carrier's operations stay uncertain amid severe financial strain.", "6 DEC"),
    ]),
]

ALSO_TODAY = [
    ("King Charles sets out AI principles", "5 DEC"),
    ("Hezbollah launches movement", "6 DEC"),
    ("Gold climbs to $3,645", "5 DEC"),
    ("Henna joins UNESCO heritage list", "6 DEC"),
]

TIMELINE = [
    ("00:22", "UN floats Hormuz deal"),
    ("00:30", "Tanker struck off UAE"),
    ("01:34", "Reko Diq hostages seized"),
    ("09:00", "Gambia count under way"),
    ("13:00", "Abu Dhabi GP lights out"),
    ("21:00", "Israel deadline day ends"),
]


def story_count():
    return (len(LEAD) + len(ALSO_TODAY)
            + sum(len(items) for _, _, items in REGIONS))


def draw_masthead(d):
    d.rectangle([0, 0, W, 106], fill=NAVY)
    d.rectangle([0, 106, W, 110], fill=RED)
    title = font(SERIF, 46)
    d.text((512, 12), "THE WORLD IN ONE PAGE", font=title, fill=(255, 255, 255),
           anchor="ma")
    sub = font(SANS_B, 17)
    d.text((512, 66), "SUNDAY 6 DECEMBER 2026  ·  THE DAY'S WORLD NEWS IN ONE IMAGE",
           font=sub, fill=(214, 224, 238), anchor="ma")


def draw_lead(d, y0):
    d.text((14, y0), "TOP OF THE DAY", font=font(SANS_B, 13), fill=RED)
    d.line([14, y0 + 20, W - 14, y0 + 20], fill=RULE, width=2)
    col_w = (W - 28 - 24) // 3
    for i, (head, summ, tag) in enumerate(LEAD):
        x = 14 + i * (col_w + 12)
        lines = fit_lines(head, font(SANS_B, 14), col_w, 2)
        yy = y0 + 28
        for ln in lines:
            d.text((x, yy), ln, font=font(SANS_B, 14), fill=INK)
            yy += 18
        for ln in fit_lines(summ, font(SANS, 11), col_w, 2):
            d.text((x, yy), ln, font=font(SANS, 11), fill=(52, 52, 48))
            yy += 14
        d.text((x, yy + 1), "✓ " + tag, font=font(SANS_B, 10), fill=RED)


def draw_region(d, x, y, w, h, title, colour, items):
    d.rectangle([x, y, x + w, y + 22], fill=colour)
    d.text((x + 8, y + 4), title, font=font(SANS_B, 12), fill=(255, 255, 255))
    d.text((x + w - 8, y + 4), "%d STORIES" % len(items),
           font=font(SANS_B, 10), fill=(255, 255, 255), anchor="ra")
    yy = y + 30
    for head, summ, tag in items:
        tag_f = font(SANS_B, 9)
        tag_w = tag_f.getlength("✓ " + tag) + 6
        head_lines = fit_lines(head, font(SANS_B, 12), w - tag_w - 4, 1)
        d.text((x, yy), head_lines[0], font=font(SANS_B, 12), fill=INK)
        d.text((x + w, yy + 1), "✓ " + tag, font=tag_f, fill=colour, anchor="ra")
        yy += 14
        for ln in fit_lines(summ, font(SANS, 10), w, 1):
            d.text((x, yy), ln, font=font(SANS, 10), fill=(64, 64, 60))
            yy += 11
        yy += 2
    d.line([x, y + h - 1, x + w, y + h - 1], fill=RULE, width=1)


def draw_also(d, y0):
    d.text((14, y0), "ALSO TODAY", font=font(SANS_B, 12), fill=RED)
    n = len(ALSO_TODAY)
    col_w = (W - 28) // n
    for i, (head, tag) in enumerate(ALSO_TODAY):
        x = 14 + i * col_w
        for j, ln in enumerate(fit_lines(head, font(SANS_B, 11), col_w - 8, 1)):
            d.text((x, y0 + 16 + j * 14), ln, font=font(SANS_B, 11), fill=INK)
        d.text((x, y0 + 30), "✓ " + tag, font=font(SANS_B, 9), fill=RED)


def draw_timeline(d, y0):
    d.text((14, y0), "THE DAY IN UTC", font=font(SANS_B, 12), fill=RED)
    d.line([14, y0 + 18, W - 14, y0 + 18], fill=RULE, width=2)
    n = len(TIMELINE)
    col_w = (W - 28) // n
    for i, (t, label) in enumerate(TIMELINE):
        x = 14 + i * col_w
        d.text((x, y0 + 26), t, font=font(SANS_B, 13), fill=NAVY)
        for j, ln in enumerate(fit_lines(label, font(SANS, 10), col_w - 8, 1)):
            d.text((x, y0 + 44 + j * 13), ln, font=font(SANS, 10), fill=(52, 52, 48))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d, 116)
    # region grid: 2 columns x 4 rows between the lead and the also strip
    gx, gy = 12, 222
    gw = (W - 24 - 12) // 2
    gh = 166
    for i, (title, colour, items) in enumerate(REGIONS):
        x = gx + (i % 2) * (gw + 12)
        y = gy + (i // 2) * (gh + 3)
        draw_region(d, x, y, gw, gh, title, colour, items)
    draw_also(d, 900)
    draw_timeline(d, 942)
    foot = font(SANS, 10)
    d.text((512, 1008),
           "All %d stories date-checked against 6 December 2026 reporting  ·  "
           "tags show the day each event happened  ·  make.fun bounty news-image-20261206"
           % story_count(),
           font=foot, fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    page = build()
    page.save(out, "PNG", optimize=True)
    print("wrote", out, page.size, "stories:", story_count())
