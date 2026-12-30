#!/usr/bin/env python3
"""
The university's arms, seal, course crests, rank pips and honour ribbons, drawn in code.

Design rules (see 00_IDENTITY.md):
  * one shield shape, two tinctures per crest (a colour and a metal), one flat charge
  * no letters on a shield, no shading, nothing that cannot be redrawn from a description
  * the star has eight points, one per core course, around a centre for the mathematics foundation; the seal lights a point when that
    course has an outside result, and marks every day with a logged session on its rim

Every drawing is a list of simple shapes (polygons, circles, open lines), so the same
geometry renders to SVG for the web and to TikZ for the handbook PDFs.

Text inside an image is drawn from stored glyph outlines (`assets/fonts/glyphs.json`), so
it looks the same on every machine and on GitHub, where images cannot load fonts.
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLYPHS_PATH = ROOT / "assets" / "fonts" / "glyphs.json"

MIDNIGHT, GOLD, GOLD_LIGHT, GOLD_DARK = "#101B33", "#C9A227", "#E6CB6A", "#9C7A12"
PAPER, INK, DIM = "#F5F0E6", "#14110F", "#24345A"

# Star points clockwise from north. Long points carry the first four core courses.
POINT_ORDER = (0, 4, 1, 5, 2, 6, 3, 7)  # point index -> index into the core course list


# ----------------------------------------------------------------------------- shapes

def poly(pts, fill=None, stroke=None, sw=0.0, op=1.0):
    return {"t": "poly", "pts": [(round(x, 2), round(y, 2)) for x, y in pts], "fill": fill, "stroke": stroke, "sw": sw, "op": op}


def line(pts, stroke, sw, op=1.0):
    return {"t": "line", "pts": [(round(x, 2), round(y, 2)) for x, y in pts], "stroke": stroke, "sw": sw, "op": op}


def circle(cx, cy, r, fill=None, stroke=None, sw=0.0, op=1.0):
    return {"t": "circle", "c": (round(cx, 2), round(cy, 2)), "r": round(r, 2), "fill": fill, "stroke": stroke, "sw": sw, "op": op}


def rect(x, y, w, h, **kw):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)


def arc_pts(cx, cy, rx, ry, a0, a1, n=24):
    """Points on an ellipse from angle a0 to a1 in degrees, 0 = east, clockwise on screen."""
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def polar(cx, cy, r, deg):
    """Point at radius r, deg clockwise from north."""
    a = math.radians(deg)
    return (cx + r * math.sin(a), cy - r * math.cos(a))


# ----------------------------------------------------------------------------- star

def star(cx, cy, r_long, lit=None, r_short=None, r_inner=None, facets=True, stroke_w=None):
    """Eight-point star: four long points on the axes, four short on the diagonals.

    `lit` is a list of eight booleans, clockwise from north; None lights every point.
    A lit point is gold, split into a light and a dark facet. An unlit point is an outline.
    """
    r_short = r_short or r_long * 0.55
    r_inner = r_inner or r_long * 0.25
    stroke_w = stroke_w or max(0.6, r_long * 0.018)
    lit = [True] * 8 if lit is None else lit
    out = []
    for i in range(8):
        deg = i * 45
        tip = polar(cx, cy, r_long if i % 2 == 0 else r_short, deg)
        left = polar(cx, cy, r_inner, deg - 22.5)
        right = polar(cx, cy, r_inner, deg + 22.5)
        if lit[i]:
            if facets:
                out.append(poly([(cx, cy), left, tip], fill=GOLD_LIGHT))
                out.append(poly([(cx, cy), tip, right], fill=GOLD_DARK))
            else:
                out.append(poly([(cx, cy), left, tip, right], fill=GOLD))
        else:
            out.append(poly([(cx, cy), left, tip, right], fill=DIM, stroke=GOLD, sw=stroke_w, op=0.75))
    return out


def sparkle(cx, cy, r, lit=True, sw=1.0):
    pts = []
    for i in range(8):
        pts.append(polar(cx, cy, r if i % 2 == 0 else r * 0.3, i * 45))
    return [poly(pts, fill=GOLD if lit else None, stroke=None if lit else GOLD, sw=0 if lit else sw, op=1.0 if lit else 0.7)]


# ----------------------------------------------------------------------------- shield and crests

CREST_W, CREST_H = 120, 140
CHIEF_Y = 40


def shield_pts():
    return [(10, 8), (110, 8), (110, 78)] + arc_pts(60, 78, 50, 50, 0, 180, 40)[1:]


def arms(facets=True):
    """The university arms: a gold eight-point star on a midnight shield."""
    s = [poly(shield_pts(), fill=MIDNIGHT)]
    inner = [(60 + (x - 60) * 0.9, 68 + (y - 68) * 0.9) for x, y in shield_pts()]
    s.append(poly(inner, stroke=GOLD, sw=1.6))
    s += star(60, 66, 42, facets=facets)
    return s


def _charge(code: str, col: str):
    """One flat charge per course, in paper on the faculty colour `col`."""
    P = PAPER
    s = []
    if code == "ALG-601":  # a branching tree
        root, kids, leaves = (60, 60), [(42, 81), (78, 81)], [(31, 102), (53, 102), (67, 102), (89, 102)]
        for k in kids:
            s.append(line([root, k], P, 3))
        for i, lf in enumerate(leaves):
            s.append(line([kids[i // 2], lf], P, 3))
        s.append(circle(*root, 6, fill=P))
        s += [circle(*k, 6, fill=P) for k in kids] + [circle(*lf, 5, fill=P) for lf in leaves]
    elif code == "SYS-601":  # three linked nodes
        n = [(60, 58), (36, 98), (84, 98)]
        s.append(poly(n, stroke=P, sw=3.5))
        s += [circle(x, y, 9, fill=P) for x, y in n]
        s += [circle(x, y, 3.5, fill=col) for x, y in n]
    elif code == "CLD-502":  # a cloud
        s += [circle(44, 88, 13, fill=P), circle(62, 76, 18, fill=P), circle(80, 89, 12, fill=P), rect(44, 86, 36, 15, fill=P)]
        s.append(line([(40, 110), (84, 110)], P, 3))
    elif code == "DBS-701":  # a stack of discs
        s.append(rect(36, 62, 48, 38, fill=P))
        s.append(poly(arc_pts(60, 62, 24, 9, 0, 360, 40), fill=P))
        s.append(poly(arc_pts(60, 100, 24, 9, 0, 360, 40), fill=P))
        s.append(poly(arc_pts(60, 62, 19, 5.5, 0, 360, 40), stroke=col, sw=2.2))
        s.append(line(arc_pts(60, 75, 24, 9, 0, 180, 24), col, 2.6))
        s.append(line(arc_pts(60, 88, 24, 9, 0, 180, 24), col, 2.6))
    elif code == "SIL-701":  # a chip
        s.append(rect(41, 63, 38, 38, fill=P))
        s.append(rect(50, 72, 20, 20, stroke=col, sw=3))
        for k in (50, 60, 70):
            s += [line([(k, 54), (k, 63)], P, 3.5), line([(k, 101), (k, 110)], P, 3.5)]
            s += [line([(32, k + 22), (41, k + 22)], P, 3.5), line([(79, k + 22), (88, k + 22)], P, 3.5)]
    elif code == "THY-801":  # a key
        s.append(circle(60, 64, 10, stroke=P, sw=6))
        s.append(line([(60, 75), (60, 112)], P, 6))
        s.append(line([(60, 98), (73, 98)], P, 5))
        s.append(line([(60, 109), (70, 109)], P, 5))
    elif code == "FIN-501":  # a ledger grid
        s.append(rect(36, 60, 48, 15, fill=P))
        s.append(rect(36, 60, 48, 45, stroke=P, sw=3.5))
        s += [line([(36, 90), (84, 90)], P, 2.5), line([(52, 75), (52, 105)], P, 2.5), line([(68, 75), (68, 105)], P, 2.5)]
    elif code == "FIN-502":  # a balance
        s += [line([(60, 60), (60, 106)], P, 4), line([(34, 68), (86, 68)], P, 4), line([(47, 106), (73, 106)], P, 5)]
        for x in (34, 86):
            s += [line([(x, 68), (x - 10, 88)], P, 2), line([(x, 68), (x + 10, 88)], P, 2)]
            s.append(poly(arc_pts(x, 88, 12, 9, 0, 180, 16), fill=P))
        s.append(circle(60, 59, 4.5, fill=P))
    elif code == "QNT-801":  # a bell curve
        pts = [(x, 104 - 44 * math.exp(-(((x - 60) / 11.5) ** 2) / 2)) for x in range(28, 93, 2)]
        s.append(line(pts, P, 4.5))
        s.append(line([(28, 108), (92, 108)], P, 3))
        s.append(line([(60, 62), (60, 108)], P, 1.8))
    elif code == "GER-402":  # a bridge
        arch = [(x, 92 - 28 * (1 - ((x - 60) / 30) ** 2)) for x in range(30, 91, 3)]
        s.append(line(arch, P, 4.5))
        for x in (39, 48, 60, 72, 81):
            s.append(line([(x, 92 - 28 * (1 - ((x - 60) / 30) ** 2)), (x, 92)], P, 2.4))
        s.append(line([(26, 93), (94, 93)], P, 5))
        s += [line([(30, 93), (30, 106)], P, 5), line([(90, 93), (90, 106)], P, 5)]
    elif code == "MUS-101":  # piano keys
        s.append(rect(33, 62, 54, 42, fill=P))
        for k in range(1, 5):
            s.append(line([(33 + 10.8 * k, 62), (33 + 10.8 * k, 104)], col, 1.8))
        for k in (1, 2, 4):
            s.append(rect(33 + 10.8 * k - 3.6, 62, 7.2, 25, fill=col))
    elif code == "MTH-501":  # a summation sign
        s.append(line([(82, 72), (82, 62), (40, 62), (63, 84), (40, 106), (82, 106), (82, 96)], P, 5.5))
    elif code == "PLT-501":  # a ship's wheel: the helm that steers the cluster
        s.append(circle(60, 84, 17, stroke=P, sw=4.5))
        for k in range(6):
            s.append(line([polar(60, 84, 5, k * 60), polar(60, 84, 27, k * 60)], P, 3.6))
        s.append(circle(60, 84, 6, fill=P))
        s.append(circle(60, 84, 2.4, fill=col))
    elif code == "LNX-601":  # a terminal window with a prompt
        s.append(rect(32, 62, 56, 44, stroke=P, sw=4))
        s.append(line([(32, 72), (88, 72)], P, 3))
        s.append(line([(41, 80), (50, 88), (41, 96)], P, 4))
        s.append(line([(56, 96), (72, 96)], P, 4))
    elif code == "SEC-701":  # a padlock
        s.append(line(arc_pts(60, 76, 13, 15, 180, 360, 16), P, 5))
        s.append(rect(40, 76, 40, 30, fill=P))
        s.append(circle(60, 88, 4.5, fill=col))
        s.append(line([(60, 88), (60, 98)], col, 3.4))
    elif code == "ACC-801":  # a grid of cores working side by side
        for r in range(3):
            for k in range(3):
                s.append(rect(36 + 17.5 * k, 60 + 17.5 * r, 13, 13, fill=P))
        s += [line([(30, 66.5 + 17.5 * r), (36, 66.5 + 17.5 * r)], P, 2.6) for r in range(3)]
        s += [line([(84, 66.5 + 17.5 * r), (90, 66.5 + 17.5 * r)], P, 2.6) for r in range(3)]
    elif code == "RES-901":  # a pair of dividers
        s += [line([(60, 62), (43, 108)], P, 4.5), line([(60, 62), (77, 108)], P, 4.5)]
        s.append(line(arc_pts(60, 62, 30, 30, 70, 110, 12), P, 3))
        s.append(circle(60, 60, 6.5, fill=P))
        s.append(circle(60, 60, 2.5, fill=col))
    return s


def crest(code: str, colour: str, passed: bool = False):
    """A course crest: faculty-colour field with one charge, midnight chief with the star.

    The star in the chief is an outline until the course has an outside result; then it is
    gold and the whole rim turns gold with it. Before that the rim is midnight with a gold
    hairline, so the shield keeps its shape on a dark page.
    """
    s = [poly(shield_pts(), fill=colour)]
    s.append(rect(10, 8, 100, CHIEF_Y - 8, fill=MIDNIGHT))
    s.append(line([(10, CHIEF_Y), (110, CHIEF_Y)], GOLD, 1.6))
    s += star(60, 24, 13, lit=[passed] * 8, facets=True, stroke_w=0.9)
    s += _charge(code, colour)
    s.append(poly(shield_pts(), stroke=GOLD if passed else MIDNIGHT, sw=3.5))
    if not passed:
        s.append(poly(shield_pts(), stroke=GOLD, sw=1.4, op=0.8))
    return s


# ----------------------------------------------------------------------------- text as outlines

class Glyphs:
    """Draws text from stored outlines. One instance per SVG document, so each glyph is defined once."""

    _data = None

    def __init__(self, prefix: str = "g"):
        if Glyphs._data is None:
            Glyphs._data = json.loads(GLYPHS_PATH.read_text(encoding="utf-8"))
        self.used: dict[str, str] = {}
        self.prefix = prefix

    def _ref(self, font: str, ch: str) -> tuple[str, int]:
        f = Glyphs._data[font]
        gl = f["glyphs"].get(ch) or f["glyphs"]["?"]
        gid = f"{self.prefix}{font[0]}{font[-1]}{ord(ch):x}"
        if gl["d"]:
            self.used[gid] = gl["d"]
        return gid, gl["w"]

    def width(self, text: str, font: str, size: float, tracking: float = 0.0) -> float:
        f = Glyphs._data[font]
        return sum((f["glyphs"].get(ch) or f["glyphs"]["?"])["w"] for ch in text) * size / f["upm"] + tracking * max(0, len(text) - 1)

    def text(self, text: str, x: float, y: float, font: str = "display", size: float = 16, fill: str = INK,
             anchor: str = "start", tracking: float = 0.0, op: float = 1.0) -> str:
        f = Glyphs._data[font]
        k = size / f["upm"]
        w = self.width(text, font, size, tracking)
        x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        parts, adv = [], 0.0
        for ch in text:
            gid, gw = self._ref(font, ch)
            if gid in self.used:
                parts.append(f'<use href="#{gid}" x="{adv:.0f}"/>')
            adv += gw + tracking / k
        o = f' opacity="{op:g}"' if op < 1 else ""
        return f'<g transform="translate({x0:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" fill="{fill}"{o}>{"".join(parts)}</g>'

    def on_circle(self, text: str, cx: float, cy: float, r: float, font: str, size: float, fill: str,
                  tracking: float = 0.0, bottom: bool = False) -> str:
        """Text centred on the top of a circle (reading clockwise) or on the bottom (reading left to right)."""
        f = Glyphs._data[font]
        k = size / f["upm"]
        total = self.width(text, font, size, tracking)
        pos, parts = -total / 2, []
        for ch in text:
            gid, gw = self._ref(font, ch)
            w = gw * k
            mid = pos + w / 2
            deg = math.degrees(mid / r)
            if gid in self.used:
                if bottom:
                    parts.append(f'<use href="#{gid}" transform="rotate({-deg:.3f} {cx} {cy}) translate({cx - w / 2:.2f} {cy + r:.2f}) scale({k:.5f} {-k:.5f})"/>')
                else:
                    parts.append(f'<use href="#{gid}" transform="rotate({deg:.3f} {cx} {cy}) translate({cx - w / 2:.2f} {cy - r:.2f}) scale({k:.5f} {-k:.5f})"/>')
            pos += w + tracking
        return f'<g fill="{fill}">{"".join(parts)}</g>'

    def defs(self) -> str:
        return "<defs>" + "".join(f'<path id="{gid}" d="{d}"/>' for gid, d in sorted(self.used.items())) + "</defs>"


# ----------------------------------------------------------------------------- SVG output

def _attrs(sh) -> str:
    a = f' fill="{sh["fill"]}"' if sh.get("fill") else ' fill="none"'
    if sh.get("stroke"):
        a += f' stroke="{sh["stroke"]}" stroke-width="{sh["sw"]:g}" stroke-linejoin="round" stroke-linecap="round"'
    if sh.get("op", 1.0) < 1:
        a += f' opacity="{sh["op"]:g}"'
    return a


def svg_shapes(shapes) -> str:
    out = []
    for sh in shapes:
        if sh["t"] == "circle":
            out.append(f'<circle cx="{sh["c"][0]:g}" cy="{sh["c"][1]:g}" r="{sh["r"]:g}"{_attrs(sh)}/>')
        else:
            pts = " ".join(f"{x:g},{y:g}" for x, y in sh["pts"])
            tag = "polygon" if sh["t"] == "poly" else "polyline"
            out.append(f'<{tag} points="{pts}"{_attrs(sh)}/>')
    return "".join(out)


def svg_doc(shapes, w: float, h: float, label: str, size: int | None = None, extra: str = "") -> str:
    dim = f' width="{size}" height="{size * h / w:g}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}"{dim} role="img" aria-label="{html.escape(label)}">'
            f'{extra}{svg_shapes(shapes)}</svg>\n')


def arms_svg(size: int | None = None, name: str = "Zauberstern University") -> str:
    return svg_doc(arms(), CREST_W, CREST_H, f"Arms of {name}: a gold eight-point star on a midnight shield", size)


def crest_svg(code: str, title: str, colour: str, passed: bool, size: int | None = None) -> str:
    state = "outside result recorded" if passed else "no outside result yet"
    return svg_doc(crest(code, colour, passed), CREST_W, CREST_H, f"Crest of {code} {title}, {state}", size)


def hub(cx, cy, r, lit=True):
    """The centre of the star: the mathematics foundation that every point rests on."""
    if lit:
        return [circle(cx, cy, r, fill=GOLD_LIGHT, stroke=MIDNIGHT, sw=r * 0.16), circle(cx, cy, r * 0.36, fill=MIDNIGHT)]
    return [circle(cx, cy, r, fill=MIDNIGHT, stroke=GOLD, sw=r * 0.09, op=0.75)]


def bolt(cx, cy, r, deg, lit=True):
    """A square bolt on the inner ring: one platform course, the bedrock the star is fixed to."""
    pts = [polar(cx, cy, r, deg + 45 + 90 * k) for k in range(4)]
    if lit:
        return [poly(pts, fill=GOLD_LIGHT, stroke=MIDNIGHT, sw=r * 0.14), circle(cx, cy, r * 0.28, fill=MIDNIGHT)]
    return [poly(pts, fill=MIDNIGHT, stroke=GOLD, sw=r * 0.16, op=0.75)]


def seal_svg(name: str, place: str, year: int, core_lit=None, elective_lit=None, days=None, prefix: str = "s", size: int | None = None,
             hub_lit=None, platform_lit=None) -> str:
    """The round seal. With no record passed in, every point is lit (the ceremonial form).

    core_lit: eight booleans in course order. elective_lit: four booleans. hub_lit: the foundation course.
    platform_lit: four booleans, one per platform course, drawn as bolts on the inner ring.
    days: 364 booleans, oldest first; a True day is drawn as a full tick on the rim.
    """
    c = 300
    g = Glyphs(prefix)
    s = [circle(c, c, 296, fill=MIDNIGHT), circle(c, c, 290, stroke=GOLD, sw=4), circle(c, c, 280, stroke=GOLD, sw=1)]
    s += [circle(*polar(c, c, 270, i * 5), 2.6, fill=GOLD) for i in range(72)]
    s += [circle(c, c, 260, stroke=GOLD, sw=1), circle(c, c, 218, stroke=GOLD, sw=1.6)]
    for i in range(364):
        on = True if days is None else bool(days[i])
        week = i % 7 == 0
        deg = i * 360 / 364
        a, b = polar(c, c, 198 if week else 202, deg), polar(c, c, 212, deg)
        s.append(line([a, b], GOLD, 1.7 if on else 0.8, op=1.0 if on else 0.3))
    s.append(circle(c, c, 192, stroke=GOLD, sw=1))
    lit = None if core_lit is None else [bool(core_lit[POINT_ORDER[i]]) for i in range(8)]
    s += star(c, c, 162, lit=lit)
    s += hub(c, c, 17, True if core_lit is None else bool(hub_lit))
    for j, deg in enumerate((45, 135, 225, 315)):
        on = True if elective_lit is None else bool(elective_lit[j])
        s += sparkle(*polar(c, c, 142, deg), 15, lit=on, sw=1.2)
    for j, deg in enumerate((45, 135, 225, 315)):
        on = True if core_lit is None else bool(platform_lit[j]) if platform_lit else False
        x, y = polar(c, c, 176, deg)
        s += bolt(x, y, 8.5, deg, lit=on)
    legend = g.on_circle(name.upper(), c, c, 228, "display_bold", 31, GOLD, tracking=5.5)
    legend += g.on_circle(f"{place} · {year}".upper(), c, c, 249, "display", 21, GOLD, tracking=4.5, bottom=True)
    for deg in (90, 270):
        s += sparkle(*polar(c, c, 239, deg), 9)
    lit_n = 8 if core_lit is None else sum(1 for x in core_lit if x)
    label = f"Seal of {name}" + ("" if core_lit is None else f": {lit_n} of 8 core points lit")
    dim = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600"{dim} role="img" aria-label="{html.escape(label)}">'
            f'{g.defs()}{svg_shapes(s)}{legend}</svg>\n')


def pips_shapes(n: int, total: int = 5, x0: float = 0, y: float = 10, step: float = 22, r: float = 9):
    out = []
    for i in range(total):
        out += sparkle(x0 + r + i * step, y, r, lit=i < n, sw=1.2)
    return out


RIBBON_COLOURS = ("#1F5FA8", "#1E6B4E", "#6B3F8F", "#9B2D2A", MIDNIGHT)


def ribbon_shapes(index: int, earned: bool, x: float = 0, y: float = 0, w: float = 46, h: float = 14):
    """A medal ribbon bar. Each honour has its own colour and stripe pattern; unearned ones are outlines."""
    if not earned:
        return [rect(x, y, w, h, stroke="#B9B0A2", sw=1)]
    col = RIBBON_COLOURS[index % len(RIBBON_COLOURS)]
    s = [rect(x, y, w, h, fill=col)]
    pattern = index % 3
    if pattern == 0:
        s.append(rect(x + w / 2 - 3, y, 6, h, fill=GOLD))
    elif pattern == 1:
        s += [rect(x + 6, y, 4, h, fill=GOLD), rect(x + w - 10, y, 4, h, fill=GOLD)]
    else:
        s += [rect(x + w / 2 - 8, y, 4, h, fill=GOLD), rect(x + w / 2 - 2, y, 4, h, fill=PAPER), rect(x + w / 2 + 4, y, 4, h, fill=GOLD)]
    return s


# ----------------------------------------------------------------------------- TikZ output

def _tikz_colour(hex_colour: str) -> str:
    h = hex_colour.lstrip("#")
    return f"{{rgb,255:red,{int(h[0:2], 16)};green,{int(h[2:4], 16)};blue,{int(h[4:6], 16)}}}"


def tikz_shapes(shapes, unit: float) -> str:
    """TikZ drawing commands. `unit` is the size of one drawing unit in points (for line widths)."""
    out = []
    for sh in shapes:
        opts = []
        if sh.get("fill"):
            opts.append(f"fill={_tikz_colour(sh['fill'])}")
        if sh.get("stroke"):
            opts.append(f"draw={_tikz_colour(sh['stroke'])}")
            opts.append(f"line width={sh['sw'] * unit:.3f}pt")
            opts.append("line join=round, line cap=round")
        if sh.get("op", 1.0) < 1:
            opts.append(f"opacity={sh['op']:g}")
        if sh["t"] == "circle":
            out.append(f"\\path[{', '.join(opts)}] ({sh['c'][0]:g},{sh['c'][1]:g}) circle[radius={sh['r']:g}];")
        else:
            pts = " -- ".join(f"({x:g},{y:g})" for x, y in sh["pts"])
            out.append(f"\\path[{', '.join(opts)}] {pts}{' -- cycle' if sh['t'] == 'poly' else ''};")
    return "\n    ".join(out)


def tikz_picture(shapes, width_units: float, width_pt: float) -> str:
    u = width_pt / width_units
    return (f"\\begin{{tikzpicture}}[x={u:.4f}pt, y=-{u:.4f}pt, baseline=(current bounding box.south)]\n    "
            f"{tikz_shapes(shapes, u)}\n  \\end{{tikzpicture}}")


if __name__ == "__main__":
    out = ROOT / "assets" / "identity"
    out.mkdir(parents=True, exist_ok=True)
    (out / "arms.svg").write_text(arms_svg(), encoding="utf-8")
    print("wrote", out / "arms.svg")
