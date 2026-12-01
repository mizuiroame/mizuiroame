"""Build assets/header.svg, the profile banner: Mizuiro's mark (the 水色 seal and
MIZUIRO), a line about the apps, and their icons.

The mark's pieces (assets/brand-bg.png, brand-seal.png, brand-wordmark.png)
are pictures made on the PC by switch2homebrew-submit/tools/brand.py, so the
banner looks the same on every screen without its fonts; this only puts them
together, which needs nothing but the standard library.
"""

from __future__ import annotations

import base64
import sys

from update_stats import APPS, ROOT, icon_uri

OUT = ROOT / "assets" / "header.svg"
WIDTH, HEIGHT = 840, 210
ICON, ICON_GAP = 42, 10
ROW_Y = (42, 118)  # The two rows of icons.
SEAL_H = 150
WORD_H = 34


def asset_uri(name: str) -> str:
    data = (ROOT / "assets" / name).read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


def render() -> str:
    # Two rows at the right, the second centered under the first, clear of the text.
    per_row = (len(APPS) + 1) // 2
    block_w = per_row * ICON + (per_row - 1) * ICON_GAP
    right = WIDTH - 40
    icons = []
    for i, app in enumerate(APPS):
        row, col = divmod(i, per_row)
        in_row = min(per_row, len(APPS) - row * per_row)
        row_w = in_row * ICON + (in_row - 1) * ICON_GAP
        x = right - block_w + (block_w - row_w) / 2 + col * (ICON + ICON_GAP)
        y = ROW_Y[row]
        icons.append(
            f'<g>'
            f'<image x="{x:g}" y="{y}" width="{ICON}" height="{ICON}" href="{icon_uri(app)}" clip-path="url(#round)"/>'
            f'<rect x="{x + ICON / 2 - 10:g}" y="{y + ICON + 7}" width="20" height="3" rx="1.5" fill="{app.accent}"/></g>'
        )
    seal_w = round(SEAL_H * 202 / 334)
    word_w = round(WORD_H * 611 / 122)
    text_x = 40 + seal_w + 28
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Mizuiro: homebrew apps for Nintendo Switch 2">
  <title>Mizuiro: homebrew apps for Nintendo Switch 2</title>
  <defs>
    <clipPath id="card"><rect width="{WIDTH}" height="{HEIGHT}" rx="18"/></clipPath>
    <clipPath id="round" clipPathUnits="objectBoundingBox"><rect width="1" height="1" rx="0.22"/></clipPath>
  </defs>
  <style>
    text {{ font-family: "Segoe UI", -apple-system, "Helvetica Neue", Arial, sans-serif; }}
    .sub {{ fill: #C9D2D6; font-size: 15px; letter-spacing: 0.3px; }}
    .tag {{ fill: #7E8A90; font-size: 11px; font-weight: 600; letter-spacing: 2.2px; }}
  </style>
  <g clip-path="url(#card)">
    <image width="{WIDTH}" height="{HEIGHT}" href="{asset_uri('brand-bg.png')}" preserveAspectRatio="none"/>
  </g>
  <image x="40" y="{(HEIGHT - SEAL_H) // 2}" width="{seal_w}" height="{SEAL_H}" href="{asset_uri('brand-seal.png')}"/>
  <image x="{text_x}" y="62" width="{word_w}" height="{WORD_H}" href="{asset_uri('brand-wordmark.png')}"/>
  <text x="{text_x}" y="124" class="sub">Video, music, radio, books, photos, notes, study</text>
  <text x="{text_x}" y="146" class="sub">and Japanese, plus file transfers and PC games.</text>
  <text x="{text_x}" y="172" class="tag">SWITCH 2 HOMEBREW · KAIHEN</text>
  {''.join(icons)}
</svg>
"""


def main() -> int:
    OUT.write_text(render(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
