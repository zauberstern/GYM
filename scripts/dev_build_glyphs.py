import json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
root = sys.argv[1]
chars = [chr(c) for c in range(32, 127)] + list("äöüÄÖÜß·’–€×°")
out = {}
for key, fn in (("display", "Fraunces72pt-Regular.ttf"), ("display_bold", "Fraunces72pt-SemiBold.ttf"), ("text", "SourceSerif4-Regular.otf"), ("mono", "JetBrainsMono-Regular.ttf")):
    f = TTFont(f"{root}/assets/fonts/{fn}")
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    glyphs = {}
    for ch in chars:
        name = cmap.get(ord(ch))
        if not name: continue
        pen = SVGPathPen(gs, ntos=lambda v: str(int(round(v))))
        gs[name].draw(pen)
        glyphs[ch] = {"w": int(round(gs[name].width)), "d": pen.getCommands()}
    os2 = f["OS/2"]
    out[key] = {"file": fn, "upm": upm, "cap": getattr(os2, "sCapHeight", 0), "glyphs": glyphs}
json.dump(out, open(f"{root}/assets/fonts/glyphs.json", "w"), ensure_ascii=True, separators=(",", ":"), sort_keys=True)
print({k: len(v["glyphs"]) for k, v in out.items()})
