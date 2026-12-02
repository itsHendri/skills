"""Redraw part of a Whiteboard as a PNG, to look at what someone sketched.

    python3 board_snapshot.py ELEMENTS_DIR BLOBS.json X0 Y0 X1 Y1 OUT.png [SCALE]

ELEMENTS_DIR: the folder an ArtifactData `list` of `elements` with `out_dir` wrote (one JSON per element).
BLOBS.json:   {"<blob id>": "/local/path/of/the/uploaded/file", ...}, kept from the upload results.
X0 Y0 X1 Y1:  the board region to draw, in board units.
Draws images (with their `turn` in degrees), pen strokes and text into an SVG with the pictures
embedded, then rasterises it with macOS Quick Look (qlmanage), which needs no extra installs.
"""
import base64
import glob
import json
import os
import subprocess
import sys
import tempfile


def main():
    edir, blobs, x0, y0, x1, y1, out = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7]
    scale = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
    blob = json.load(open(blobs))
    els = []
    for f in sorted(glob.glob(os.path.join(edir, "*.json"))):
        d = json.load(open(f))
        els.append(d.get("data", d))
    w, h = x1 - x0, y1 - y0
    parts = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{x0} {y0} {w} {h}' width='{w * scale:.0f}' height='{h * scale:.0f}'>",
             f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' fill='#fafaf7'/>"]
    for e in els:                          # pictures first, then text, then pen on top
        if e.get("type") != "image" or "src" not in e:
            continue
        path = blob.get(e["src"].split("/")[-1])
        if not path:
            parts.append(f"<rect x='{e['x']}' y='{e['y']}' width='{e['w']}' height='{e['h']}' fill='#ddd'/>")
            continue
        mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
        data = base64.b64encode(open(path, "rb").read()).decode()
        cx, cy = e["x"] + e["w"] / 2, e["y"] + e["h"] / 2
        parts.append(f"<image href='data:{mime};base64,{data}' x='{e['x']}' y='{e['y']}' width='{e['w']}' height='{e['h']}' "
                     f"transform='rotate({e.get('turn', 0)} {cx} {cy})'/>")
    for e in els:
        if e.get("type") == "text":
            size = {"small": 14, "body": 16, "large": 28, "title": 48, "huge": 96}.get(e.get("size"), 16)
            t = str(e.get("text", "")).replace("&", "&amp;").replace("<", "&lt;")[:120]
            parts.append(f"<text x='{e['x']}' y='{e['y'] + size}' font-size='{size}' font-family='Helvetica'>{t}</text>")
    for e in els:
        if e.get("type") != "stroke":
            continue
        p = e["points"]
        if len(p) <= 2:
            parts.append(f"<circle cx='{e['x'] + p[0]}' cy='{e['y'] + p[1]}' r='2.5' fill='#c4562c'/>")
            continue
        pts = " ".join(f"{e['x'] + p[i]:.1f},{e['y'] + p[i + 1]:.1f}" for i in range(0, len(p) - 1, 2))
        parts.append(f"<polyline points='{pts}' fill='none' stroke='#c4562c' stroke-width='{e.get('width', 3)}' "
                     "stroke-linecap='round' stroke-linejoin='round'/>")
    parts.append("</svg>")
    tmp = tempfile.mkdtemp()
    svg = os.path.join(tmp, "board.svg")
    open(svg, "w").write("".join(parts))
    subprocess.run(["qlmanage", "-t", "-s", str(int(max(w, h) * scale)), "-o", tmp, svg], capture_output=True)
    os.replace(svg + ".png", out)
    print(out)


if __name__ == "__main__":
    main()
