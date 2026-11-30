"""Generate the profile banner and the language dots used in the README.

Usage: python make_profile_art.py <output_dir>

Colours follow GitHub's own dark palette (Primer): near-black canvas, blue accent,
white and grey text. Plain SVG, no external fonts or images.
"""
import os
import sys
from xml.sax.saxutils import escape

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# GitHub dark palette
CANVAS = "#0D1117"
INSET = "#010409"
BORDER = "#30363D"
BLUE = "#58A6FF"      # accent / links
BLUE_DEEP = "#1F6FEB"
WHITE = "#F0F6FC"
MUTED = "#9198A1"

# GitHub's own language colours, used for the small dots in the project list
LANG_DOTS = {"python": "#3572A5", "typescript": "#3178C6", "cpp": "#F34B7D"}


def text_width(s, size):
    return len(s) * size * 0.56


def iso_cube(cx, cy, s, stroke, opacity=1.0):
    dx, dy = s * 0.866, s * 0.5
    top = f"M{cx} {cy-s} L{cx+dx} {cy-s+dy} L{cx} {cy} L{cx-dx} {cy-s+dy} Z"
    left = f"M{cx-dx} {cy-s+dy} L{cx} {cy} L{cx} {cy+s} L{cx-dx} {cy+dy} Z"
    right = f"M{cx+dx} {cy-s+dy} L{cx} {cy} L{cx} {cy+s} L{cx+dx} {cy+dy} Z"
    return (f'<g fill="none" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round" opacity="{opacity}">'
            f'<path d="{top}"/><path d="{left}"/><path d="{right}"/></g>')


def banner():
    W, H = 1200, 280
    chips = ["NVIDIA Omniverse", "OpenUSD", "Isaac Sim / Lab", "ROS 2", "Python · C++"]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H-54}" viewBox="0 40 {W} {H-54}" role="img" aria-label="Mohit Malik: Physical AI, robot simulation, digital twins">',
        "<defs>",
        # the glow is an ellipse that reaches zero opacity well inside the image, so no edge can show
        f'<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{BLUE_DEEP}" stop-opacity="0.46"/><stop offset="0.35" stop-color="{BLUE_DEEP}" stop-opacity="0.24"/><stop offset="0.7" stop-color="{BLUE_DEEP}" stop-opacity="0.06"/><stop offset="1" stop-color="{BLUE_DEEP}" stop-opacity="0"/></radialGradient>',
        f'<linearGradient id="floor" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BLUE}" stop-opacity="0"/><stop offset="0.3" stop-color="{BLUE}" stop-opacity="0.32"/><stop offset="0.7" stop-color="{BLUE}" stop-opacity="0.32"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>',
        "<style>",
        # no background and no border: the banner sits directly on the page, in both themes
        ".t{fill:#1F2328}.m{fill:#59636E}.cv{fill:#FFFFFF}.cs{stroke:#FFFFFF}.ry{stroke:#1F2328}",
        "@media (prefers-color-scheme:dark){.t{fill:#F0F6FC}.m{fill:#9198A1}.cv{fill:#0D1117}.cs{stroke:#0D1117}.ry{stroke:#F0F6FC}}",
        "@keyframes sway{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(9deg)}}",
        "@keyframes sway2{0%,100%{transform:rotate(10deg)}50%{transform:rotate(-14deg)}}",
        "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}",
        "@keyframes dash{to{stroke-dashoffset:-48}}",
        ".a1{transform-origin:930px 222px;animation:sway 7s ease-in-out infinite}",
        ".a2{transform-origin:930px 118px;animation:sway2 5s ease-in-out infinite}",
        ".p{animation:pulse 2.6s ease-in-out infinite}",
        ".d{stroke-dasharray:6 6;animation:dash 2.4s linear infinite}",
        "@media (prefers-reduced-motion:reduce){.a1,.a2,.p,.d{animation:none}}",
        "</style>",
        "</defs>",
        "<g>",
        '<ellipse cx="925" cy="153" rx="265" ry="104" fill="url(#glow)"/>',
    ]
    # digital-twin cubes
    o.append(iso_cube(1085, 194, 44, BLUE, 0.55))
    o.append(iso_cube(1085, 106, 44, BLUE, 0.28))
    o.append(iso_cube(1010, 238, 30, BLUE_DEEP, 0.55))
    o.append(iso_cube(770, 236, 26, BLUE_DEEP, 0.45))
    o.append(f'<rect x="690" y="247.25" width="480" height="1.5" fill="url(#floor)"/>')
    # robot arm: base -> shoulder (930,222) -> elbow (930,118) -> wrist
    o.append(f'<path d="M896 248 h68 l-10 -18 h-48 z" class="cv" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>')
    o.append('<g class="a1">')
    o.append(f'<path d="M930 222 L930 118" stroke="{BLUE}" stroke-width="13" stroke-linecap="round"/>')
    o.append(f'<path d="M930 222 L930 118" class="cs" stroke-width="5" stroke-linecap="round"/>')
    o.append('<g class="a2">')
    o.append(f'<path d="M930 118 L1012 70" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<path d="M930 118 L1012 70" class="cs" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<path d="M1012 70 l16 -2 M1012 70 l10 14 M1028 68 l8 8 M1022 84 l11 -3" stroke="{BLUE}" stroke-width="3.5" stroke-linecap="round" fill="none"/>')
    o.append(f'<circle cx="1012" cy="70" r="6.5" class="cv" stroke="{BLUE}" stroke-width="3"/>')
    o.append(f'<path class="d ry" d="M1036 78 L1085 150" stroke-opacity="0.75" stroke-width="1.6" fill="none"/>')
    o.append("</g>")
    o.append(f'<circle cx="930" cy="118" r="9" class="cv" stroke="{BLUE}" stroke-width="3.5"/>')
    o.append("</g>")
    o.append(f'<circle cx="930" cy="222" r="11" class="cv" stroke="{BLUE}" stroke-width="4"/>')
    o.append(f'<circle class="p" cx="930" cy="222" r="4" fill="{BLUE}"/>')
    # text
    o.append(f'<text x="0" y="112" font-family="{FONT}" font-size="60" font-weight="700" letter-spacing="-1" class="t">Mohit Malik</text>')
    o.append(f'<text x="2" y="154" font-family="{FONT}" font-size="24" font-weight="600" fill="{BLUE}">Physical AI  ·  Robot Simulation  ·  Digital Twins</text>')
    o.append(f'<text x="2" y="187" font-family="{FONT}" font-size="16.5" class="m">M.Eng. Mechatronic &amp; Cyber-Physical Systems, THD Deggendorf  ·  ex-EDAG, BMW plant simulation</text>')
    x = 2
    for c in chips:
        cw = text_width(c, 14) + 28
        o.append(f'<rect x="{x:.0f}" y="212" width="{cw:.0f}" height="30" rx="15" fill="#388BFD" fill-opacity="0.10" stroke="#388BFD" stroke-opacity="0.40"/>')
        o.append(f'<text x="{x + cw/2:.0f}" y="232" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="500" fill="{BLUE}">{escape(c)}</text>')
        x += cw + 10
    o.append("</g>")
    o.append("</svg>")
    return "\n".join(o)


def dot(colour):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 12 12">'
            f'<circle cx="6" cy="6" r="5.5" fill="{colour}"/></svg>')


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "banner.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(banner())
    for name, colour in LANG_DOTS.items():
        with open(os.path.join(out, f"dot-{name}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(dot(colour))
    print("wrote banner and", len(LANG_DOTS), "dots to", out)


if __name__ == "__main__":
    main()
