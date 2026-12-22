#!/usr/bin/env python3
"""Erzeugt src/images/handelskarte.svg: schematische Karte (eigene Zeichnung, ohne Text, nicht maßstabsgetreu).
Gibt die Beschriftungsstandorte (Prozent) aus."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / "src" / "images" / "handelskarte.svg"
W, H = 400, 260
LON0, LON1, LAT0, LAT1 = -20, 125, 0, 66

def xy(lon, lat):
    return ((lon - LON0) / (LON1 - LON0) * W, (LAT1 - lat) / (LAT1 - LAT0) * H)

def poly(pts, fill, stroke="#7a6a40"):
    p = " ".join("%.1f,%.1f" % xy(*q) for q in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"/>'

eurasien = [(-10, 36), (-9, 43), (-2, 48), (3, 51), (8, 54), (9, 57), (5, 59), (6, 62), (14, 66), (125, 66), (125, 30), (118, 22), (108, 20), (95, 17), (88, 22), (80, 9), (73, 18), (66, 25), (57, 26), (52, 24), (44, 13), (39, 22), (35, 28), (35, 33), (28, 36), (26, 40), (20, 40), (18, 39), (14, 38), (9, 42), (3, 42), (-2, 37)]
britannien = [(-5, 50), (1, 51), (2, 53), (-2, 56), (-5, 58), (-6, 55), (-4, 52)]
afrika = [(-17, 21), (-10, 30), (-6, 36), (10, 37), (11, 33), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11), (46, 0), (-8, 0), (-8, 5), (-12, 8), (-17, 14)]
city = {"luebeck": (10.7, 53.9), "london": (-0.1, 51.5), "bruegge": (3.2, 51.2), "nowgorod": (31.3, 58.5),
        "levante": (36, 35), "changan": (108.9, 34.3), "timbuktu": (-3, 16.8), "taghaza": (-4, 23.6), "sidschilmasa": (-4.3, 31.3)}

def line(a, b, dash, w=2.4, col="#3a4a7a"):
    (x1, y1), (x2, y2) = xy(*city[a]), xy(*city[b])
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round"/>'

def dot(name):
    x, y = xy(*city[name])
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="#fff" stroke="#2a2a2a" stroke-width="1.6"/>'

parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#cfe3ee"/>',
         poly(eurasien, "#e8e1c9"), poly(britannien, "#e8e1c9"), poly(afrika, "#ecdcae")]
# Hanse: durchgezogen, Seidenstraße: gestrichelt, Sahara: gepunktet
parts += [line("nowgorod", "luebeck", "0"), line("luebeck", "bruegge", "0"), line("bruegge", "london", "0")]
parts += [line("levante", "changan", "9 5", col="#8a3a3a")]
parts += [line("sidschilmasa", "taghaza", "2 5", col="#2a6a3a"), line("taghaza", "timbuktu", "2 5", col="#2a6a3a")]
for c in city:
    parts.append(dot(c))
parts.append("</svg>")
OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
for c, (lon, lat) in city.items():
    x, y = xy(lon, lat)
    print(c, round(x / W * 100, 1), round(y / H * 100, 1))
