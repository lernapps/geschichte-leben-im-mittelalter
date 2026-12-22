#!/usr/bin/env python3
"""Erzeugt src/images/wimmelbild-1..5.svg (eigene Zeichnung, kein Text im Bild).

Jede Fassung enthält die vorige und fügt hinzu:
1 Dorf mit Kirche, Felder, Fluss, Burg auf dem Hügel
2 + Fronhof (Gutshof) und Kloster
3 + Stadt mit Mauer, Markt und Rathaus
(4 + Hafen mit Schiff am Fluss: Teil von 5, keine eigene Datei)
5 + Judengasse in der Stadt
Marken (x, y in Prozent des Bildes) je Fassung stehen in LABELS.
Aufruf: python3 .vibe/sketches/wimmelbild.py
"""
import pathlib

W, H = 400, 260
OUT = pathlib.Path(__file__).resolve().parents[2] / "src" / "images"

# Standorte der Marken (Prozent), wie in den Seiten: neben den Figuren, damit sie nichts verdecken.
# Die Seiten sind maßgeblich; unten rechts liegt die Lizenzangabe über dem Bild.
LABELS = {
    1: {"bauern": (49, 85), "pfarrer": (68, 78), "ritter": (33, 43), "burg": (17.5, 12)},
    2: {"fronhof": (32, 46), "bauern": (49, 85), "felder": (85, 66), "kloster": (92, 40)},
    3: {"stadtmauer": (77, 57), "rathaus": (95, 48), "markt": (94, 75), "kaufmann": (75, 77)},
    5: {"judengasse": (87, 76)},
}


def rect(x, y, w, h, fill, stroke="#4b3b2a", sw=1.2, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def poly(points, fill, stroke="#4b3b2a", sw=1.2):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def circle(x, y, r, fill, stroke="#4b3b2a", sw=1.2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def house(x, y, w=22, h=14, wall="#e8d9b5", roof="#a4552e"):
    return rect(x, y, w, h, wall) + poly([(x - 2, y), (x + w / 2, y - 10), (x + w + 2, y)], roof)


def person(x, y, body, head="#f1d3b0", s=1.0):
    return (
        circle(x, y - 13 * s, 3.2 * s, head)
        + poly([(x - 4 * s, y), (x - 2.6 * s, y - 10 * s), (x + 2.6 * s, y - 10 * s), (x + 4 * s, y)], body)
    )


def base():
    parts = [
        rect(0, 0, W, H, "#cfe3ee", stroke="none", sw=0),
        poly([(0, 150), (60, 100), (130, 140), (200, 105), (290, 140), (400, 110), (400, 260), (0, 260)], "#b9d39a", stroke="#6c8a4b"),
        rect(0, 150, W, 110, "#c6dca3", stroke="none", sw=0),
        # Fluss
        '<path d="M0 235 C80 222 160 250 240 236 C310 224 360 244 400 232 L400 260 L0 260 Z" fill="#7fb4d6" stroke="#4a7fa6" stroke-width="1.2"/>',
        # Weg
        '<path d="M70 150 C100 170 150 160 200 175 C250 190 300 175 340 180" fill="none" stroke="#c9a96e" stroke-width="6" stroke-linecap="round"/>',
    ]
    # Dorf
    for dx, dy in [(165, 160), (195, 150), (225, 163), (180, 182), (212, 184)]:
        parts.append(house(dx, dy))
    # Felder (Streifen)
    for i, c in enumerate(["#e6d27a", "#9fc46a", "#d6b95f"]):
        parts.append(rect(255 + i * 22, 150, 20, 46, c, stroke="#7a6a2a"))
    # Burg auf Hügel
    parts.append(poly([(30, 120), (70, 70), (110, 120)], "#a89c7e", stroke="#6b604a"))
    parts.append(rect(55, 62, 30, 28, "#c9c1ab", stroke="#6b604a"))
    parts.append(rect(51, 52, 10, 16, "#b8b09a", stroke="#6b604a"))
    parts.append(rect(79, 52, 10, 16, "#b8b09a", stroke="#6b604a"))
    # Dorfkirche mit Pfarrer
    parts.append(rect(205, 126, 18, 12, "#efe6d0", stroke="#6b604a"))
    parts.append(rect(221, 116, 8, 22, "#d9d0b8", stroke="#6b604a"))
    parts.append(poly([(219, 116), (225, 106), (231, 116)], "#8a3a3a"))
    parts.append(person(243, 200, "#2f2f3a"))
    # Bauernfamilie im Dorf
    parts += [person(185, 200, "#8a5a3a"), person(196, 202, "#a05a5a"), person(206, 203, "#5a7a9a", s=0.75)]
    # Ritter am Burgweg
    parts += [person(103, 118, "#707a86")]
    return parts


def build(n):
    parts = base()
    if n >= 2:
        # Fronhof
        parts.append(rect(110, 155, 38, 22, "#d9c7a0"))
        parts.append(poly([(106, 155), (129, 140), (152, 155)], "#8f4a2a"))
        parts.append(rect(122, 164, 12, 13, "#8a6a3a"))
        # Kloster
        parts.append(rect(300, 98, 52, 26, "#e7dfc9", stroke="#6b604a"))
        parts.append(rect(332, 82, 16, 42, "#d9d0b8", stroke="#6b604a"))
        parts.append(poly([(330, 82), (340, 70), (350, 82)], "#8a3a3a"))
        parts.append(person(322, 132, "#3a3a46"))
    if n >= 3:
        # Stadt mit Mauer
        parts.append(rect(325, 150, 70, 58, "#e8d9b5", stroke="#6b604a", sw=1.4))
        for x in range(325, 395, 14):
            parts.append(rect(x, 144, 8, 8, "#c9c1ab", stroke="#6b604a"))
        for dx, dy in [(333, 168), (359, 170), (342, 190)]:
            parts.append(house(dx, dy, 18, 12))
        parts.append(rect(371, 156, 20, 28, "#c9c1ab", stroke="#6b604a"))
        parts.append(poly([(368, 156), (381, 142), (394, 156)], "#8a3a3a"))
        parts.append(person(320, 205, "#4a7a5a"))
    if n >= 4:
        # Hafen mit Schiff
        parts.append(rect(215, 228, 60, 6, "#8a6a3a"))
        parts.append(poly([(225, 240), (270, 240), (262, 250), (233, 250)], "#7a4a2a"))
        parts.append(rect(247, 214, 2, 26, "#4b3b2a", stroke="#4b3b2a", sw=0.5))
        parts.append(poly([(249, 216), (249, 236), (268, 236)], "#f1ecdc"))
    if n >= 5:
        # Judengasse: eine enge Gasse mit Häusern in der Stadt
        parts.append(rect(366, 186, 14, 22, "#d6c7a0", stroke="#6b604a"))
        parts.append(poly([(364, 186), (373, 178), (382, 186)], "#7a5a3a"))
        parts.append(person(386, 204, "#6a4a7a", s=0.9))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>\n"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n in (1, 2, 3, 5):
        (OUT / f"wimmelbild-{n}.svg").write_text(build(n), encoding="utf-8")
    print("ok")
