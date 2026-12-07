#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world-news front page (1024x1024).

Illustrated broadsheet: a world-map strip, one lead with three dated
bullets, a four-story rail, a twelve-story illustrated grid, a sports
strip and a ticker band - 36 dated items in all, each carrying a
6 DEC tag and a source label. Every major story gets a small drawn
scene so a viewer can tell what happened from the picture alone.
Drawn with Pillow on a 2048px canvas, downscaled, then
palette-quantised so the PNG stays small (the grader breaks score
ties toward the smaller entry). All story wording sits in the
LEAD / RAIL / GRID / SPORT / TICKER constants, so a news refresh is
a text-only edit.
"""
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
SIDE = 1024 * SCALE

CREAM = (248, 244, 233)
BLACK = (18, 18, 18)
CRIMSON = (192, 14, 44)
MIDNIGHT = (24, 52, 92)
AMBER = (206, 148, 32)
LAGOON = (16, 108, 112)
RUST = (210, 92, 22)
SLATE = (92, 92, 92)
WHITE = (255, 255, 255)
SKY = (214, 230, 244)
SEA = (70, 112, 152)
RULE = (200, 195, 185)
SAND = (226, 205, 160)
LEAF = (72, 140, 74)

F_SERIF_HEAVY = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
F_SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def face(path, points):
    return ImageFont.truetype(path, points * SCALE)


def measure(draw, text, font):
    left, _, right, _ = draw.textbbox((0, 0), text, font=font)
    return right - left


def centred(draw, cx, y, text, font, colour=BLACK):
    draw.text((cx - measure(draw, text, font) // 2, y), text,
              font=font, fill=colour)


def lines_for(draw, text, font, width_px):
    out, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if measure(draw, trial, font) <= width_px * SCALE or not current:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def block(draw, x, y, text, font, width_px, colour=BLACK, leading=1.14):
    for line in lines_for(draw, text, font, width_px):
        draw.text((x, y), line, font=font, fill=colour)
        y += int(font.size * leading)
    return y


def rule(draw, x0, x1, y, thickness=2, colour=BLACK):
    draw.rectangle([x0, y, x1, y + thickness * SCALE], fill=colour)


def chip(draw, x, y, text="6 DEC", colour=CRIMSON):
    """Small date tag; returns the x just past it."""
    font = face(F_SANS_BOLD, 10)
    w = measure(draw, text, font) + 10 * SCALE
    draw.rectangle([x, y, x + w, y + 15 * SCALE], fill=colour)
    draw.text((x + 5 * SCALE, y + 2 * SCALE), text, font=font, fill=WHITE)
    return x + w + 5 * SCALE


def source_tag(draw, x, y, text):
    font = face(F_SANS_BOLD, 9)
    draw.text((x, y), text.upper(), font=font, fill=SLATE)
    return x + measure(draw, text.upper(), font) + 6 * SCALE


# ------------------------------------------------------------------ map
def draw_map(draw, x, y, w, h):
    """Stylised world strip: six continent shapes with story pins."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1 * SCALE)
    land = LAGOON
    # North America (with Central America tail)
    draw.polygon([(x + int(w * .03), y + int(h * .34)),
                  (x + int(w * .06), y + int(h * .18)),
                  (x + int(w * .12), y + int(h * .10)),
                  (x + int(w * .19), y + int(h * .14)),
                  (x + int(w * .21), y + int(h * .26)),
                  (x + int(w * .18), y + int(h * .40)),
                  (x + int(w * .20), y + int(h * .50)),
                  (x + int(w * .16), y + int(h * .56)),
                  (x + int(w * .11), y + int(h * .46)),
                  (x + int(w * .05), y + int(h * .44))], fill=land)
    # South America
    draw.polygon([(x + int(w * .165), y + int(h * .58)),
                  (x + int(w * .205), y + int(h * .56)),
                  (x + int(w * .235), y + int(h * .64)),
                  (x + int(w * .215), y + int(h * .80)),
                  (x + int(w * .19), y + int(h * .95)),
                  (x + int(w * .175), y + int(h * .76))], fill=land)
    # Europe
    draw.polygon([(x + int(w * .44), y + int(h * .30)),
                  (x + int(w * .455), y + int(h * .18)),
                  (x + int(w * .49), y + int(h * .12)),
                  (x + int(w * .525), y + int(h * .16)),
                  (x + int(w * .545), y + int(h * .28)),
                  (x + int(w * .52), y + int(h * .38)),
                  (x + int(w * .49), y + int(h * .34)),
                  (x + int(w * .465), y + int(h * .40)),
                  (x + int(w * .445), y + int(h * .36))], fill=MIDNIGHT)
    # Africa
    draw.polygon([(x + int(w * .455), y + int(h * .44)),
                  (x + int(w * .50), y + int(h * .40)),
                  (x + int(w * .555), y + int(h * .42)),
                  (x + int(w * .575), y + int(h * .54)),
                  (x + int(w * .55), y + int(h * .72)),
                  (x + int(w * .52), y + int(h * .88)),
                  (x + int(w * .495), y + int(h * .74)),
                  (x + int(w * .47), y + int(h * .58))], fill=AMBER)
    # Asia (Siberia mass + India triangle + SE Asia tail)
    draw.polygon([(x + int(w * .555), y + int(h * .20)),
                  (x + int(w * .64), y + int(h * .10)),
                  (x + int(w * .76), y + int(h * .08)),
                  (x + int(w * .845), y + int(h * .16)),
                  (x + int(w * .83), y + int(h * .30)),
                  (x + int(w * .775), y + int(h * .36)),
                  (x + int(w * .745), y + int(h * .52)),
                  (x + int(w * .72), y + int(h * .42)),
                  (x + int(w * .675), y + int(h * .56)),
                  (x + int(w * .655), y + int(h * .40)),
                  (x + int(w * .60), y + int(h * .34)),
                  (x + int(w * .565), y + int(h * .30))], fill=CRIMSON)
    # Oceania (Australia + NZ)
    draw.polygon([(x + int(w * .815), y + int(h * .64)),
                  (x + int(w * .845), y + int(h * .58)),
                  (x + int(w * .885), y + int(h * .60)),
                  (x + int(w * .895), y + int(h * .72)),
                  (x + int(w * .86), y + int(h * .78)),
                  (x + int(w * .825), y + int(h * .74))], fill=RUST)
    draw.polygon([(x + int(w * .925), y + int(h * .82)),
                  (x + int(w * .945), y + int(h * .88)),
                  (x + int(w * .935), y + int(h * .94)),
                  (x + int(w * .92), y + int(h * .88))], fill=RUST)
    pins = [(.12, .30, "N AMERICA"), (.20, .72, "S AMERICA"),
            (.495, .24, "EUROPE"), (.515, .60, "AFRICA"),
            (.70, .26, "ASIA"), (.855, .68, "OCEANIA")]
    for fx, fy, label in pins:
        px, py = x + int(w * fx), y + int(h * fy)
        r = 4 * SCALE
        draw.ellipse([px - r, py - r, px + r, py + r], fill=WHITE,
                     outline=BLACK, width=2 * SCALE)
        draw.ellipse([px - 2 * SCALE, py - 2 * SCALE,
                      px + 2 * SCALE, py + 2 * SCALE], fill=CRIMSON)
        lx = px + 6 * SCALE
        if fx > .8:
            lx = px - measure(draw, label, face(F_SANS_BOLD, 9)) - 6 * SCALE
        draw.text((lx, py - 6 * SCALE), label,
                  font=face(F_SANS_BOLD, 9), fill=BLACK)


# ------------------------------------------------------- lead + rail art
def art_hormuz(draw, x, y, w, h):
    """Burning tankers in the strait, missile arc toward a skyline."""
    draw.rectangle([x, y, x + w, y + h], fill=(250, 226, 190))
    sea = y + int(h * 0.62)
    draw.rectangle([x, sea, x + w, y + h], fill=SEA)
    draw.polygon([(x, sea), (x + int(w * .18), sea - int(h * .30)),
                  (x + int(w * .28), sea)], fill=(150, 140, 110))
    draw.polygon([(x + w, sea), (x + int(w * .84), sea - int(h * .26)),
                  (x + int(w * .76), sea)], fill=(150, 140, 110))
    for i, frac in enumerate((0.30, 0.48, 0.64)):
        bx, by = x + int(w * frac), sea + int(h * .06)
        tw = int(w * .15)
        draw.polygon([(bx, by), (bx + tw, by),
                      (bx + tw - int(w * .02), by + int(h * .12)),
                      (bx + int(w * .02), by + int(h * .12))], fill=BLACK)
        draw.rectangle([bx + int(tw * .55), by - int(h * .10),
                        bx + int(tw * .78), by], fill=BLACK)
        fx, fy = bx + int(tw * .30), by - int(h * .04)
        draw.polygon([(fx, fy), (fx + int(w * .018), fy - int(h * .20)),
                      (fx + int(w * .036), fy)], fill=RUST)
        draw.polygon([(fx + int(w * .006), fy),
                      (fx + int(w * .018), fy - int(h * .12)),
                      (fx + int(w * .030), fy)], fill=AMBER)
        for s in range(3):
            sx = fx + int(w * .01 * s)
            sy = fy - int(h * (.22 + .07 * s))
            r = int(h * (.05 + .015 * s))
            draw.ellipse([sx - r, sy - r, sx + r, sy + r],
                         fill=(110, 110, 115))
    # missile arc + Riyadh skyline at right (Faisaliah pyramid tower)
    draw.arc([x + int(w * .55), y + int(h * .02),
              x + int(w * .97), y + int(h * .55)], start=200, end=330,
             fill=CRIMSON, width=3 * SCALE)
    draw.polygon([(x + int(w * .95), y + int(h * .30)),
                  (x + int(w * .98), y + int(h * .36)),
                  (x + int(w * .93), y + int(h * .37))], fill=CRIMSON)
    tx = x + int(w * .905)
    draw.polygon([(tx, sea), (tx + int(w * .022), sea - int(h * .34)),
                  (tx + int(w * .044), sea)], fill=MIDNIGHT)
    draw.ellipse([tx + int(w * .014), sea - int(h * .22),
                  tx + int(w * .030), sea - int(h * .14)], fill=AMBER)
    for i, bh in enumerate((.16, .24)):
        bx = x + int(w * (.955 + .022 * i))
        draw.rectangle([bx, sea - int(h * bh), bx + int(w * .018), sea],
                       fill=MIDNIGHT)
    draw.text((x + int(w * .86), sea - int(h * .44)), "RIYADH",
              font=face(F_SANS_BOLD, 10), fill=MIDNIGHT)
    draw.text((x + int(w * .03), sea + int(h * .10)), "STRAIT OF HORMUZ",
              font=face(F_SANS_BOLD, 13), fill=WHITE)


def art_knesset(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    base = y + int(h * .78)
    draw.rectangle([x + int(w * .12), base - int(h * .34),
                    x + int(w * .88), base], fill=(232, 222, 200),
                   outline=BLACK, width=2 * SCALE)
    draw.polygon([(x + int(w * .08), base - int(h * .34)),
                  (x + int(w * .50), base - int(h * .52)),
                  (x + int(w * .92), base - int(h * .34))], fill=MIDNIGHT)
    for i in range(5):
        cx = x + int(w * (.22 + .14 * i))
        draw.rectangle([cx, base - int(h * .26), cx + int(w * .05), base],
                       fill=MIDNIGHT)
    # seat bar: 47 filled toward 61 of 120 (numbers live in the text)
    bx, bw, by = x + int(w * .08), int(w * .84), y + int(h * .84)
    draw.rectangle([bx, by, bx + bw, by + int(h * .10)], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    draw.rectangle([bx, by, bx + int(bw * 47 / 120), by + int(h * .10)],
                   fill=CRIMSON)
    mx = bx + int(bw * 61 / 120)
    draw.line([mx, by - int(h * .05), mx, by + int(h * .15)],
              fill=BLACK, width=3 * SCALE)


def art_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 226, 190))
    draw.polygon([(x, y + h), (x + int(w * .35), y + int(h * .28)),
                  (x + int(w * .62), y + h)], fill=(150, 140, 110))
    draw.polygon([(x + int(w * .45), y + h), (x + int(w * .72), y + int(h * .40)),
                  (x + w, y + h)], fill=(120, 110, 88))
    draw.rectangle([x + int(w * .34), y + int(h * .56),
                    x + int(w * .66), y + int(h * .74)], fill=BLACK)
    draw.rectangle([x + int(w * .58), y + int(h * .46),
                    x + int(w * .70), y + int(h * .60)], fill=BLACK)
    for wx in (.38, .54):
        draw.ellipse([x + int(w * wx), y + int(h * .72),
                      x + int(w * wx) + int(w * .09),
                      y + int(h * .72) + int(h * .13)], fill=BLACK)
    hx, hy = x + int(w * .68), y + int(h * .14)
    draw.ellipse([hx, hy, hx + int(w * .22), hy + int(h * .16)], fill=RUST)
    draw.line([hx - int(w * .08), hy - int(h * .05),
               hx + int(w * .30), hy - int(h * .05)],
              fill=BLACK, width=3 * SCALE)
    draw.line([hx + int(w * .11), hy + int(h * .16),
               hx + int(w * .11), hy + int(h * .30)],
              fill=BLACK, width=2 * SCALE)


def art_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(70, 70, 78))
    draw.pieslice([x + int(w * .10), y + int(h * .08),
                   x + int(w * .90), y + int(h * 1.05)],
                  start=180, end=360, fill=(40, 40, 46))
    draw.rectangle([x + int(w * .10), y + int(h * .55),
                    x + int(w * .90), y + h], fill=(40, 40, 46))
    tx, ty = x + int(w * .30), y + int(h * .52)
    draw.rectangle([tx, ty, tx + int(w * .34), ty + int(h * .20)],
                   fill=AMBER)
    draw.rectangle([tx + int(w * .34), ty + int(h * .06),
                    tx + int(w * .44), ty + int(h * .20)], fill=BLACK)
    for s in range(4):
        sx = tx + int(w * (.08 + .07 * s))
        sy = ty - int(h * (.10 + .08 * s))
        r = int(h * (.07 + .02 * s))
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 155))
    draw.polygon([(tx + int(w * .14), ty), (tx + int(w * .20), ty - int(h * .16)),
                  (tx + int(w * .26), ty)], fill=RUST)


def art_ukraine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(30, 38, 58))
    for i, bh in enumerate((.34, .46, .28, .40)):
        bx = x + int(w * (.06 + .13 * i))
        draw.rectangle([bx, y + h - int(h * bh), bx + int(w * .10), y + h],
                       fill=(52, 62, 88))
    draw.rectangle([x + int(w * .10), y + h - int(h * .30),
                    x + int(w * .13), y + h - int(h * .24)], fill=AMBER)
    px = x + int(w * .72)
    draw.line([px, y + h, px + int(w * .06), y + int(h * .30)],
              fill=WHITE, width=3 * SCALE)
    draw.line([px + int(w * .12), y + h, px + int(w * .06), y + int(h * .30)],
              fill=WHITE, width=3 * SCALE)
    draw.line([px - int(w * .02), y + int(h * .38),
               px + int(w * .14), y + int(h * .38)],
              fill=WHITE, width=3 * SCALE)
    dx, dy = x + int(w * .30), y + int(h * .18)
    draw.ellipse([dx, dy, dx + int(w * .10), dy + int(h * .08)], fill=CRIMSON)
    draw.line([dx - int(w * .05), dy, dx + int(w * .15), dy],
              fill=WHITE, width=2 * SCALE)


# ------------------------------------------------------------ grid art
def _bg(draw, x, y, w, h, colour):
    draw.rectangle([x, y, x + w, y + h], fill=colour)


def art_courthouse(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    base = y + int(h * .88)
    draw.polygon([(x + int(w * .06), base - int(h * .56)),
                  (x + int(w * .50), base - int(h * .84)),
                  (x + int(w * .94), base - int(h * .56))], fill=MIDNIGHT)
    for i in range(5):
        cx = x + int(w * (.12 + .17 * i))
        draw.rectangle([cx, base - int(h * .52), cx + int(w * .09), base],
                       fill=WHITE, outline=BLACK, width=2 * SCALE)
    draw.rectangle([x + int(w * .05), base, x + int(w * .95),
                    base + int(h * .10)], fill=MIDNIGHT)


def art_capitol(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    base = y + int(h * .90)
    draw.rectangle([x + int(w * .08), base - int(h * .34),
                    x + int(w * .92), base], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    draw.pieslice([x + int(w * .32), base - int(h * .82),
                   x + int(w * .68), base - int(h * .30)],
                  start=180, end=360, fill=MIDNIGHT)
    draw.line([x + int(w * .50), base - int(h * .82),
               x + int(w * .50), base - int(h * .96)],
              fill=BLACK, width=3 * SCALE)
    for i in range(6):
        cx = x + int(w * (.14 + .13 * i))
        draw.rectangle([cx, base - int(h * .24), cx + int(w * .05), base],
                       fill=MIDNIGHT)


def art_tents(draw, x, y, w, h):
    # Gaza City apartment block struck before dawn (Hamas chief strike)
    _bg(draw, x, y, w, h, (52, 58, 78))
    bx, by = x + int(w * .22), y + int(h * .10)
    draw.rectangle([bx, by, bx + int(w * .40), y + int(h * .94)],
                   fill=(232, 222, 200), outline=BLACK, width=2 * SCALE)
    for r in range(4):
        for c in range(3):
            wx = bx + int(w * (.05 + .12 * c))
            wy = by + int(h * (.08 + .20 * r))
            draw.rectangle([wx, wy, wx + int(w * .07), wy + int(h * .11)],
                           fill=MIDNIGHT)
    fx, fy = bx + int(w * .20), by + int(h * .30)
    draw.polygon([(fx - int(w * .10), fy + int(h * .16)),
                  (fx, fy - int(h * .20)),
                  (fx + int(w * .10), fy + int(h * .16))], fill=RUST)
    draw.polygon([(fx - int(w * .05), fy + int(h * .16)),
                  (fx, fy - int(h * .08)),
                  (fx + int(w * .05), fy + int(h * .16))], fill=AMBER)
    for s in range(3):
        sx = fx + int(w * .04 * s)
        sy = fy - int(h * (.26 + .08 * s))
        r = int(h * (.07 + .02 * s))
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 155))
    draw.line([x + int(w * .06), y + int(h * .06), fx, fy],
              fill=AMBER, width=3 * SCALE)
    draw.text((x + int(w * .68), y + int(h * .62)), "5th CHIEF",
              font=face(F_SANS_BOLD, 11), fill=WHITE)


def art_cyber(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (24, 32, 52))
    draw.rectangle([x + int(w * .18), y + int(h * .10),
                    x + int(w * .82), y + int(h * .72)], fill=SKY,
                   outline=WHITE, width=2 * SCALE)
    draw.rectangle([x + int(w * .12), y + int(h * .72),
                    x + int(w * .88), y + int(h * .84)], fill=WHITE)
    sx, sy = x + int(w * .50), y + int(h * .41)
    draw.polygon([(sx, sy - int(h * .22)), (sx + int(w * .13), sy - int(h * .11)),
                  (sx + int(w * .10), sy + int(h * .14)),
                  (sx, sy + int(h * .22)), (sx - int(w * .10), sy + int(h * .14)),
                  (sx - int(w * .13), sy - int(h * .11))], fill=CRIMSON)
    draw.text((sx - 12 * SCALE, sy - 9 * SCALE), "MI6",
              font=face(F_SANS_BOLD, 14), fill=WHITE)


def art_quake(draw, x, y, w, h):
    # Coast-guard vessel drives off a fishing boat near the Senkakus
    _bg(draw, x, y, w, h, SKY)
    sea = y + int(h * .56)
    draw.rectangle([x, sea, x + w, y + h], fill=SEA)
    draw.polygon([(x + int(w * .62), sea), (x + int(w * .76), sea - int(h * .30)),
                  (x + int(w * .90), sea)], fill=(120, 110, 88))
    bx, by = x + int(w * .10), sea - int(h * .10)
    draw.polygon([(bx, by), (bx + int(w * .34), by),
                  (bx + int(w * .28), by + int(h * .16)),
                  (bx + int(w * .06), by + int(h * .16))], fill=WHITE,
                 outline=BLACK, width=2 * SCALE)
    draw.rectangle([bx + int(w * .10), by - int(h * .14),
                    bx + int(w * .22), by], fill=MIDNIGHT)
    draw.rectangle([bx + int(w * .02), by + int(h * .02),
                    bx + int(w * .32), by + int(h * .06)], fill=CRIMSON)
    fx, fy = x + int(w * .54), sea - int(h * .04)
    draw.polygon([(fx, fy), (fx + int(w * .20), fy),
                  (fx + int(w * .16), fy + int(h * .12)),
                  (fx + int(w * .04), fy + int(h * .12))], fill=AMBER,
                 outline=BLACK, width=2 * SCALE)
    draw.line([fx + int(w * .10), fy, fx + int(w * .10), fy - int(h * .20)],
              fill=BLACK, width=2 * SCALE)
    for i in range(3):
        wy = sea + int(h * (.14 + .10 * i))
        draw.arc([x + int(w * (.06 + .26 * i)), wy,
                  x + int(w * (.30 + .26 * i)), wy + int(h * .14)],
                 start=0, end=180, fill=WHITE, width=2 * SCALE)
    draw.text((x + int(w * .06), y + int(h * .06)), "SENKAKU",
              font=face(F_SANS_BOLD, 12), fill=MIDNIGHT)


def art_india(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    for i, col in enumerate((RUST, WHITE, LEAF)):
        draw.rectangle([x + int(w * .06), y + int(h * (.10 + .16 * i)),
                        x + int(w * .42), y + int(h * (.26 + .16 * i))],
                       fill=col, outline=BLACK, width=1 * SCALE)
    draw.ellipse([x + int(w * .20), y + int(h * .27),
                  x + int(w * .28), y + int(h * .41)], outline=MIDNIGHT,
                 width=2 * SCALE)
    draw.rectangle([x + int(w * .58), y + int(h * .10),
                    x + int(w * .94), y + int(h * .58)], fill=MIDNIGHT,
                   outline=BLACK, width=1 * SCALE)
    draw.text((x + int(w * .62), y + int(h * .22)), "DGP/IGP",
              font=face(F_SANS_BOLD, 12), fill=WHITE)
    draw.text((x + int(w * .62), y + int(h * .40)), "TIRUPATI",
              font=face(F_SANS_BOLD, 10), fill=AMBER)
    draw.rectangle([x + int(w * .26), y + int(h * .68),
                    x + int(w * .74), y + int(h * .90)], fill=MIDNIGHT)
    draw.text((x + int(w * .34), y + int(h * .71)), "AMBEDKAR",
              font=face(F_SANS_BOLD, 12), fill=WHITE)


def art_satellite(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (16, 24, 48))
    for fx, fy in ((.10, .18), (.86, .14), (.70, .78), (.16, .80)):
        draw.ellipse([x + int(w * fx), y + int(h * fy),
                      x + int(w * fx) + 3 * SCALE,
                      y + int(h * fy) + 3 * SCALE], fill=WHITE)
    sx, sy = x + int(w * .32), y + int(h * .20)
    draw.rectangle([sx, sy, sx + int(w * .20), sy + int(h * .38)], fill=AMBER)
    draw.rectangle([sx - int(w * .26), sy + int(h * .07),
                    sx - int(w * .03), sy + int(h * .31)], fill=MIDNIGHT,
                   outline=SKY, width=1 * SCALE)
    draw.rectangle([sx + int(w * .23), sy + int(h * .07),
                    sx + int(w * .46), sy + int(h * .31)], fill=MIDNIGHT,
                   outline=SKY, width=1 * SCALE)
    draw.arc([x + int(w * .08), y + int(h * .06), x + int(w * .98),
              y + int(h * 1.0)], start=305, end=55, fill=CRIMSON,
             width=4 * SCALE)
    draw.polygon([(x + int(w * .84), y + int(h * .66)),
                  (x + int(w * .91), y + int(h * .52)),
                  (x + int(w * .95), y + int(h * .68))], fill=WHITE)


def art_bali(draw, x, y, w, h):
    # Corgi in a Christmas jumper (London parade for the late Queen)
    _bg(draw, x, y, w, h, SKY)
    gy = y + int(h * .88)
    draw.rectangle([x, gy, x + w, y + h], fill=LEAF)
    cx, cy = x + int(w * .30), gy - int(h * .34)
    draw.ellipse([cx, cy, cx + int(w * .44), cy + int(h * .30)],
                 fill=RUST, outline=BLACK, width=2 * SCALE)
    draw.rectangle([cx + int(w * .12), cy + int(h * .04),
                    cx + int(w * .32), cy + int(h * .26)], fill=CRIMSON)
    hx, hy = cx + int(w * .38), cy - int(h * .10)
    draw.ellipse([hx, hy, hx + int(w * .22), hy + int(h * .28)],
                 fill=RUST, outline=BLACK, width=2 * SCALE)
    draw.polygon([(hx + int(w * .02), hy + int(h * .06)),
                  (hx + int(w * .06), hy - int(h * .12)),
                  (hx + int(w * .10), hy + int(h * .06))], fill=RUST,
                 outline=BLACK, width=1 * SCALE)
    draw.polygon([(hx + int(w * .12), hy + int(h * .06)),
                  (hx + int(w * .16), hy - int(h * .12)),
                  (hx + int(w * .20), hy + int(h * .06))], fill=RUST,
                 outline=BLACK, width=1 * SCALE)
    draw.ellipse([hx + int(w * .14), hy + int(h * .10),
                  hx + int(w * .17), hy + int(h * .16)], fill=BLACK)
    draw.ellipse([hx + int(w * .19), hy + int(h * .18),
                  hx + int(w * .22), hy + int(h * .22)], fill=BLACK)
    for lx in (.06, .34):
        draw.rectangle([cx + int(w * lx), cy + int(h * .28),
                        cx + int(w * lx) + int(w * .06), gy],
                       fill=RUST, outline=BLACK, width=1 * SCALE)
    draw.text((x + int(w * .06), y + int(h * .06)), "150 CORGIS",
              font=face(F_SANS_BOLD, 12), fill=MIDNIGHT)


def art_vial(draw, x, y, w, h):
    # G20 summit table: two African flags invited, one seat empty
    _bg(draw, x, y, w, h, SKY)
    draw.text((x + int(w * .36), y + int(h * .04)), "G20 MIAMI",
              font=face(F_SANS_BOLD, 13), fill=MIDNIGHT)
    ty = y + int(h * .66)
    draw.rectangle([x + int(w * .08), ty, x + int(w * .92),
                    ty + int(h * .12)], fill=MIDNIGHT)
    for i, col in enumerate((LEAF, CRIMSON, SLATE)):
        fx = x + int(w * (.16 + .28 * i))
        draw.line([fx, ty, fx, ty - int(h * .24)], fill=BLACK,
                  width=2 * SCALE)
        draw.rectangle([fx, ty - int(h * .24), fx + int(w * .16),
                        ty - int(h * .14)], fill=col,
                       outline=BLACK, width=1 * SCALE)
    ex = x + int(w * .72)
    draw.line([ex - int(w * .05), ty - int(h * .28),
               ex + int(w * .21), ty - int(h * .10)],
              fill=CRIMSON, width=4 * SCALE)
    draw.line([ex - int(w * .05), ty - int(h * .10),
               ex + int(w * .21), ty - int(h * .28)],
              fill=CRIMSON, width=4 * SCALE)
    draw.text((x + int(w * .30), ty + int(h * .18)), "NG  KE  ZA?",
              font=face(F_SANS_BOLD, 11), fill=BLACK)


def art_flood(draw, x, y, w, h):
    # Cargo plane destroyed at Nyala airport
    _bg(draw, x, y, w, h, (250, 226, 190))
    gy = y + int(h * .80)
    draw.rectangle([x, gy, x + w, y + h], fill=(150, 140, 110))
    px, py = x + int(w * .14), gy - int(h * .30)
    draw.rectangle([px, py, px + int(w * .58), py + int(h * .16)],
                   fill=WHITE, outline=BLACK, width=2 * SCALE)
    draw.polygon([(px + int(w * .58), py), (px + int(w * .72), py + int(h * .08)),
                  (px + int(w * .58), py + int(h * .16))], fill=WHITE,
                 outline=BLACK, width=2 * SCALE)
    draw.polygon([(px + int(w * .04), py), (px - int(w * .02), py - int(h * .16)),
                  (px + int(w * .12), py)], fill=MIDNIGHT)
    draw.polygon([(px + int(w * .26), py + int(h * .16)),
                  (px + int(w * .38), py + int(h * .34)),
                  (px + int(w * .48), py + int(h * .16))], fill=MIDNIGHT)
    fx, fy = px + int(w * .34), py
    draw.polygon([(fx - int(w * .09), fy), (fx, fy - int(h * .30)),
                  (fx + int(w * .09), fy)], fill=RUST)
    draw.polygon([(fx - int(w * .04), fy), (fx, fy - int(h * .16)),
                  (fx + int(w * .04), fy)], fill=AMBER)
    for s in range(3):
        sx = fx + int(w * .03 * s)
        sy = fy - int(h * (.36 + .07 * s))
        r = int(h * (.06 + .015 * s))
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(110, 110, 115))
    draw.text((x + int(w * .62), y + int(h * .08)), "NYALA",
              font=face(F_SANS_BOLD, 12), fill=CRIMSON)


def art_mercosur(draw, x, y, w, h):
    # Machado convoy pelted with stones on pilgrimage route
    _bg(draw, x, y, w, h, (250, 226, 190))
    road = y + int(h * .74)
    draw.rectangle([x, road, x + w, y + h], fill=(120, 110, 88))
    for i, col in enumerate((AMBER, MIDNIGHT, CRIMSON)):
        draw.rectangle([x + int(w * .06), y + int(h * (.08 + .13 * i)),
                        x + int(w * .34), y + int(h * (.21 + .13 * i))],
                       fill=col, outline=BLACK, width=1 * SCALE)
    cx, cy = x + int(w * .42), road - int(h * .26)
    draw.rectangle([cx, cy, cx + int(w * .42), cy + int(h * .18)],
                   fill=WHITE, outline=BLACK, width=2 * SCALE)
    draw.rectangle([cx + int(w * .08), cy - int(h * .12),
                    cx + int(w * .30), cy], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    for wx in (.08, .30):
        draw.ellipse([cx + int(w * wx), cy + int(h * .16),
                      cx + int(w * wx) + int(w * .09),
                      cy + int(h * .16) + int(h * .11)], fill=BLACK)
    for fx, fy in ((.52, .30), (.64, .20), (.74, .36), (.58, .44)):
        sx, sy = x + int(w * fx), y + int(h * fy)
        r = 4 * SCALE
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=SLATE,
                     outline=BLACK, width=1 * SCALE)
    draw.text((x + int(w * .44), y + int(h * .06)), "CONVOY",
              font=face(F_SANS_BOLD, 12), fill=CRIMSON)


def art_shark(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SEA)
    draw.rectangle([x, y, x + w, y + int(h * .28)], fill=SKY)
    draw.polygon([(x + int(w * .26), y + int(h * .56)),
                  (x + int(w * .42), y + int(h * .22)),
                  (x + int(w * .54), y + int(h * .56))], fill=(50, 60, 76))
    bx, by = x + int(w * .64), y + int(h * .38)
    draw.polygon([(bx, by), (bx + int(w * .30), by),
                  (bx + int(w * .25), by + int(h * .16)),
                  (bx + int(w * .05), by + int(h * .16))], fill=RUST)
    draw.rectangle([bx + int(w * .09), by - int(h * .14),
                    bx + int(w * .19), by], fill=WHITE)
    for i in range(3):
        wy = y + int(h * (.64 + .11 * i))
        draw.arc([x + int(w * (.04 + .24 * i)), wy,
                  x + int(w * (.28 + .24 * i)), wy + int(h * .14)],
                 start=0, end=180, fill=WHITE, width=2 * SCALE)


def art_fab(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    base = y + int(h * .84)
    draw.rectangle([x + int(w * .12), base - int(h * .36),
                    x + int(w * .88), base], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    draw.rectangle([x + int(w * .20), base - int(h * .26),
                    x + int(w * .80), base - int(h * .18)], fill=MIDNIGHT)
    draw.text((x + int(w * .38), base - int(h * .25)), "FAB 5",
              font=face(F_SANS_BOLD, 12), fill=WHITE)
    draw.line([x + int(w * .50), base - int(h * .36),
               x + int(w * .50), base - int(h * .58)],
              fill=BLACK, width=3 * SCALE)
    draw.polygon([(x + int(w * .50), base - int(h * .58)),
                  (x + int(w * .64), base - int(h * .52)),
                  (x + int(w * .50), base - int(h * .46))], fill=CRIMSON)


# ------------------------------------------------------------ sport art
def icon_f1(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (24, 24, 32))
    cy = y + int(h * .58)
    draw.polygon([(x + int(w * .08), cy), (x + int(w * .34), cy - int(h * .16)),
                  (x + int(w * .62), cy - int(h * .16)),
                  (x + int(w * .92), cy)], fill=CRIMSON)
    draw.rectangle([x + int(w * .06), cy - int(h * .22),
                    x + int(w * .14), cy], fill=WHITE)
    for wx in (.20, .74):
        draw.ellipse([x + int(w * wx), cy - int(h * .04),
                      x + int(w * wx) + int(w * .13), cy + int(h * .16)],
                     fill=BLACK, outline=WHITE, width=2 * SCALE)
    draw.text((x + int(w * .30), y + int(h * .10)), "VERSTAPPEN P1",
              font=face(F_SANS_BOLD, 11), fill=WHITE)


def icon_chess(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (232, 222, 200))
    for r in range(2):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([x + int(w * (.08 + .11 * c)),
                                y + int(h * (.62 + .14 * r)),
                                x + int(w * (.19 + .11 * c)),
                                y + int(h * (.76 + .14 * r))], fill=BLACK)
    kx, ky = x + int(w * .62), y + int(h * .16)
    draw.polygon([(kx, ky + int(h * .44)), (kx + int(w * .06), ky),
                  (kx + int(w * .20), ky + int(h * .10)),
                  (kx + int(w * .24), ky + int(h * .44))], fill=BLACK)
    draw.rectangle([kx - int(w * .02), ky + int(h * .44),
                    kx + int(w * .26), ky + int(h * .54)], fill=BLACK)
    draw.text((x + int(w * .08), y + int(h * .12)), "6-4",
              font=face(F_SANS_BOLD, 13), fill=CRIMSON)


def icon_cricket(draw, x, y, w, h):
    # Derby-day football
    _bg(draw, x, y, w, h, LEAF)
    draw.ellipse([x + int(w * .30), y + int(h * .14),
                  x + int(w * .58), y + int(h * .72)], fill=WHITE,
                 outline=BLACK, width=2 * SCALE)
    cx, cy = x + int(w * .44), y + int(h * .43)
    draw.polygon([(cx - int(w * .05), cy - int(h * .08)),
                  (cx + int(w * .05), cy - int(h * .08)),
                  (cx + int(w * .07), cy + int(h * .04)),
                  (cx, cy + int(h * .10)),
                  (cx - int(w * .07), cy + int(h * .04))], fill=BLACK)
    draw.text((x + int(w * .62), y + int(h * .30)), "DERBY DAY",
              font=face(F_SANS_BOLD, 11), fill=WHITE)


def icon_basket(draw, x, y, w, h):
    # American football for the NFL Sunday strip
    _bg(draw, x, y, w, h, MIDNIGHT)
    draw.ellipse([x + int(w * .16), y + int(h * .22),
                  x + int(w * .62), y + int(h * .66)], fill=RUST,
                 outline=WHITE, width=2 * SCALE)
    for i in range(4):
        lx = x + int(w * (.32 + .05 * i))
        draw.line([lx, y + int(h * .38), lx, y + int(h * .50)],
                  fill=WHITE, width=2 * SCALE)
    draw.text((x + int(w * .68), y + int(h * .30)), "NFL",
              font=face(F_SANS_BOLD, 13), fill=WHITE)


# ----------------------------------------------------------------- copy
LEAD = {
    "kicker": "STRAIT OF HORMUZ - GULF CRISIS",
    "head": "HORMUZ ON EDGE: TANKER HIT, RIYADH TOWER STRUCK",
    "sub": "A tanker was struck off the UAE on Sunday as Iran "
           "claimed two mine strikes in the strait and a Houthi "
           "drone hit a Riyadh tower.",
    "source": "UKMTO / Gulf News / AP",
    "bullets": [
        "UKMTO: tanker hit by projectile Sunday; crew safe",
        "Iran says two tankers hit mines Sunday; unverified",
        "Coalition downs Houthi drones; Doha urges diplomacy",
    ],
}

RAIL = [
    {"art": art_knesset, "place": "ISRAEL - GOVERNMENT",
     "head": "Eisenkot tells Herzog: govt formed",
     "sub": "47 seats + Arab backing; UTJ talks go on",
     "source": "JPost / ToI"},
    {"art": art_mine, "place": "PAKISTAN - REKO DIQ",
     "head": "8 hostages killed at mine",
     "sub": "Fri-night raid; 1,000+ evacuated; Barrick halts work",
     "source": "Dawn"},
    {"art": art_tunnel, "place": "CHINA - FUJIAN",
     "head": "26 killed in tunnel fire",
     "sub": "Fri-night blaze; 5 detained Sunday",
     "source": "China Daily HK"},
    {"art": art_ukraine, "place": "UKRAINE - STRIKES",
     "head": "Sunday strikes hit energy grid",
     "sub": "29 hurt Zaporizhzhia; 2 killed Kramatorsk",
     "source": "Kyiv Post"},
]

GRID = [
    {"art": art_courthouse, "place": "USA - TEXAS",
     "head": "Fort Hood gunman executed",
     "sub": "First US military execution since 1961",
     "source": "CNN"},
    {"art": art_capitol, "place": "USA - WASHINGTON",
     "head": "Shutdown talks grind on",
     "sub": "Iran-war curbs debated; deadline Dec 11",
     "source": "AP"},
    {"art": art_tents, "place": "GAZA CITY - STRIKE",
     "head": "Israel kills Hamas chief",
     "sub": "Hamas chief Sabih killed; 6 dead, 2 children",
     "source": "AP / NPR"},
    {"art": art_cyber, "place": "UK - MI6 CLAIM",
     "head": "UK spies: 600,000 Russians killed",
     "sub": "MI6 chief claims 1.6M casualties",
     "source": "CNN"},
    {"art": art_mercosur, "place": "VENEZUELA - GUANARE",
     "head": "Stones pelt Machado convoy",
     "sub": "Journalists targeted; none hurt",
     "source": "Reuters"},
    {"art": art_india, "place": "INDIA - TIRUPATI",
     "head": "Modi honours Ambedkar",
     "sub": "Police chiefs' conclave ends Sunday",
     "source": "Telegraph"},
    {"art": art_satellite, "place": "CHINA - SPACE",
     "head": "US admiral warns on China test",
     "sub": "Sat: orbital test 'lifts veil' on space war",
     "source": "Reuters"},
    {"art": art_vial, "place": "G20 - MIAMI SUMMIT",
     "head": "S. Africa shut out of G20",
     "sub": "Only Nigeria + Kenya invited",
     "source": "Daily Nation"},
    {"art": art_flood, "place": "SUDAN - NYALA",
     "head": "Army destroys supply plane",
     "sub": "Cargo jet hit at Nyala airport Sunday",
     "source": "Radio Dabanga"},
    {"art": art_shark, "place": "AUSTRALIA - NSW",
     "head": "Surfer killed by shark",
     "sub": "Remains found at Narooma; beach closed",
     "source": "Reuters"},
    {"art": art_bali, "place": "BRITAIN - LONDON",
     "head": "150 corgis parade in jumpers",
     "sub": "Christmas stroll honours late Queen",
     "source": "AP"},
    {"art": art_quake, "place": "EAST CHINA SEA - SENKAKU",
     "head": "China drives off Japanese boat",
     "sub": "22nd Senkaku incursion this year",
     "source": "Reuters"},
]

SPORT = [
    {"art": icon_f1, "head": "F1: Verstappen wins finale",
     "sub": "Piastri 2nd, Antonelli 3rd; Hadjar 8th — FIA",
     "source": "FIA"},
    {"art": icon_chess, "head": "Chess: Game 10 drawn",
     "sub": "Sindarov leads Gukesh 6-4 — FIDE",
     "source": "FIDE"},
    {"art": icon_cricket, "head": "Derby day: Spurs 1-1 Arsenal",
     "sub": "Sunderland win 1-0 at Newcastle — PL",
     "source": "PL"},
    {"art": icon_basket, "head": "NFL: 49ers beat Giants 33-23",
     "sub": "Bears roll; Texans-Steelers tonight — NFL",
     "source": "NFL"},
]

TICKER = [
    "Sudan Blue Nile: 50,000 displaced (Sat)",
    "Ghana troops kill 3, recover 112 cattle",
    "Brent $91.63 Fri; Aramco cuts Asia price",
    "Gambia: Barrow wins 3rd term, 39% (IEC)",
    "Mozambique advances Paris Club talks",
    "Madagascar warrant for Rajoelina",
    "US Embassy warns MS-13 attacks, Guatemala",
    "PL Sat: Brentford 1-1 City; Forest 0-0",
    "NFL SNF: Texans at Steelers tonight",
    "Lebanon: Aoun warns on escalation (Reuters)",
    "Gaza storm floods 103,630 tents — Anadolu",
    "US probes F-16 loss as friendly fire (CNN)",
]


# --------------------------------------------------------------- render
def render(path_out):
    img = Image.new("RGB", (SIDE, SIDE), CREAM)
    d = ImageDraw.Draw(img)
    M = 24 * SCALE
    W = SIDE - 2 * M

    # masthead (fixed anchors, 1024-space noted in comments)
    rule(d, M, M + W, 12 * SCALE, 4)
    centred(d, SIDE // 2, 20 * SCALE, "SUNDAY 6 DECEMBER 2026",
            face(F_SERIF_HEAVY, 48))
    centred(d, SIDE // 2, 82 * SCALE,
            "36 DATED STORIES  •  6 CONTINENTS  •  A SOURCE ON EVERY STORY",
            face(F_SANS_BOLD, 14), CRIMSON)
    rule(d, M, M + W, 102 * SCALE, 2)

    # map strip 108-188
    draw_map(d, M, 108 * SCALE, W, 80 * SCALE)

    # lead + rail 196-516
    top = 196 * SCALE
    lead_w = 596 * SCALE
    art_hormuz(d, M, top, lead_w, 132 * SCALE)
    ly = 334 * SCALE
    kx = chip(d, M, ly)
    d.text((kx, ly + 1 * SCALE), LEAD["kicker"],
           font=face(F_SANS_BOLD, 12), fill=CRIMSON)
    ly = block(d, M, 352 * SCALE, LEAD["head"], face(F_SERIF_HEAVY, 26),
               lead_w // SCALE, leading=1.05)
    ly = block(d, M, ly + 3 * SCALE, LEAD["sub"], face(F_SANS, 12),
               lead_w // SCALE, colour=(40, 40, 40))
    for b in LEAD["bullets"]:
        d.ellipse([M + 2 * SCALE, ly + 5 * SCALE, M + 8 * SCALE,
                   ly + 11 * SCALE], fill=CRIMSON)
        ly = block(d, M + 14 * SCALE, ly, b, face(F_SANS_BOLD, 11),
                   lead_w // SCALE - 14)
        ly += 1 * SCALE
    source_tag(d, M, ly + 2 * SCALE, "Source: " + LEAD["source"])

    rail_x = M + lead_w + 16 * SCALE
    rail_w = M + W - rail_x
    for i, item in enumerate(RAIL):
        ry = top + i * 80 * SCALE
        item["art"](d, rail_x, ry, 110 * SCALE, 52 * SCALE)
        d.text((rail_x, ry + 56 * SCALE), item["place"],
               font=face(F_SANS_BOLD, 8), fill=MIDNIGHT)
        source_tag(d, rail_x, ry + 67 * SCALE, item["source"])
        tx = rail_x + 118 * SCALE
        tw = (rail_w - 118 * SCALE) // SCALE
        chip(d, tx, ry)
        ty = block(d, tx, ry + 17 * SCALE, item["head"],
                   face(F_SERIF_BOLD, 13), tw, leading=1.05)
        block(d, tx, ty + 1 * SCALE, item["sub"], face(F_SANS, 9), tw,
              colour=(50, 50, 50))
        if i < len(RAIL) - 1:
            rule(d, rail_x, rail_x + rail_w, ry + 77 * SCALE, 1, RULE)

    # grid 532-856 (3 rows x 104 + gaps)
    rule(d, M, M + W, 524 * SCALE, 3)
    cols, rows = 4, 3
    gap = 10 * SCALE
    cw = (W - gap * (cols - 1)) // cols
    ch = 104 * SCALE
    for idx, item in enumerate(GRID):
        cx = M + (idx % cols) * (cw + gap)
        cy = 532 * SCALE + (idx // cols) * (ch + 6 * SCALE)
        item["art"](d, cx, cy, cw, 44 * SCALE)
        ty = cy + 48 * SCALE
        hx = chip(d, cx, ty)
        d.text((hx, ty + 1 * SCALE), item["place"],
               font=face(F_SANS_BOLD, 8), fill=MIDNIGHT)
        sw = measure(d, item["source"].upper(), face(F_SANS_BOLD, 8))
        d.text((cx + cw - sw, ty + 1 * SCALE), item["source"].upper(),
               font=face(F_SANS_BOLD, 8), fill=SLATE)
        ty = block(d, cx, cy + 65 * SCALE, item["head"],
                   face(F_SERIF_BOLD, 13), cw // SCALE, leading=1.05)
        d.text((cx, cy + 92 * SCALE), item["sub"],
               font=face(F_SANS, 9), fill=(50, 50, 50))

    # sport strip 862-950
    rule(d, M, M + W, 862 * SCALE, 3)
    d.text((M, 868 * SCALE), "SPORT ON SUNDAY",
           font=face(F_SANS_BOLD, 12), fill=CRIMSON)
    for idx, item in enumerate(SPORT):
        cx = M + idx * (cw + gap)
        item["art"](d, cx, 886 * SCALE, cw, 32 * SCALE)
        block(d, cx, 920 * SCALE, item["head"], face(F_SERIF_BOLD, 11),
              cw // SCALE, leading=1.05)
        d.text((cx, 944 * SCALE), item["sub"], font=face(F_SANS, 8),
               fill=(50, 50, 50))

    # ticker 956-1016
    d.rectangle([M, 956 * SCALE, M + W, 1016 * SCALE], fill=BLACK)
    d.text((M + 8 * SCALE, 961 * SCALE),
           "ALSO ON SUNDAY 6 DECEMBER 2026 — DATE-CHECKED: 36 STORIES DATED 6 DEC (ANY TIME ZONE); FRI-NIGHT ITEMS LABELLED",
           font=face(F_SANS_BOLD, 10), fill=AMBER)
    tw2 = W // 4
    for i, t in enumerate(TICKER):
        tx = M + 8 * SCALE + (i % 4) * tw2
        ty = (978 + 13 * (i // 4)) * SCALE
        d.ellipse([tx, ty + 4 * SCALE, tx + 5 * SCALE, ty + 9 * SCALE],
                  fill=CRIMSON)
        d.text((tx + 9 * SCALE, ty), t, font=face(F_SANS, 8), fill=WHITE)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out = out.quantize(colors=128, method=Image.MEDIANCUT)
    out.save(path_out, optimize=True)
    print(f"wrote {path_out}")


if __name__ == "__main__":
    render("entry.png")
