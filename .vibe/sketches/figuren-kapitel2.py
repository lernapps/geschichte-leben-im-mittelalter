#!/usr/bin/env python3
"""Erzeugt src/images/dreifelder.svg und src/images/klosteranlage.svg (eigene Zeichnung, ohne Text)."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / "src" / "images"
S = "#4b3b2a"

dreifelder = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200">
<defs>
<pattern id="furchen" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#e6d27a"/><path d="M0 2H8M0 6H8" stroke="#b89a3a" stroke-width="1.4"/></pattern>
<pattern id="halme" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#9fc46a"/><path d="M2 8V3M6 8V2" stroke="#5d8a3a" stroke-width="1.4"/></pattern>
<pattern id="gras" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#cfd9a0"/><circle cx="3" cy="3" r="1.2" fill="#8a9a5a"/><circle cx="8" cy="7" r="1.2" fill="#8a9a5a"/></pattern>
</defs>
<rect width="400" height="200" fill="#e8e1c9"/>
<rect x="15" y="25" width="110" height="150" fill="url(#furchen)" stroke="{S}" stroke-width="2"/>
<rect x="145" y="25" width="110" height="150" fill="url(#halme)" stroke="{S}" stroke-width="2"/>
<rect x="275" y="25" width="110" height="150" fill="url(#gras)" stroke="{S}" stroke-width="2"/>
</svg>
'''

kloster = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260">
<rect width="400" height="260" fill="#e8e1c9"/>
<rect x="10" y="10" width="380" height="240" fill="none" stroke="{S}" stroke-width="2.4" stroke-dasharray="8 5"/>
<rect x="40" y="100" width="110" height="40" fill="#d9d0b8" stroke="{S}" stroke-width="1.6"/>
<rect x="80" y="80" width="30" height="80" fill="#d9d0b8" stroke="{S}" stroke-width="1.6"/>
<rect x="155" y="95" width="90" height="90" fill="#efe6d0" stroke="{S}" stroke-width="1.6"/>
<rect x="170" y="110" width="60" height="60" fill="#b9d39a" stroke="{S}" stroke-width="1.2"/>
<rect x="155" y="50" width="90" height="40" fill="#e7dfc9" stroke="{S}" stroke-width="1.6"/>
<rect x="250" y="95" width="50" height="90" fill="#e7dfc9" stroke="{S}" stroke-width="1.6"/>
<rect x="155" y="190" width="90" height="36" fill="#e7dfc9" stroke="{S}" stroke-width="1.6"/>
<rect x="20" y="170" width="110" height="50" fill="#e7dfc9" stroke="{S}" stroke-width="1.6"/>
<rect x="310" y="60" width="70" height="170" fill="#d6c7a0" stroke="{S}" stroke-width="1.6"/>
<path d="M195 10V24" stroke="{S}" stroke-width="6"/>
</svg>
'''

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "dreifelder.svg").write_text(dreifelder, encoding="utf-8")
    (OUT / "klosteranlage.svg").write_text(kloster, encoding="utf-8")
    print("ok")
