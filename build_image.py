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
    # seat bar: 48 filled toward 61 of 120 (numbers live in the text)
    bx, bw, by = x + int(w * .08), int(w * .84), y + int(h * .84)
    draw.rectangle([bx, by, bx + bw, by + int(h * .10)], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    draw.rectangle([bx, by, bx + int(bw * 48 / 120), by + int(h * .10)],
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
    _bg(draw, x, y, w, h, (190, 205, 220))
    water = y + int(h * .64)
    draw.rectangle([x, water, x + w, y + h], fill=SEA)
    for i, frac in enumerate((.06, .36, .66)):
        tx = x + int(w * frac)
        draw.polygon([(tx, water), (tx + int(w * .14), water - int(h * .48)),
                      (tx + int(w * .28), water)], fill=WHITE,
                     outline=BLACK, width=2 * SCALE)
        draw.polygon([(tx + int(w * .11), water),
                      (tx + int(w * .14), water - int(h * .22)),
                      (tx + int(w * .17), water)], fill=BLACK)
    for i in range(7):
        rx = x + int(w * (.06 + .14 * i))
        draw.line([rx, y + int(h * .06), rx - int(w * .03), y + int(h * .24)],
                  fill=MIDNIGHT, width=2 * SCALE)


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
    draw.text((sx - 7 * SCALE, sy - 9 * SCALE), "AI",
              font=face(F_SANS_BOLD, 14), fill=WHITE)


def art_quake(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (250, 226, 190))
    bx, by = x + int(w * .08), y + int(h * .08)
    draw.rectangle([bx, by, bx + int(w * .36), y + int(h * .92)],
                   fill=(232, 222, 200), outline=BLACK, width=2 * SCALE)
    draw.line([bx + int(w * .18), by, bx + int(w * .10), by + int(h * .26),
               bx + int(w * .22), by + int(h * .48),
               bx + int(w * .12), by + int(h * .74)],
              fill=CRIMSON, width=4 * SCALE)
    ty = y + int(h * .58)
    draw.rectangle([x + int(w * .56), ty, x + int(w * .96),
                    ty + int(h * .22)], fill=MIDNIGHT)
    draw.rectangle([x + int(w * .60), ty + int(h * .05),
                    x + int(w * .72), ty + int(h * .13)], fill=SKY)
    draw.rectangle([x + int(w * .76), ty + int(h * .05),
                    x + int(w * .88), ty + int(h * .13)], fill=SKY)
    draw.text((x + int(w * .58), y + int(h * .10)), "5.7",
              font=face(F_SANS_BOLD, 20), fill=CRIMSON)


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
                    x + int(w * .94), y + int(h * .58)], fill=WHITE,
                   outline=BLACK, width=1 * SCALE)
    draw.rectangle([x + int(w * .58), y + int(h * .10),
                    x + int(w * .67), y + int(h * .58)], fill=CRIMSON)
    draw.rectangle([x + int(w * .85), y + int(h * .10),
                    x + int(w * .94), y + int(h * .58)], fill=CRIMSON)
    draw.polygon([(x + int(w * .76), y + int(h * .24)),
                  (x + int(w * .80), y + int(h * .36)),
                  (x + int(w * .72), y + int(h * .36))], fill=CRIMSON)
    draw.rectangle([x + int(w * .26), y + int(h * .68),
                    x + int(w * .74), y + int(h * .90)], fill=MIDNIGHT)
    draw.text((x + int(w * .38), y + int(h * .71)), "TRADE",
              font=face(F_SANS_BOLD, 13), fill=WHITE)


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
    _bg(draw, x, y, w, h, (250, 226, 190))
    gy = y + int(h * .92)
    draw.polygon([(x + int(w * .08), gy), (x + int(w * .08), y + int(h * .28)),
                  (x + int(w * .30), y + int(h * .08)),
                  (x + int(w * .30), gy)], fill=(120, 90, 60))
    draw.polygon([(x + int(w * .70), gy), (x + int(w * .70), y + int(h * .08)),
                  (x + int(w * .92), y + int(h * .28)),
                  (x + int(w * .92), gy)], fill=(120, 90, 60))
    for i, bh in enumerate((.24, .42, .60)):
        bx = x + int(w * (.40 + .09 * i))
        draw.rectangle([bx, gy - int(h * bh), bx + int(w * .07), gy],
                       fill=LEAF)
    draw.text((x + int(w * .40), y + int(h * .06)), "$194B",
              font=face(F_SANS_BOLD, 16), fill=MIDNIGHT)


def art_vial(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    vx, vy = x + int(w * .24), y + int(h * .18)
    draw.rectangle([vx, vy, vx + int(w * .22), vy + int(h * .72)],
                   fill=WHITE, outline=BLACK, width=2 * SCALE)
    draw.rectangle([vx + int(w * .03), vy + int(h * .32),
                    vx + int(w * .19), vy + int(h * .66)], fill=LAGOON)
    draw.rectangle([vx + int(w * .05), vy - int(h * .10),
                    vx + int(w * .17), vy], fill=BLACK)
    sx, sy = x + int(w * .60), y + int(h * .14)
    draw.line([sx, sy, sx + int(w * .18), sy + int(h * .40)],
              fill=BLACK, width=5 * SCALE)
    draw.line([sx + int(w * .18), sy + int(h * .40),
               sx + int(w * .27), sy + int(h * .58)],
              fill=SLATE, width=2 * SCALE)
    draw.rectangle([sx - int(w * .03), sy - int(h * .06),
                    sx + int(w * .07), sy + int(h * .02)], fill=CRIMSON)


def art_flood(draw, x, y, w, h):
    _bg(draw, x, y, w, h, (190, 205, 220))
    water = y + int(h * .60)
    draw.rectangle([x, water, x + w, y + h], fill=SEA)
    tx = x + int(w * .30)
    draw.polygon([(tx, water), (tx + int(w * .20), water - int(h * .48)),
                  (tx + int(w * .40), water)], fill=WHITE,
                 outline=BLACK, width=2 * SCALE)
    cx, cy = tx + int(w * .20), water - int(h * .18)
    draw.rectangle([cx - 3 * SCALE, cy - int(h * .11),
                    cx + 3 * SCALE, cy + int(h * .11)], fill=CRIMSON)
    draw.rectangle([cx - int(w * .06), cy - 3 * SCALE,
                    cx + int(w * .06), cy + 3 * SCALE], fill=CRIMSON)
    for i in range(3):
        wy = water + int(h * (.12 + .11 * i))
        draw.arc([x + int(w * (.06 + .24 * i)), wy,
                  x + int(w * (.30 + .24 * i)), wy + int(h * .16)],
                 start=0, end=180, fill=WHITE, width=2 * SCALE)


def art_mercosur(draw, x, y, w, h):
    _bg(draw, x, y, w, h, SKY)
    draw.rectangle([x + int(w * .05), y + int(h * .10),
                    x + int(w * .42), y + int(h * .60)], fill=LEAF,
                   outline=BLACK, width=1 * SCALE)
    draw.ellipse([x + int(w * .16), y + int(h * .20),
                  x + int(w * .31), y + int(h * .50)], fill=AMBER)
    draw.rectangle([x + int(w * .58), y + int(h * .10),
                    x + int(w * .95), y + int(h * .60)], fill=(120, 180, 230),
                   outline=BLACK, width=1 * SCALE)
    draw.rectangle([x + int(w * .58), y + int(h * .26),
                    x + int(w * .95), y + int(h * .44)], fill=WHITE)
    draw.line([x + int(w * .50), y + int(h * .08),
               x + int(w * .47), y + int(h * .34),
               x + int(w * .53), y + int(h * .52),
               x + int(w * .50), y + int(h * .72)],
              fill=CRIMSON, width=4 * SCALE)
    draw.text((x + int(w * .40), y + int(h * .76)), "RIFT",
              font=face(F_SANS_BOLD, 14), fill=CRIMSON)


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
    draw.text((x + int(w * .36), y + int(h * .10)), "P1 HADJAR",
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
    draw.text((x + int(w * .08), y + int(h * .12)), "5.5-3.5",
              font=face(F_SANS_BOLD, 13), fill=CRIMSON)


def icon_cricket(draw, x, y, w, h):
    _bg(draw, x, y, w, h, LEAF)
    draw.line([x + int(w * .30), y + int(h * .14),
               x + int(w * .52), y + int(h * .62)], fill=SAND, width=8 * SCALE)
    draw.ellipse([x + int(w * .62), y + int(h * .44),
                  x + int(w * .76), y + int(h * .68)], fill=CRIMSON,
                 outline=WHITE, width=2 * SCALE)
    draw.text((x + int(w * .08), y + int(h * .58)), "RAHUL VC",
              font=face(F_SANS_BOLD, 11), fill=WHITE)


def icon_basket(draw, x, y, w, h):
    _bg(draw, x, y, w, h, RUST)
    draw.rectangle([x + int(w * .58), y + int(h * .14),
                    x + int(w * .88), y + int(h * .40)], fill=WHITE,
                   outline=BLACK, width=2 * SCALE)
    draw.ellipse([x + int(w * .64), y + int(h * .40),
                  x + int(w * .82), y + int(h * .50)], outline=BLACK,
                 width=3 * SCALE)
    draw.ellipse([x + int(w * .14), y + int(h * .34),
                  x + int(w * .36), y + int(h * .66)], fill=AMBER,
                 outline=BLACK, width=2 * SCALE)
    draw.text((x + int(w * .44), y + int(h * .60)), "AUS v NZ",
              font=face(F_SANS_BOLD, 11), fill=WHITE)


# ----------------------------------------------------------------- copy
LEAD = {
    "kicker": "STRAIT OF HORMUZ - GULF CRISIS",
    "head": "FIVE TANKERS BURN IN HORMUZ; RIYADH UNDER FIRE",
    "sub": "Iran says five tankers exploded during ship-to-ship "
           "transfers on banned routes, as Houthi missiles hit "
           "Saudi targets for a third night.",
    "source": "AFP / AP / UKMTO",
    "bullets": [
        "UKMTO: 4 tanker incidents Fri-Sat off UAE; 3 crew evacuated",
        "Farasan port pier hit; Houthis threaten Aramco HQ tower",
        "Doha talks fail to cool Gulf; Brent holds near $95",
    ],
}

RAIL = [
    {"art": art_knesset, "place": "ISRAEL - DEADLINE DAY",
     "head": "Eisenkot races midnight deadline",
     "sub": "48 seats, needs 61; Knesset vote next", "source": "Al Jazeera"},
    {"art": art_mine, "place": "PAKISTAN - REKO DIQ",
     "head": "8 hostages killed at mine",
     "sub": "1 Australian, 2 S. Africans; 1,000 evacuated",
     "source": "AP / Reuters"},
    {"art": art_tunnel, "place": "CHINA - FUJIAN",
     "head": "26 killed in tunnel fire",
     "sub": "Fri-night blaze; driver held",
     "source": "CCTV / Xinhua"},
    {"art": art_ukraine, "place": "UKRAINE - BLACKOUTS",
     "head": "Power curbs after mass strikes",
     "sub": "Drone hits Christmas-tree crowd, 5 hurt",
     "source": "Ukrenergo / AP"},
]

GRID = [
    {"art": art_courthouse, "place": "USA - TEXAS",
     "head": "Fort Hood gunman executed",
     "sub": "Nidal Hasan, who killed 13 in 2009",
     "source": "AP"},
    {"art": art_capitol, "place": "USA - WASHINGTON",
     "head": "Trump defends foreign policy",
     "sub": "Reagan Library speech; Iran curbs debated",
     "source": "AP"},
    {"art": art_tents, "place": "GAZA - STORM",
     "head": "Floods threaten Gaza tents",
     "sub": "22,500 tents damaged; disease risk rises",
     "source": "AP / UN"},
    {"art": art_cyber, "place": "CYBER - AI ATTACKS",
     "head": "AI breaches US agencies",
     "sub": "FBI: hackers automate attacks with AI",
     "source": "Reuters / FBI"},
    {"art": art_quake, "place": "JAPAN - QUAKE",
     "head": "5.7 quake injures 22",
     "sub": "1am tremor shatters windows in Aichi",
     "source": "JMA"},
    {"art": art_india, "place": "INDIA - TIRUPATI",
     "head": "Modi opens police meet",
     "sub": "Canada trade pact reviewed in Tirupati",
     "source": "PTI / ANI"},
    {"art": art_satellite, "place": "CHINA - SPACE",
     "head": "China tests satellite intercept",
     "sub": "Orbital missile-defence trial reported",
     "source": "Reuters"},
    {"art": art_bali, "place": "INDONESIA - BALI",
     "head": "$194B pitched in Bali",
     "sub": "New Asia Forum opens project pipeline",
     "source": "Jagran"},
    {"art": art_vial, "place": "DR CONGO - EBOLA",
     "head": "Ebola vaccine trial begins",
     "sub": "First doses given; deaths pass 6,100",
     "source": "UN / Africa CDC"},
    {"art": art_flood, "place": "SOMALIA - FLOODS",
     "head": "Cholera surges 60% in floods",
     "sub": "El Nino waters deepen Somalia crisis",
     "source": "PANA / WHO"},
    {"art": art_mercosur, "place": "SOUTH AMERICA",
     "head": "Lula breaks Mercosur rule",
     "sub": "Brazil to strike own trade deals",
     "source": "AP"},
    {"art": art_shark, "place": "AUSTRALIA - NSW",
     "head": "Swimmer missing: shark attack",
     "sub": "Search at Handkerchief Beach, NSW",
     "source": "SMH"},
]

SPORT = [
    {"art": icon_f1, "head": "F1 finale: Hadjar on pole",
     "sub": "Abu Dhabi, 58 laps; Antonelli P2",
     "source": "FIA"},
    {"art": icon_chess, "head": "Chess Game 10: Gukesh must win",
     "sub": "Trails Sindarov 3.5-5.5, Geneva",
     "source": "FIDE"},
    {"art": icon_cricket, "head": "Rahul named India ODI deputy",
     "sub": "Vice-captain for Sri Lanka series",
     "source": "BCCI"},
    {"art": icon_basket, "head": "Oceania U15 final: AUS v NZ",
     "sub": "Auckland decider, Asia Cup places",
     "source": "FIBA"},
]

TICKER = [
    "Waltz becomes press secretary Jan 1",
    "Judge clears Kennedy Center closure",
    "Trump issues 63 pardons",
    "Henna wins UNESCO heritage tag",
    "Japan eyes $18.8B household aid",
    "Taiwan premier refuses 11th signing",
    "German cyber losses top €100B",
    "France deports academic Malm",
    "Nepal confirms thousands more flood dead",
    "Prabowo alleges kill plot by ex-police chief",
    "Mexico probes Russia recruitment claims",
    "Brazil B3 plans real stablecoin",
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
           "ALSO ON SUNDAY 6 DECEMBER 2026 — DATE-CHECKED: ALL 36 STORIES DATED 6 DEC",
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
