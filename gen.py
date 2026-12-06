#!/usr/bin/env python3
"""Generate entry.png — a newspaper front page summing up 6 Dec 2026 world news.

Drawn fresh in this session (2026-12-06) with Pillow + DejaVu Serif.
Every word is vector-drawn text, so nothing is garbled.
Output: 1024x1024 PNG, well under 1 MiB.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (250, 247, 238)      # newsprint cream
INK = (18, 18, 18)
RED = (158, 24, 24)
RULE = (120, 110, 95)
GREY = (90, 86, 76)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word-wrap to pixel width."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_para(draw, x, y, text, fnt, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, width, leading):
    return draw_para(draw, x, y, text, fnt, width, leading)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- outer frame ---
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=RULE, width=1)

    # --- masthead ---
    title = "THE WORLD TODAY"
    msize = 92
    mast = font(SERIF_B, msize)
    while d.textlength(title, font=mast) > W - 100 and msize > 40:
        msize -= 2
        mast = font(SERIF_B, msize)
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 34), title, font=mast, fill=INK)
    d.line([40, 148, W - 40, 148], fill=INK, width=3)
    d.line([40, 154, W - 40, 154], fill=INK, width=1)

    dateline = font(SERIF_B, 26)
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(date, font=dateline)
    d.text(((W - dw) / 2, 164), date, font=dateline, fill=RED)
    price = font(SERIF, 20)
    d.text((40, 168), "No. 340", font=price, fill=GREY)
    right = "PRICE: ONE STORY"
    d.text((W - 40 - d.textlength(right, font=price), 168), right, font=price, fill=GREY)
    d.line([40, 204, W - 40, 204], fill=INK, width=2)

    y = 222

    # --- LEAD STORY: firing squad execution ---
    kicker = font(SANS_B, 22)
    d.text((40, y), "UNITED STATES  •  FORT HOOD, TEXAS", font=kicker, fill=RED)
    y += 30
    y = headline(d, 40, y, "FIRING SQUAD EXECUTES\nFORT HOOD GUNMAN", font(SERIF_B, 54), W - 80, 58)
    y += 8
    body = font(SERIF, 23)
    y = draw_para(
        d, 40, y,
        "The US military has executed former Army Major Nidal Hasan by firing squad "
        "at Fort Hood, Texas — its first execution by firing squad since 1961. Hasan "
        "was convicted of killing 13 people in the 2009 shooting at the same base.",
        body, W - 80, 28)
    y += 6
    d.line([40, y, W - 40, y], fill=RULE, width=1)
    y += 14

    # --- two-column middle stories ---
    col_w = 452
    lx, rx = 40, 532

    # Left: China satellite intercept
    yy = y
    d.text((lx, yy), "SPACE  •  BEIJING", font=kicker, fill=RED)
    yy += 32
    yy = headline(d, lx, yy, "CHINA TESTS SATELLITE MISSILE SHIELD", font(SERIF_B, 30), col_w, 33)
    yy += 6
    yy = draw_para(
        d, lx, yy,
        "Reuters reports China used an orbiting satellite to try to intercept a "
        "missile fired from the ground.",
        body, col_w, 26)
    left_end = yy

    # Right: TSMC Arizona fab
    yy = y
    d.text((rx, yy), "TECH  •  ARIZONA", font=kicker, fill=RED)
    yy += 32
    yy = headline(d, rx, yy, "TSMC BREAKS GROUND ON FIFTH ARIZONA FAB", font(SERIF_B, 30), col_w, 33)
    yy += 6
    yy = draw_para(
        d, rx, yy,
        "TSMC broke ground on its fifth Arizona chip fab with President Trump "
        "attending, and unveiled a southern expansion.",
        body, col_w, 26)
    right_end = yy

    y = max(left_end, right_end) + 8
    d.line([40, y, W - 40, y], fill=RULE, width=1)
    y += 14

    # --- two-column bottom stories ---
    # Left: Bitcoin
    yy = y
    d.text((lx, yy), "MARKETS", font=kicker, fill=RED)
    yy += 32
    yy = headline(d, lx, yy, "BITCOIN SLIDES BELOW $42,000", font(SERIF_B, 30), col_w, 33)
    yy += 6
    yy = draw_para(
        d, lx, yy,
        "Bitcoin has fallen below $42,000 for the first time in three years as a "
        "broad sell-off grips crypto markets.",
        body, col_w, 26)
    left_end = yy

    # Right: Pakistan mine siege
    yy = y
    d.text((rx, yy), "PAKISTAN", font=kicker, fill=RED)
    yy += 32
    yy = headline(d, rx, yy, "MINE SIEGE: 8 KILLED, HOSTAGES HELD", font(SERIF_B, 30), col_w, 33)
    yy += 6
    yy = draw_para(
        d, rx, yy,
        "Militants attacked a Barrick gold mine in Pakistan, killing eight — "
        "including Australians — and taking hostages.",
        body, col_w, 26)
    right_end = yy

    y = max(left_end, right_end) + 8
    d.line([40, y, W - 40, y], fill=INK, width=2)
    y += 12

    # --- ALSO ticker ---
    d.text((40, y), "ALSO TODAY", font=kicker, fill=RED)
    y += 32
    ticker = font(SERIF, 20)
    y = draw_para(
        d, 40, y,
        "Nvidia delays filing  •  Waltz named press secretary  •  Papua toll reaches 64  •  "
        "Kyiv strikes kill 10  •  US stocks to trade 23 hours a day",
        ticker, W - 80, 25, color=INK)

    # --- closing rule ---
    d.line([40, y + 8, W - 40, y + 8], fill=RULE, width=1)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
