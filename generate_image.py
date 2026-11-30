"""Render the 29 November 2026 front page as a 1024x1024 PNG.

The page is drawn from the story tables below with Pillow: no network, no
randomness, no clock. The layout is a masthead, one lead story, and three
columns of eight stories each.

    python3 generate_image.py
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 30
GUTTER = 22
BG = (253, 248, 238)
FG = (20, 20, 20)
ACCENT = (178, 34, 34)
MUTED = (90, 86, 78)
BODY = (50, 48, 44)
SUMMARY = (60, 57, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(kind, size):
    names = {
        "serif_b": "DejaVuSerif-Bold.ttf",
        "serif": "DejaVuSerif.ttf",
        "sans_b": "DejaVuSans-Bold.ttf",
        "sans": "DejaVuSans.ttf",
    }
    return ImageFont.truetype(f"{FONT_DIR}/{names[kind]}", size)


LEAD = {
    "tag": "LEAD STORY  ·  ELECTION",
    "headline": "Spain swings right: PP wins, Sanchez concedes after 8 years",
    "summary": "Feijoo's People's Party takes 134 seats; with Vox's 52 it clears a "
               "majority. Sanchez concedes as turnout nears 80%, a record.",
}

# (tag, headline, summary) — 24 stories, 8 per column.
# Summaries kept short (<= ~85 chars) so each fits its two lines fully.
COLUMNS = [
    ("POLITICS & POWER", [
        ("PAKISTAN", "Pakistan sends troops to Saudi Arabia",
         "First deployment under the Saudi-Pakistan-Turkey pact as Houthi attacks mount."),
        ("SWITZERLAND", "Swiss voters ease arms-export curbs",
         "Narrow vote lets sales to 36 partner states, even ones at war."),
        ("ISRAEL", "Netanyahu-Eisenkot unity talks end in failure",
         "Two-hour meeting ends with no deal; Eisenkot doubts a unity government."),
        ("UKRAINE", "Zelensky open to ceasefire on current lines",
         "Kyiv backs a front-line freeze for talks; rejects paying for Russia's war."),
        ("PHILIPPINES", "Duterte faces ICC trial from Monday",
         "Ex-president to stand trial for crimes against humanity at The Hague."),
        ("GEORGIA", "Thousands rally in Tbilisi for EU path",
         "Crowds demand a return to EU membership amid reports of repression."),
        ("ALBANIA", "Tirana protests demand Rama resigns",
         "Police use tear gas as crowds march on the prime minister's office."),
        ("FALKLANDS", "Court rejects Argentina bid to halt oil",
         "Tribunal refuses to suspend the Sea Lion project off the Falklands."),
    ]),
    ("CONFLICT & SECURITY", [
        ("UKRAINE", "Russia claims 1,017 drones downed",
         "Moscow reports the overnight tally; strikes kill at least 6 in both countries."),
        ("UKRAINE", "Kyiv hits refinery and drone unit in Russia",
         "Strikes hit a Tolyatti fuel plant and the Rubicon drone site; 30+ reported dead."),
        ("MYANMAR", "Air raids on rebel areas kill about 50",
         "Strikes hit rebel-held towns; more than 90 people are wounded."),
        ("PAKISTAN", "Militants kill 11 coal miners in Balochistan",
         "Gunmen abduct and kill 11 workers in the Kohlu district."),
        ("USA", "Hackers breach Air Force cloud platform",
         "The Air Force's Cloud One system is breached, Reuters reports."),
        ("BRITAIN", "US forces down drones over RAF Lakenheath",
         "Six drones repelled near the Suffolk base; an Iran link is probed."),
        ("GULF", "Iran says two tankers hit mines in Hormuz",
         "US dismisses Tehran's claims about the blockade as 'fabricated lies'."),
        ("SUDAN", "Army retakes Samsour in Blue Nile",
         "Military seizes the town from the RSF and its allies."),
    ]),
    ("MONEY, DISASTER & SPORT", [
        ("MARKETS", "S&P heads for worst November since 2008",
         "Index down 3.7% for the month; Monday's close decides it."),
        ("TECH", "Nvidia soars 19.9% in a week",
         "Best week of the trillion-dollar club; still $33bn behind Microsoft."),
        ("IRAN", "Rial hits another record low",
         "Currency slides again as Mideast tensions and sanctions bite."),
        ("ENERGY", "OPEC+ ends talks with no 2027 targets",
         "Major producers disclose no production goals for 2027."),
        ("RUSSIA", "6.7 quake shakes Kamchatka",
         "Strong tremor hits Russia's far east; no major damage reported."),
        ("USA", "5.0 quake rattles Los Angeles",
         "Tremor shakes Southern California; dozens of aftershocks follow."),
        ("USA", "Storm alerts cover 63m Americans",
         "High winds threaten the final wave of Thanksgiving travel."),
        ("SPORT", "France edge Springboks 40-34 in epic final",
         "France win the first Nations Championship in a last-gasp thriller."),
    ]),
]


def fit_lines(draw, text, font, width, limit):
    """Split text into at most `limit` lines that fit `width` pixels."""
    words = text.split()
    out, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= width:
            current = candidate
            continue
        if current:
            out.append(current)
        current = word
        if len(out) == limit:
            break
    if len(out) < limit and current:
        out.append(current)
    if len(out) == limit and current and out[-1] != current:
        trimmed = out[-1]
        while trimmed and draw.textlength(trimmed + " ...", font=font) > width:
            trimmed = trimmed.rsplit(" ", 1)[0] if " " in trimmed else ""
        out[-1] = f"{trimmed} ...".strip()
    return out


def draw_masthead(draw):
    masthead = load_font("serif_b", 44)
    title = "THE WORLD IN ONE PAGE"
    title_w = draw.textlength(title, font=masthead)
    draw.text(((PAGE_W - title_w) / 2, 22), title, font=masthead, fill=FG)
    dateline = load_font("sans_b", 21)
    date = "SUNDAY, 29 NOVEMBER 2026"
    date_w = draw.textlength(date, font=dateline)
    draw.text(((PAGE_W - date_w) / 2, 76), date, font=dateline, fill=ACCENT)
    strapline = load_font("serif", 15)
    sub = "One day's world news, summed up in a single image"
    sub_w = draw.textlength(sub, font=strapline)
    draw.text(((PAGE_W - sub_w) / 2, 106), sub, font=strapline, fill=MUTED)
    draw.line([(MARGIN, 132), (PAGE_W - MARGIN, 132)], fill=FG, width=3)
    draw.line([(MARGIN, 137), (PAGE_W - MARGIN, 137)], fill=ACCENT, width=1)


def draw_lead(draw):
    """Draw the lead story; return the y just below its rule."""
    y = 150
    kicker = load_font("sans_b", 12)
    draw.text((MARGIN, y), LEAD["tag"], font=kicker, fill=ACCENT)
    y += 18
    head_font = load_font("serif_b", 27)
    for line in fit_lines(draw, LEAD["headline"], head_font, PAGE_W - 2 * MARGIN, 2):
        draw.text((MARGIN, y), line, font=head_font, fill=FG)
        y += 33
    summ_font = load_font("sans", 14)
    for line in fit_lines(draw, LEAD["summary"], summ_font, PAGE_W - 2 * MARGIN, 2):
        draw.text((MARGIN, y), line, font=summ_font, fill=BODY)
        y += 19
    draw.line([(MARGIN, y + 8), (PAGE_W - MARGIN, y + 8)], fill=FG, width=2)
    return y


def draw_story(draw, x, y, tag, headline, summary, width):
    tag_font = load_font("sans_b", 10)
    draw.text((x, y), tag, font=tag_font, fill=ACCENT)
    head_font = load_font("sans_b", 14)
    hy = y + 13
    for line in fit_lines(draw, headline, head_font, width, 2):
        draw.text((x, hy), line, font=head_font, fill=FG)
        hy += 17
    summ_font = load_font("sans", 11)
    for line in fit_lines(draw, summary, summ_font, width, 2):
        draw.text((x, hy), line, font=summ_font, fill=SUMMARY)
        hy += 14


def draw_columns(draw, top):
    col_w = (PAGE_W - 2 * MARGIN - 2 * GUTTER) / 3
    starts = [MARGIN + i * (col_w + GUTTER) for i in range(3)]
    heading_font = load_font("sans_b", 14)
    slot = 80
    for idx, (heading, stories) in enumerate(COLUMNS):
        x = starts[idx]
        draw.text((x, top), heading, font=heading_font, fill=ACCENT)
        draw.line([(x, top + 20), (x + col_w, top + 20)], fill=ACCENT, width=2)
        story_y = top + 30
        for tag, headline, summary in stories:
            draw_story(draw, x, story_y, tag, headline, summary, col_w)
            story_y += slot
    return top + 30 + 8 * slot + 4


def draw_footer(draw, y):
    draw.line([(MARGIN, y), (PAGE_W - MARGIN, y)], fill=FG, width=1)
    foot_font = load_font("sans", 11)
    foot = ("25 stories from Sunday 29 November 2026  ·  Sources: Reuters, AP, "
            "BBC, Al Jazeera and others")
    foot_w = draw.textlength(foot, font=foot_font)
    draw.text(((PAGE_W - foot_w) / 2, y + 6), foot, font=foot_font, fill=MUTED)


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), BG)
    draw = ImageDraw.Draw(page)
    draw_masthead(draw)
    below_lead = draw_lead(draw)
    foot_y = draw_columns(draw, below_lead + 22)
    draw_footer(draw, foot_y)
    return page


if __name__ == "__main__":
    build_page().save("entry.png", optimize=True)
    print("saved entry.png (1024, 1024)")
