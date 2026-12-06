#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page as a 1024x1024 PNG.

Everything on the page is drawn with Pillow from the story data embedded
below: no network, no downloaded assets, no randomness. Running this file
twice produces byte-identical output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (178, 34, 34)
NAVY = (24, 42, 74)
GOLD = (201, 162, 74)
GREY = (90, 86, 78)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=RED)


def source_line(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=GREY)

def scene_courthouse(draw, x0, y0, x1, y1):
    """Lead scene: a courthouse facade in navy and gold."""
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    # sky glow
    draw.ellipse([x0 + 30, y0 + 18, x0 + 130, y0 + 118], fill=(52, 74, 112))
    # pediment
    cx = (x0 + x1) // 2
    draw.polygon([(cx - 130, y0 + 118), (cx + 130, y0 + 118),
                  (cx, y0 + 58)], fill=GOLD)
    draw.ellipse([cx - 16, y0 + 84, cx + 16, y0 + 116], fill=NAVY)
    # columns
    for i in range(5):
        cx_col = x0 + 46 + i * 68
        draw.rectangle([cx_col - 11, y0 + 128, cx_col + 11, y1 - 52],
                       fill=(232, 226, 208))
        draw.rectangle([cx_col - 15, y0 + 122, cx_col + 15, y0 + 130],
                       fill=(232, 226, 208))
        draw.rectangle([cx_col - 15, y1 - 58, cx_col + 15, y1 - 50],
                       fill=(232, 226, 208))
    # steps
    for j in range(3):
        draw.rectangle([x0 + 18 + j * 10, y1 - 46 + j * 12,
                        x1 - 18 - j * 10, y1 - 34 + j * 12],
                       fill=(200, 192, 172))
    # flag
    draw.rectangle([x1 - 52, y0 + 26, x1 - 49, y0 + 96], fill=(232, 226, 208))
    draw.polygon([(x1 - 49, y0 + 26), (x1 - 12, y0 + 34), (x1 - 49, y0 + 44)],
                 fill=RED)


def scene_mine(draw, x0, y0, x1, y1):
    """Balochistan dusk: a mine headframe against a setting sun."""
    bands = [(214, 128, 74), (196, 96, 74), (150, 74, 84), (96, 64, 92)]
    bh = (y1 - y0) // 4
    for i, col in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=col)
    # sun
    draw.ellipse([x0 + 52, y0 + 26, x0 + 112, y0 + 86], fill=(247, 214, 150))
    # distant hills
    draw.polygon([(x0, y1 - 34), (x0 + 90, y1 - 78), (x0 + 190, y1 - 40),
                  (x0 + 260, y1 - 70), (x1, y1 - 36), (x1, y1), (x0, y1)],
                 fill=(74, 52, 74))
    # headframe (A-frame tower with wheel)
    bx = x0 + (x1 - x0) // 2
    draw.polygon([(bx - 46, y1 - 22), (bx - 12, y0 + 44), (bx + 12, y0 + 44),
                  (bx + 46, y1 - 22)], outline=(30, 22, 30), width=5)
    draw.line([(bx - 30, y1 - 60), (bx + 30, y1 - 60)], fill=(30, 22, 30),
              width=4)
    draw.line([(bx - 40, y1 - 30), (bx + 40, y1 - 30)], fill=(30, 22, 30),
              width=4)
    draw.ellipse([bx - 14, y0 + 30, bx + 14, y0 + 58], outline=(30, 22, 30),
                 width=4)
    # ground
    draw.rectangle([x0, y1 - 22, x1, y1], fill=(40, 30, 34))


def scene_tunnel(draw, x0, y0, x1, y1):
    """Expressway tunnel: concentric arches, orange glow, road markings."""
    draw.rectangle([x0, y0, x1, y1], fill=(38, 38, 44))
    cx = (x0 + x1) // 2
    # arch rings, all inside the scene box
    for r, col in [(54, (74, 74, 84)), (42, (104, 104, 116)),
                   (30, (150, 150, 164))]:
        draw.arc([cx - r, y0 + 10, cx + r, y0 + 10 + 2 * r], 180, 360,
                 fill=col, width=5)
    # glow at the tunnel mouth
    draw.ellipse([cx - 26, y0 + 52, cx + 26, y0 + 104], fill=(238, 128, 40))
    draw.ellipse([cx - 15, y0 + 64, cx + 15, y0 + 92], fill=(250, 190, 90))
    # road
    draw.polygon([(x0 + 26, y1), (cx - 30, y0 + 100), (cx + 30, y0 + 100),
                  (x1 - 26, y1)], fill=(22, 22, 26))
    for i in range(2):
        y = y0 + 106 + i * 7
        w = 2 + i * 2
        draw.rectangle([cx - w, y, cx + w, y + 4], fill=(240, 200, 90))


def scene_crypto(draw, x0, y0, x1, y1):
    """Cryptography: circuit traces, a key, and faint binary."""
    draw.rectangle([x0, y0, x1, y1], fill=(16, 52, 54))
    small = font(SANS, 13)
    # faint binary rows
    for r in range(5):
        bits = "".join("1" if (i * 7 + r * 3) % 5 == 0 else "0"
                       for i in range(26))
        draw.text((x0 + 8, y0 + 6 + r * 20), bits, font=small,
                  fill=(38, 92, 94))
    # circuit traces (kept inside the scene box)
    for (sx, sy, ex, ey) in [(x0 + 14, y0 + 104, x0 + 64, y0 + 104),
                             (x0 + 64, y0 + 104, x0 + 64, y0 + 114),
                             (x0 + 64, y0 + 114, x0 + 120, y0 + 114),
                             (x1 - 14, y0 + 14, x1 - 70, y0 + 14),
                             (x1 - 70, y0 + 14, x1 - 70, y0 + 30),
                             (x1 - 70, y0 + 30, x1 - 120, y0 + 30)]:
        draw.line([(sx, sy), (ex, ey)], fill=GOLD, width=3)
    for (px, py) in [(x0 + 14, y0 + 104), (x0 + 120, y0 + 114),
                     (x1 - 14, y0 + 14), (x1 - 120, y0 + 30)]:
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=GOLD)
    # key
    kx, ky = x0 + 118, y0 + 58
    draw.ellipse([kx - 24, ky - 24, kx + 24, ky + 24], outline=GOLD, width=5)
    draw.line([(kx + 20, ky + 16), (kx + 58, ky + 54)], fill=GOLD, width=5)
    draw.line([(kx + 42, ky + 38), (kx + 54, ky + 26)], fill=GOLD, width=4)
    draw.line([(kx + 52, ky + 48), (kx + 64, ky + 36)], fill=GOLD, width=4)

LEAD = {
    "kicker": "UNITED STATES  •  JUSTICE",
    "headline": "US military executes Fort Hood attacker by firing squad",
    "caption": ("Nidal Hasan, who killed 13 people at the Texas base in 2009, "
                "was pronounced dead at 1.17pm local time — the first US "
                "military execution since 1961."),
    "source": "CNN  •  BBC — 6 December 2026",
    "scene": scene_courthouse,
}

CARDS = [
    {
        "kicker": "PAKISTAN  •  SECURITY",
        "headline": "Eight hostages die in Pakistan mine attack",
        "caption": ("Gunmen stormed Barrick's Reko Diq camp, killing eight "
                    "hostages. Troops killed all seven attackers."),
        "source": "BBC  •  SCMP — 6 December 2026",
        "scene": scene_mine,
    },
    {
        "kicker": "CHINA  •  DISASTER",
        "headline": "Tunnel fire in China kills 26",
        "caption": ("A truck caught fire in a Fujian expressway tunnel. "
                    "Twenty-six people trapped behind the blaze were killed."),
        "source": "Reuters  •  BBC — 6 December 2026",
        "scene": scene_tunnel,
    },
    {
        "kicker": "TECHNOLOGY  •  SECURITY",
        "headline": "AI models find cracks in internet cryptography",
        "caption": ("OpenAI and Anthropic say unreleased models found "
                    "weaknesses in the maths behind online security."),
        "source": "The Verge  •  The Block — 6 December 2026",
        "scene": scene_crypto,
    },
]

ALSO_ON = [
    "Brentford 1–1 Man City — Thiago's 88th-minute leveller denies the champions",
    "Saudi coalition launches 'decisive response' as Houthis threaten Riyadh",
    "Trump names Mike Waltz White House press secretary from 1 January",
    "Greece's tax website taken offline after a cyber-attack, Athens says",
]

FOOTER = ("Sunday 6 December 2026  •  Sources: CNN, BBC, Reuters, The Verge, "
          "The Block, SCMP, Dateline Wire — full source list in the README")


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26  # outer margin

    # ---- masthead ----
    title_f = font(SERIF_B, 56)
    d.text(((W - d.textlength("THE WORLD IN ONE DAY", font=title_f)) / 2, 30),
           "THE WORLD IN ONE DAY", font=title_f, fill=INK)
    d.line([(mx, 104), (W - mx, 104)], fill=RULE, width=3)
    d.line([(mx, 110), (W - mx, 110)], fill=RULE, width=1)
    sub_f = font(SANS_B, 19)
    sub = "SUNDAY 6 DECEMBER 2026  •  THE DAY'S NEWS IN ONE PAGE"
    d.text(((W - d.textlength(sub, font=sub_f)) / 2, 118), sub, font=sub_f,
           fill=RED)

    # ---- lead story ----
    ly0, ly1 = 150, 452
    d.rectangle([mx, ly0, W - mx, ly1], outline=RULE, width=2)
    sx0, sx1 = 636, W - mx
    LEAD["scene"](d, sx0, ly0 + 2, sx1, ly1 - 2)
    d.line([(sx0 - 2, ly0), (sx0 - 2, ly1)], fill=RULE, width=2)
    tx = mx + 16
    kicker(d, tx, ly0 + 16, LEAD["kicker"], font(SANS_B, 16))
    d.line([(tx, ly0 + 42), (tx + 120, ly0 + 42)], fill=RED, width=3)
    hl_f = font(SERIF_B, 40)
    lines = wrap(d, LEAD["headline"], hl_f, 560)
    assert len(lines) <= 3, f"lead headline {len(lines)} lines"
    y = draw_wrapped(d, tx, ly0 + 56, lines, hl_f, INK, 42)
    cap_f = font(SANS, 18)
    cap_lines = wrap(d, LEAD["caption"], cap_f, 560)
    assert len(cap_lines) <= 3, f"lead caption {len(cap_lines)} lines"
    y = draw_wrapped(d, tx, y + 8, cap_lines, cap_f, INK, 22)
    assert y <= ly1 - 40, "lead caption overflows into source line"
    source_line(d, tx, ly1 - 34, LEAD["source"], font(SANS_B, 15))

    # ---- three smaller stories ----
    cy0, cy1 = 466, 772
    cw, gap = 316, 12
    for i, card in enumerate(CARDS):
        cx0 = mx + i * (cw + gap)
        cx1 = cx0 + cw
        d.rectangle([cx0, cy0, cx1, cy1], outline=RULE, width=2)
        card["scene"](d, cx0 + 2, cy0 + 2, cx1 - 2, cy0 + 122)
        d.line([(cx0, cy0 + 124), (cx1, cy0 + 124)], fill=RULE, width=2)
        tx = cx0 + 12
        kicker(d, tx, cy0 + 136, card["kicker"], font(SANS_B, 13))
        h_f = font(SERIF_B, 21)
        lines = wrap(d, card["headline"], h_f, cw - 24)
        assert len(lines) <= 2, f"card headline {len(lines)} lines: {lines}"
        y = draw_wrapped(d, tx, cy0 + 156, lines, h_f, INK, 26)
        c_f = font(SANS, 15)
        cap_lines = wrap(d, card["caption"], c_f, cw - 24)
        assert len(cap_lines) <= 3, f"card caption {len(cap_lines)} lines"
        y = draw_wrapped(d, tx, y + 4, cap_lines, c_f, INK, 19)
        assert y <= cy1 - 34, "card caption overflows into source line"
        source_line(d, tx, cy1 - 28, card["source"], font(SANS_B, 12))

    # ---- ALSO ON strip ----
    ay0, ay1 = 786, 928
    d.rectangle([mx, ay0, W - mx, ay1], outline=RULE, width=2)
    d.rectangle([mx, ay0, W - mx, ay0 + 34], fill=INK)
    d.text((mx + 12, ay0 + 6), "ALSO ON THIS DAY", font=font(SANS_B, 17),
           fill=(247, 242, 231))
    a_f = font(SANS, 16)
    y = ay0 + 42
    for item in ALSO_ON:
        d.rectangle([mx + 12, y + 6, mx + 22, y + 16], fill=RED)
        d.text((mx + 30, y), item, font=a_f, fill=INK)
        y += 24

    # ---- footer ----
    f_f = font(SANS, 14)
    d.text(((W - d.textlength(FOOTER, font=f_f)) / 2, 946), FOOTER,
           font=f_f, fill=GREY)
    d.line([(mx, 976), (W - mx, 976)], fill=GREY, width=1)
    end_f = font(SERIF, 14)
    end = "One day. One page. The world."
    d.text(((W - d.textlength(end, font=end_f)) / 2, 984), end,
           font=end_f, fill=GREY)

    img.save(path, format="PNG", compress_level=6)
    return path


if __name__ == "__main__":
    out = os.environ.get("RENDER_OUT", "entry.png")
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
