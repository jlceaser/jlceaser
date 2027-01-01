"""Builds the CEDRA Interactive panel: the studio's five games as a row of posters, the ones on the studio's website,
with a light that walks along the row and warms each in turn.

Run: python assets/make_games.py  -> writes games.svg next to this file.
"""
import base64

from common import DIM, FG, HERE, INK, NAME, PEACH, SUN, W, card, write

GAMES = [  # poster, title, status
    ("one-line", "One Line", "Out now"),
    ("cube-party", "Cube Party", "Out now"),
    ("gastro", "GASTRO", "In development"),
    ("liar-lab", "Liar Lab", "In development"),
    ("gunshot", "Gunshot", "In development"),
]
GAP = 14
PW = (W - 80 - GAP * (len(GAMES) - 1)) / len(GAMES)  # poster width; posters are 2:3
PH = PW * 1.5
TOP = 84
H = round(TOP + PH + 92)
EASE = "cubic-bezier(.16,1,.3,1)"
CYCLE = 12.5  # seconds for the light to walk the row


def poster(i, slug, title, status):
    x, cx, n = 40 + i * (PW + GAP), 40 + i * (PW + GAP) + PW / 2, len(GAMES)
    uri = base64.b64encode((HERE / "posters" / f"{slug}.jpg").read_bytes()).decode()
    on, off = 100 * i / n, 100 * (i + 1) / n
    frames = (f"@keyframes lit{i} {{ 0%, {on:.1f}% {{ opacity: 0; }} {on + 4:.1f}%, {off - 3:.1f}% {{ opacity: 1; }} {min(off + 2, 100):.1f}%, 100% {{ opacity: 0; }} }}\n"
              f"  @keyframes dim{i} {{ 0%, {on:.1f}% {{ opacity: .42; }} {on + 4:.1f}%, {off - 3:.1f}% {{ opacity: 0; }} {min(off + 2, 100):.1f}%, 100% {{ opacity: .42; }} }}")
    dot = (f'<circle cx="{x + 4:.1f}" cy="{TOP + PH + 53:.1f}" r="3.5" fill="{SUN}"/>' if status == "Out now" else
           f'<circle cx="{x + 4:.1f}" cy="{TOP + PH + 53:.1f}" r="3" fill="none" stroke="{DIM}" stroke-width="1.3"/>')
    return f"""  <g class="rise" style="animation-delay:{.15 + i * .1:.2f}s">
    <ellipse class="walk glow" cx="{cx:.1f}" cy="{TOP + PH - 4:.1f}" rx="{PW * .62:.0f}" ry="34" fill="url(#ember)" style="animation-name:lit{i}"/>
    <clipPath id="p{i}"><rect x="{x:.1f}" y="{TOP}" width="{PW:.1f}" height="{PH:.1f}" rx="10"/></clipPath>
    <image href="data:image/jpeg;base64,{uri}" x="{x:.1f}" y="{TOP}" width="{PW:.1f}" height="{PH:.1f}" clip-path="url(#p{i})"/>
    <rect class="walk" x="{x:.1f}" y="{TOP}" width="{PW:.1f}" height="{PH:.1f}" rx="10" fill="{INK}" opacity="0" style="animation-name:dim{i}"/>
    <rect x="{x + .5:.1f}" y="{TOP + .5}" width="{PW - 1:.1f}" height="{PH - 1:.1f}" rx="9.5" fill="none" stroke="{FG}" stroke-opacity=".14"/>
    <rect class="walk" x="{x:.1f}" y="{TOP}" width="{PW:.1f}" height="{PH:.1f}" rx="10" fill="none" stroke="{PEACH}" stroke-width="1.8" opacity="0" style="animation-name:lit{i}"/>
    <text x="{x:.1f}" y="{TOP + PH + 34:.1f}" class="title">{title}</text>
    {dot}<text x="{x + 15:.1f}" y="{TOP + PH + 57.5:.1f}" class="status"{f' style="fill:{NAME}"' if status == "Out now" else ""}>{status}</text>
  </g>""", frames


def svg():
    posters, frames = zip(*(poster(i, *g) for i, g in enumerate(GAMES)))
    defs = f"""<radialGradient id="ember"><stop offset="0" stop-color="{SUN}" stop-opacity=".6"/><stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>"""
    css = f"""  .eyebrow {{ font-size: 11.5px; font-weight: 500; letter-spacing: .2em; fill: {FG}; fill-opacity: .82; }}
  .title {{ font-size: 18px; font-weight: 600; letter-spacing: -.01em; }}
  .status {{ font-size: 13px; font-weight: 500; fill: {DIM}; }}
  .rise {{ animation: rise 1.1s {EASE} both; }}
  .walk {{ animation-duration: {CYCLE}s; animation-iteration-count: infinite; animation-timing-function: ease-in-out; }}
  .glow {{ opacity: 0; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  {chr(10).join("  " + f for f in frames)}"""
    body = f"""  <text x="40" y="52" class="eyebrow">02 — CEDRA INTERACTIVE</text>
  <text x="{W - 40}" y="52" text-anchor="end" class="eyebrow">THE GAMES WE MAKE</text>
{chr(10).join(posters)}"""
    label = "CEDRA Interactive, the games we make: " + ", ".join(f"{t} ({s.lower()})" for _, t, s in GAMES) + "."
    return card(H, body, label=label, defs=defs, css=css, faces=[("sans", 500), ("sans", 600)])


if __name__ == "__main__":
    write("games.svg", svg())
