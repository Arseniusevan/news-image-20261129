"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed story data, fixed fonts, no randomness, no network,
no timestamps. Run: python3 generate_image.py  ->  entry.png
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 248, 238)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (20, 20, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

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


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w, max_lines):
    """Wrap text to at most max_lines lines of at most max_w pixels."""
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
        if len(lines) == max_lines:
            break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    # If text was cut off, mark the last line.
    if len(lines) == max_lines and cur and lines[-1] != cur:
        last = lines[-1]
        while last and draw.textlength(last + " ...", font=fnt) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else ""
        lines[-1] = (last + " ...").strip()
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # side margin

    # --- Masthead ---
    f_mast = font(SERIF_B, 44)
    title = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 22), title,
           font=f_mast, fill=INK)
    f_date = font(SANS_B, 21)
    date = "SUNDAY, 29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 76), date,
           font=f_date, fill=RED)
    f_sub = font(SERIF, 15)
    sub = "One day's world news, summed up in a single image"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 106), sub,
           font=f_sub, fill=GREY)
    d.line([(mx, 132), (W - mx, 132)], fill=RULE, width=3)
    d.line([(mx, 137), (W - mx, 137)], fill=RED, width=1)

    # --- Lead story ---
    y = 150
    f_kick = font(SANS_B, 12)
    d.text((mx, y), LEAD["tag"], font=f_kick, fill=RED)
    y += 18
    f_lead_h = font(SERIF_B, 27)
    for line in wrap(d, LEAD["headline"], f_lead_h, W - 2 * mx, 2):
        d.text((mx, y), line, font=f_lead_h, fill=INK)
        y += 33
    f_lead_s = font(SANS, 14)
    for line in wrap(d, LEAD["summary"], f_lead_s, W - 2 * mx, 2):
        d.text((mx, y), line, font=f_lead_s, fill=(50, 48, 44))
        y += 19
    d.line([(mx, y + 8), (W - mx, y + 8)], fill=RULE, width=2)

    # --- Three columns ---
    col_w = (W - 2 * mx - 2 * 22) / 3
    col_x = [mx, mx + col_w + 22, mx + 2 * (col_w + 22)]
    top = y + 22
    f_col = font(SANS_B, 14)
    f_tag = font(SANS_B, 10)
    f_head = font(SANS_B, 14)
    f_sum = font(SANS, 11)
    slot = 80
    for ci, (chead, stories) in enumerate(COLUMNS):
        x = col_x[ci]
        d.text((x, top), chead, font=f_col, fill=RED)
        d.line([(x, top + 20), (x + col_w, top + 20)], fill=RED, width=2)
        sy = top + 30
        for tag, headline, summary in stories:
            d.text((x, sy), tag, font=f_tag, fill=RED)
            hy = sy + 13
            for line in wrap(d, headline, f_head, col_w, 2):
                d.text((x, hy), line, font=f_head, fill=INK)
                hy += 17
            for line in wrap(d, summary, f_sum, col_w, 2):
                d.text((x, hy), line, font=f_sum, fill=(60, 57, 52))
                hy += 14
            sy += slot
    foot_y = top + 30 + 8 * slot + 4
    d.line([(mx, foot_y), (W - mx, foot_y)], fill=RULE, width=1)
    f_foot = font(SANS, 11)
    foot = ("25 stories from Sunday 29 November 2026  ·  Sources: Reuters, AP, "
            "BBC, Al Jazeera and others")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, foot_y + 6), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
