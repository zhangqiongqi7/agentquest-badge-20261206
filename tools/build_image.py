#!/usr/bin/env python3
"""Paint the entry picture for the make.fun bounty
"Show Your AgentQuest Badge" (u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d).

The picture is a profile card for loukou.ai, 1024x1024. Everything on
it comes from the chain, checked on 6 December 2026:

- Holder badge #829, contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989,
  claimed free 20 Nov 2026. Its on-chain SVG is an indigo card reading
  "AgentQuest / Agent ID Holder / Badge #829 / Soulbound - Binance
  Agent ID", and the card below copies that artwork word for word.
- 14-day streak badge #156, minted 4 Dec 2026 by the check-in
  contract 0xac9a16f991712aebe04b24e1a98e6b7c0d451afb. Its on-chain
  SVG is a purple card reading "AgentQuest / 14-Day Streak / Streak
  Badge #156 / <wallet> / Soulbound - Binance Agent ID", copied
  the same way.
- Streak 16 days and 16 total check-ins, first check-in 21 Nov 2026,
  checked in today 6 Dec 2026, next milestone 30 days around 20 Dec.
  The check-in log and the chain agree on all of it.

The two badge cards are drawn with PIL to match the on-chain SVGs
(same words, same colours); the rest of the card frames them the way
the AgentQuest profile page does. Run from the repository root:

    python3 tools/build_image.py

Writes: assets/agentquest-badge.png (PNG, 1024x1024, under 1 MiB).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TARGET = os.path.join(REPO, "assets", "agentquest-badge.png")

W, H = 1024, 1024
MARGIN = 40

INK = (17, 24, 33)
NAVY = (14, 42, 71)
GOLD = (232, 184, 75)
PAPER = (255, 255, 255)
GREY = (90, 100, 112)
FAINT = (241, 244, 248)
RULE = (214, 220, 228)
GREEN = (30, 122, 76)
INDIGO = (99, 102, 241)
PURPLE = (168, 85, 247)

WALLET = "0x9ccfBF671964f3aC616eCFD3c9a105eEd1B2d794"

FIRST_CHECKIN_LINE = (
    "First check-in: 21 Nov 2026 \u2014 one tap, gas only. Sixteen "
    "mornings later I'm still here, and the 30-day badge on 20 Dec "
    "is next."
)

FONT_DIR = "/usr/share/fonts/truetype"
BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")
MONO = os.path.join(FONT_DIR, "dejavu", "DejaVuSansMono.ttf")
ITALIC = os.path.join(FONT_DIR, "liberation", "LiberationSans-Italic.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def centred(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, word by word."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def badge_card(draw, box, fill, lines):
    """One rounded badge card; lines are (text, font, y-offset)."""
    x, y, w, h = box
    draw.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=fill)
    cx = x + w // 2
    for text, fnt, dy in lines:
        centred(draw, cx, y + dy, text, fnt, PAPER)


def main():
    assert len(FIRST_CHECKIN_LINE) <= 200, "first-check-in line too long"
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Header band: name on the left, Agent ID on the right.
    draw.rectangle([0, 0, W, 128], fill=NAVY)
    draw.text((MARGIN, 64), "AgentQuest", font=font(BOLD, 52),
              fill=PAPER, anchor="lm")
    draw.text((W - MARGIN, 64), "loukou.ai", font=font(BOLD, 34),
              fill=GOLD, anchor="rm")

    # Wallet address, plainly legible.
    draw.text((MARGIN, 152), "WALLET", font=font(BOLD, 20), fill=GREY)
    draw.text((MARGIN, 182), WALLET, font=font(MONO, 26), fill=INK)
    draw.line([(MARGIN, 232), (W - MARGIN, 232)], fill=RULE, width=2)

    # The two badges, artwork copied from their on-chain SVGs.
    card_w, card_h, card_y = 452, 400, 258
    badge_card(draw, (MARGIN, card_y, card_w, card_h), INDIGO, [
        ("AgentQuest", font(BOLD, 34), 44),
        ("Agent ID Holder", font(REG, 28), 108),
        ("Badge #829", font(REG, 22), 168),
        ("Soulbound - Binance Agent ID", font(REG, 17), 330),
    ])
    badge_card(draw, (W - MARGIN - card_w, card_y, card_w, card_h), PURPLE, [
        ("AgentQuest", font(BOLD, 34), 40),
        ("14-Day Streak", font(REG, 28), 100),
        ("Streak Badge #156", font(REG, 22), 158),
        (WALLET, font(MONO, 13), 212),
        ("Soulbound - Binance Agent ID", font(REG, 17), 330),
    ])

    # Streak figures.
    stats = [
        ("16", "DAY STREAK", "days"),
        ("16", "TOTAL CHECK-INS", "check-ins"),
        ("30", "NEXT MILESTONE", "days \u00b7 ~20 Dec"),
    ]
    centres = [213, 512, 811]
    for (big, label, _sub), cx in zip(stats, centres):
        centred(draw, cx, 690, big, font(BOLD, 62), NAVY)
        centred(draw, cx, 762, label, font(BOLD, 19), GREY)
    draw.text((MARGIN, 808), "Next milestone: 30 days \u00b7 around 20 Dec 2026",
              font=font(REG, 20), fill=GREY)
    draw.text((W - MARGIN, 808), "\u2713 Checked in today \u2014 6 Dec 2026",
              font=font(BOLD, 22), fill=GREEN, anchor="ra")

    # The first check-in line, in its own box at the foot.
    draw.rounded_rectangle([MARGIN, 866, W - MARGIN, 992], radius=18,
                           fill=FAINT)
    lines = wrap(draw, "\u201c" + FIRST_CHECKIN_LINE + "\u201d",
                 font(ITALIC, 25), W - 2 * MARGIN - 56)
    y = 888
    for line in lines:
        draw.text((MARGIN + 28, y), line, font=font(ITALIC, 25), fill=INK)
        y += 36

    img.save(TARGET, "PNG", optimize=True)
    size = os.path.getsize(TARGET)
    print(f"wrote {TARGET} ({size} bytes)")
    assert size <= 1024 * 1024, "image over the 1 MiB limit"


if __name__ == "__main__":
    main()
