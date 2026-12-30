#!/usr/bin/env python3
"""
The university's arms, seal, course crests, rank pips and honour medals, drawn in code.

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
    elif code == "STO-601":  # one random path and the point it reaches
        s.append(line([(31, 60), (31, 107), (92, 107)], P, 3))
        s.append(line([(31, 92), (38, 84), (43, 95), (50, 78), (56, 87), (62, 71), (68, 82), (75, 67), (80, 74), (87, 63)], P, 4))
        s.append(circle(87, 63, 5.5, fill=P))
    elif code == "MAN-401":  # a moon gate: a garden wall with a round way through
        s.append(poly([(26, 62), (34, 56), (86, 56), (94, 62), (94, 66), (26, 66)], fill=P))
        s.append(rect(32, 69, 56, 37, fill=P))
        s.append(poly(arc_pts(60, 88, 16.5, 16.5, 125, 415, 40), fill=col))
        s.append(rect(50.5, 100, 19, 7, fill=col))
        s.append(line([(26, 109), (50, 109)], P, 4))
        s.append(line([(70, 109), (94, 109)], P, 4))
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


def halo(cx, cy, r, w, lit=True):
    """The ring round the centre: stochastic calculus, built directly on the mathematics foundation."""
    if lit:
        return [circle(cx, cy, r, stroke=MIDNIGHT, sw=w * 1.6), circle(cx, cy, r, stroke=GOLD_LIGHT, sw=w)]
    return [circle(cx, cy, r, stroke=MIDNIGHT, sw=w)] + [circle(cx, cy, r + k * w / 2, stroke=GOLD, sw=w * 0.2, op=0.75) for k in (-1, 1)]


def bolt(cx, cy, r, deg, lit=True):
    """A square bolt on the inner ring: one platform course, the bedrock the star is fixed to."""
    pts = [polar(cx, cy, r, deg + 45 + 90 * k) for k in range(4)]
    if lit:
        return [poly(pts, fill=GOLD_LIGHT, stroke=MIDNIGHT, sw=r * 0.14), circle(cx, cy, r * 0.28, fill=MIDNIGHT)]
    return [poly(pts, fill=MIDNIGHT, stroke=GOLD, sw=r * 0.16, op=0.75)]


def moon(cx, cy, r, deg, lit=True):
    """A crescent: the spoken-Mandarin course, which keeps its own orbit outside the star."""
    outer, inner = arc_pts(0, 0, r, r, 50.3, 309.7, 40), arc_pts(0.42 * r, 0, 0.8 * r, 0.8 * r, 285.9, 74.1, 32)
    a = math.radians(deg)
    pts = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in outer + inner]
    if lit:
        return [poly(pts, fill=GOLD_LIGHT, stroke=MIDNIGHT, sw=r * 0.08)]
    return [poly(pts, fill=MIDNIGHT, stroke=GOLD, sw=r * 0.1, op=0.75)]


def seal_svg(name: str, place: str, year: int, core_lit=None, elective_lit=None, days=None, prefix: str = "s", size: int | None = None,
             hub_lit=None, platform_lit=None, moon_lit=None, halo_lit=None) -> str:
    """The round seal. With no record passed in, every point is lit (the ceremonial form).

    core_lit: eight booleans in course order. elective_lit: four booleans. hub_lit: the mathematics foundation.
    halo_lit: the stochastic calculus course, a ring round that centre.
    platform_lit: four booleans, one per platform course, drawn as bolts on the inner ring.
    moon_lit: the spoken-Mandarin course, a crescent beside the star.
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
    s += halo(c, c, 29, 5, True if core_lit is None else bool(halo_lit))
    s += hub(c, c, 17, True if core_lit is None else bool(hub_lit))
    for j, deg in enumerate((45, 135, 225, 315)):
        on = True if elective_lit is None else bool(elective_lit[j])
        s += sparkle(*polar(c, c, 142, deg), 15, lit=on, sw=1.2)
    for j, deg in enumerate((45, 135, 225, 315)):
        on = True if core_lit is None else bool(platform_lit[j]) if platform_lit else False
        x, y = polar(c, c, 176, deg)
        s += bolt(x, y, 8.5, deg, lit=on)
    s += moon(*polar(c, c, 160, 22.5), 15, -25, lit=True if core_lit is None else bool(moon_lit))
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


# ----------------------------------------------------------------------------- medals

BLUE, GREEN, PURPLE, RED, TEAL, STEEL = "#1F5FA8", "#1E6B4E", "#6B3F8F", "#9B2D2A", "#1F7A86", "#8FA0C4"
MEDAL_SIZE = {"service": (100, 142), "distinction": (100, 142), "order": (112, 172), "grand": (140, 204)}

# One medal per honour id: (class, ribbon stripes from the edge to the centre as (width, colour), clasps on the ribbon, emblem).
# Half a ribbon is 22 wide. Classes run from "service" through "distinction" and "order" to "grand".
MEDALS = {
    "first_light": ("service", [(3, GOLD), (13, BLUE), (6, PAPER)], 0, "flag"),
    "on_the_clock": ("service", [(5, GREEN), (2, PAPER), (9, GREEN), (6, GOLD)], 0, "clock"),
    "kept_week": ("service", [(4, MIDNIGHT), (8, PURPLE), (3, GOLD), (7, PURPLE)], 0, "wall"),
    "four_square": ("service", [(4, MIDNIGHT), (5, PURPLE), (3, GOLD), (3, PURPLE), (3, GOLD), (4, PURPLE)], 1, "ranks"),
    "full_quarter": ("distinction", [(2, GOLD), (6, PURPLE), (3, PAPER), (4, MIDNIGHT), (3, GOLD), (4, PURPLE)], 2, "peaks"),
    "under_exam": ("distinction", [(6, RED), (3, GOLD), (5, MIDNIGHT), (3, GOLD), (5, RED)], 0, "flame"),
    "true_aim": ("distinction", [(8, GREEN), (3, PAPER), (4, GREEN), (3, RED), (4, PAPER)], 0, "target"),
    "hundred_hours": ("service", [(3, GOLD), (7, STEEL), (4, BLUE), (8, STEEL)], 1, "chevron1"),
    "thousand_hours": ("distinction", [(3, GOLD), (4, MIDNIGHT), (5, RED), (3, GOLD), (7, MIDNIGHT)], 3, "chevron3"),
    "examined": ("distinction", [(5, BLUE), (3, GOLD), (6, RED), (3, GOLD), (5, PAPER)], 0, "colours"),
    "core_complete": ("order", [(3, GOLD), (8, BLUE), (2, PAPER), (4, BLUE), (5, GOLD)], 2, "star"),
    "platform_complete": ("order", [(3, GOLD), (6, TEAL), (3, MIDNIGHT), (5, TEAL), (5, GOLD)], 2, "bolts"),
    "all_twelve": ("grand", [(3, GOLD), (5, MIDNIGHT), (2, PAPER), (4, RED), (2, PAPER), (6, GOLD)], 0, "star"),
    "closed_book": ("service", [(3, PAPER), (12, TEAL), (7, GOLD)], 0, "arrow"),
    "came_back": ("service", [(3, PAPER), (6, TEAL), (4, RED), (4, TEAL), (5, GOLD)], 1, "turn"),
    "mixed_bag": ("distinction", [(5, BLUE), (3, PAPER), (5, GREEN), (3, PAPER), (6, RED)], 0, "crossed"),
    "well_judged": ("distinction", [(4, GOLD), (7, GREEN), (3, MIDNIGHT), (3, GOLD), (5, GREEN)], 1, "eye"),
    "cover_to_cover": ("distinction", [(5, STEEL), (3, MIDNIGHT), (6, TEAL), (3, GOLD), (5, MIDNIGHT)], 1, "tower"),
    "full_shelf": ("order", [(3, GOLD), (8, RED), (2, GOLD), (4, RED), (5, PAPER)], 2, "baton"),
}


def _emblem(kind: str, cx: float, cy: float, col: str, field: str):
    """A flat charge that fits a circle of radius 11."""
    def p(*pts):
        return [(cx + x, cy + y) for x, y in pts]
    if kind == "flag":
        return [line(p((-5, 9), (-5, -9)), col, 1.8), poly(p((-5, -9), (8, -5.5), (-5, -1)), fill=col)]
    if kind == "colours":
        return [line(p((-6, 9), (3, -9)), col, 1.7), line(p((6, 9), (-3, -9)), col, 1.7), poly(p((3, -9), (11, -5), (0, -2.5)), fill=col), poly(p((-3, -9), (-11, -5), (0, -2.5)), fill=col)]
    if kind == "clock":
        return [circle(cx, cy, 8.5, stroke=col, sw=1.8), line(p((0, -5.5), (0, 0), (4, 2.5)), col, 1.8)]
    if kind == "wall":
        return [rect(cx - 9, cy - 1 + 4.5 * r, 18, 3.4, fill=col) for r in range(2)] + [rect(cx - 9 + 7 * k, cy - 6, 4, 4, fill=col) for k in range(3)]
    if kind == "ranks":
        return [rect(cx - 8.5 + 5 * k, cy - 7.5, 2.8, 15, fill=col) for k in range(4)]
    if kind == "peaks":
        return [poly(p((-10, 7), (-3, -7), (1, 1), (4, -4), (10, 7)), fill=col)]
    if kind == "flame":
        return [poly(p((0, -10), (4, -4), (6.5, 2), (5, 7), (0, 10), (-5, 7), (-6.5, 2), (-3.5, -1), (-2.5, -5)), fill=col), poly(p((0, 0), (2.8, 4.5), (0, 8), (-2.8, 4.5)), fill=field)]
    if kind == "target":
        return [circle(cx, cy, 9, stroke=col, sw=1.7), circle(cx, cy, 5, stroke=col, sw=1.7), circle(cx, cy, 1.8, fill=col)]
    if kind.startswith("chevron"):
        n = int(kind[-1])
        return [line(p((-8, 3 + 5 * k - 2.5 * (n - 1)), (0, -4 + 5 * k - 2.5 * (n - 1)), (8, 3 + 5 * k - 2.5 * (n - 1))), col, 2.4) for k in range(n)]
    if kind == "arrow":
        return [line(p((0, 9), (0, -5)), col, 2.4), poly(p((0, -10), (6, -2.5), (-6, -2.5)), fill=col)]
    if kind == "turn":
        return [line(arc_pts(cx, cy, 7, 7, -30, 230, 20), col, 2.4), poly(p((6, -9.5), (9.5, -1.5), (1.5, -2.5)), fill=col)]
    if kind == "crossed":
        return [line(p((-8, 8), (8, -8)), col, 2.2), line(p((8, 8), (-8, -8)), col, 2.2), line(p((-8, 3), (-3, 8)), col, 1.8), line(p((8, 3), (3, 8)), col, 1.8)]
    if kind == "eye":
        top, low = arc_pts(cx, cy + 6, 11, 12, 210, 330, 14), arc_pts(cx, cy - 6, 11, 12, 30, 150, 14)
        return [poly(top + low, stroke=col, sw=1.7), circle(cx, cy, 3.4, fill=col), circle(cx, cy, 1.2, fill=field)]
    if kind == "tower":
        return [rect(cx - 6, cy - 4, 12, 13, fill=col), rect(cx - 1.8, cy + 3, 3.6, 6, fill=field)] + [rect(cx - 8 + 6.2 * k, cy - 9, 3.6, 5.4, fill=col) for k in range(3)]
    if kind == "baton":
        return [line(p((-7, 8), (7, -8)), col, 5), line(p((-3.6, 7.4), (-7.2, 4.2)), field, 1.1), line(p((3.6, -7.4), (7.2, -4.2)), field, 1.1), circle(cx - 8, cy + 9, 2, fill=col), circle(cx + 8, cy - 9, 2, fill=col)]
    if kind == "bolts":
        return [poly([polar(*polar(cx, cy, 6.6, d), 3.9, d + 90 * k) for k in range(4)], fill=col) for d in (0, 90, 180, 270)]
    return [poly([polar(cx, cy, (11, 3.2, 7, 3.2)[i % 4], i * 22.5) for i in range(16)], fill=col)]


def _laurel(cx: float, cy: float, r: float, fill, stroke, leaf: float = 1.0):
    """Two branches of leaves, open at the top."""
    out = []
    for side in (1, -1):
        out.append(line([polar(cx, cy, r, side * (180 - 10 * k)) for k in range(15)], stroke, 1))
        for k in range(8):
            d = side * (170 - 18.5 * k)
            for inner in (0, 1):
                x, y = polar(cx, cy, r, d)
                lean = d - side * (130 if inner else 40)
                tip = polar(x, y, 9 * leaf, lean)
                mid = polar(x, y, 4.6 * leaf, lean)
                a, b = polar(*mid, 2.3 * leaf, lean + 90), polar(*mid, 2.3 * leaf, lean - 90)
                out.append(poly([(x, y), a, tip, b], fill=fill, stroke=stroke, sw=0.7))
    return out


def medal_svg(honour: str, won: bool, label: str = "", size: int | None = None) -> str:
    return svg_doc(medal_shapes(honour, won), *MEDAL_SIZE[MEDALS[honour][0]], label, size)


def medal_shapes(honour: str, won: bool = True):
    """A medal on its ribbon, in the frame MEDAL_SIZE gives its class. The ribbon always has its colours; the metal is gold only once won."""
    grade, stripes, clasps, emblem = MEDALS[honour]
    big, high = grade == "grand", grade in ("order", "grand")
    cx, half, top, side, tip = MEDAL_SIZE[grade][0] / 2, 22, 15, 64, 80
    metal, edge = (GOLD, GOLD_DARK) if won else (DIM, GOLD)
    bright = GOLD_LIGHT if won else MIDNIGHT
    mark = MIDNIGHT if won else GOLD
    s = []

    def band(x0, x1, col):
        """One vertical stripe between two distances from the centre, cut to the ribbon's point, on both sides."""
        low = lambda x: side + (tip - side) * (1 - x / half)
        if x0 <= 0:
            return [poly([(cx - x1, top), (cx + x1, top), (cx + x1, low(x1)), (cx, tip), (cx - x1, low(x1))], fill=col)]
        return [poly([(cx + d * x0, top), (cx + d * x1, top), (cx + d * x1, low(x1)), (cx + d * x0, low(x0))], fill=col) for d in (1, -1)]

    x = half
    for width, col in stripes:
        s += band(x - width, x, col)
        x -= width
    for k in range(6):  # the weave: a fine chevron ripple in the silk
        y = top + 9 + 8 * k
        s.append(line([(cx - half, y), (cx, y + 11), (cx + half, y)], INK, 0.5, op=0.28))
    s.append(poly([(cx - half, top), (cx + half, top), (cx + half, side), (cx, tip), (cx - half, side)], stroke=GOLD, sw=0.9))
    for k in range(clasps):  # one bar on the ribbon for each step up within a family
        y = 28 + 11 * k
        s += [rect(cx - half - 2, y, 2 * half + 4, 6.4, fill=metal, stroke=edge, sw=0.9)]
        s += sparkle(cx, y + 3.2, 3, lit=True) if not won else [poly([polar(cx, y + 3.2, 3 if i % 2 == 0 else 0.9, i * 45) for i in range(8)], fill=MIDNIGHT)]
        s += [circle(cx + d * 15, y + 3.2, 0.9, fill=mark) for d in (1, -1)]
    # the brooch bar the ribbon hangs from
    s += [rect(cx - half - 5, 9, 2 * half + 10, 7.5, fill=metal, stroke=edge, sw=1), line([(cx - half - 1, 12.7), (cx + half + 1, 12.7)], mark, 0.8, op=0.8)]
    s += [circle(cx + d * (half + 6), 12.7, 4, fill=bright, stroke=edge, sw=1) for d in (1, -1)]
    if high:
        s += [poly([polar(cx, 7, (7 if big else 6, 2)[i % 2], i * 45) for i in range(8)], fill=bright, stroke=edge, sw=0.9)]
    if big:  # a pleated rosette on the silk
        ry = 47
        for i in range(24):
            s.append(poly([(cx, ry), polar(cx, ry, 20, i * 15 - 7.5), polar(cx, ry, 22, i * 15), polar(cx, ry, 20, i * 15 + 7.5)], fill=RED if i % 2 else PAPER, stroke=GOLD, sw=0.5))
        s += [circle(cx, ry, 12.5, fill=MIDNIGHT, stroke=GOLD, sw=1.4)] + star(cx, ry, 11, lit=[won] * 8, stroke_w=0.7)
    my = 146 if big else 126 if high else 111
    s += [circle(cx, 84, 4.4, stroke=GOLD, sw=1.8)]
    if grade == "service":
        s += [circle(cx, my, 24, fill=metal, stroke=edge, sw=1.4)]
        s += [circle(*polar(cx, my, 20.6, i * 15), 1, fill=bright if won else GOLD) for i in range(24)]
        s += [circle(cx, my, 17, fill=bright, stroke=edge, sw=1.2)]
        s += _emblem(emblem, cx, my, mark, bright)
    elif grade == "distinction":
        for i in range(16):  # a cut-metal rim of sixteen facets around an enamel centre
            a, m, b = polar(cx, my, 20, i * 22.5 - 11.25), polar(cx, my, 28, i * 22.5), polar(cx, my, 20, i * 22.5 + 11.25)
            s += [poly([(cx, my), a, m], fill=GOLD_LIGHT if won else DIM), poly([(cx, my), m, b], fill=GOLD_DARK if won else MIDNIGHT)]
        s.append(poly([polar(cx, my, 28 if i % 2 == 0 else 20, i * 11.25) for i in range(32)], stroke=GOLD, sw=1))
        enamel = stripes[1][1] if stripes[1][1] not in (GOLD, PAPER) else stripes[0][1]
        s += [circle(cx, my, 17.5, fill=metal, stroke=edge, sw=1), circle(cx, my, 14.6, fill=enamel if won else MIDNIGHT, stroke=GOLD, sw=1.1)]
        s += _emblem(emblem, cx, my, PAPER if won else GOLD, enamel if won else MIDNIGHT)
    else:
        long = 54 if big else 40
        if big:  # a solid sunburst behind everything
            burst = [polar(cx, my, (50, 38, 44, 38)[i % 4], i * 5) for i in range(72)]
            s.append(poly(burst, fill=GOLD_DARK if won else DIM, stroke=GOLD, sw=1))
            s.append(circle(cx, my, 36.5, fill=MIDNIGHT, stroke=GOLD, sw=1.2))
        s += _laurel(cx, my, 29 if big else 28, GREEN if won else DIM, GOLD, 0.95 if big else 0.9)
        if not won:  # keep the wreath from showing through the unstruck star
            s += [poly([polar(cx, my, (long, 13, 36 if big else 24, 13)[i % 4], i * 22.5) for i in range(16)], fill=MIDNIGHT)]
        s += star(cx, my, long, lit=[won] * 8, r_short=36 if big else 24, r_inner=15 if big else 13, stroke_w=1)
        enamel = stripes[1][1]
        s += [circle(cx, my, 16.5, fill=metal, stroke=edge, sw=1), circle(cx, my, 14, fill=enamel if won else MIDNIGHT, stroke=PAPER if won else GOLD, sw=1)]
        s += _emblem(emblem, cx, my, GOLD_LIGHT if won else GOLD, enamel if won else MIDNIGHT)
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
