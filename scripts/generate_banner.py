"""Build the two self-contained terminal banner SVGs from the processed portrait."""

from base64 import b64encode
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PORTRAIT = ROOT / "assets/generated/portrait-preview.png"


def render(theme: str) -> str:
    light = theme == "light"
    colors = {
        "page": "#F1F5F9" if light else "#0A101F",
        "panel": "#FFFFFF" if light else "#0F172A",
        "portrait": "#0A101F",
        "border": "#CBD5E1" if light else "#243149",
        "text": "#0F172A" if light else "#F8FAFC",
        "muted": "#64748B" if light else "#94A3B8",
        "purple": "#7C3AED" if light else "#A78BFA",
        "cyan": "#0891B2" if light else "#22D3EE",
        "green": "#059669" if light else "#10B981",
        "leader": "#CBD5E1" if light else "#334155",
    }
    image = b64encode(PORTRAIT.read_bytes()).decode("ascii")
    rows = [
        ("Subject", "Salim Amajjoute"),
        ("Role", "Full-Stack Developer"),
        ("Origin", "Morocco"),
        ("Education", "YouCode / UM6P"),
        ("Status", "Building, Learning, Shipping"),
        ("ToolChain", "Git | GitHub | Linux CLI"),
        ("Core.Lang", "HTML5 | CSS3 | JavaScript"),
        ("Core.Frontend", "Tailwind CSS"),
        ("Grid.Mail", "amajjoute2@gmail.com"),
        ("Grid.Portfolio", "in progress"),
        ("Grid.LinkedIn", "linkedin.com/in/salim-amajjoute"),
        ("Grid.GitHub", "github.com/amajjoute"),
    ]
    row_svg = []
    for i, (label, value) in enumerate(rows):
        y = 188 + i * 29
        val_color = colors["cyan"] if label.startswith("Grid.") else colors["text"]
        row_svg.append(
            f'<text x="488" y="{y}" class="key">{label}</text>'
            f'<line x1="650" y1="{y-5}" x2="805" y2="{y-5}" class="leader"/>'
            f'<text x="826" y="{y}" class="value" fill="{val_color}">{value}</text>'
        )
    symbols = ["&lt;/&gt;", "{ }", "$" ]
    symbol_groups = []
    for i, symbol in enumerate(symbols):
        start = i / 3
        end = (i + 1) / 3
        fade_in = start + 0.02
        fade_out = min(end, 0.98) - 0.02
        end = min(end, 0.98) if i == 2 else end
        if i == 0:
            key_times = f"0;{fade_in:.4f};{fade_out:.4f};{end:.4f};1"
            values = "0;1;1;0;0"
        else:
            key_times = f"0;{start:.4f};{fade_in:.4f};{fade_out:.4f};{end:.4f};1"
            values = "0;0;1;1;0;0"
        symbol_groups.append(
            f'<g id="symbol-{i}" opacity="{1 if i == 0 else 0}"><text x="1051" y="141" class="symbol" text-anchor="middle">{symbol}</text>'
            f'<animate attributeName="opacity" values="{values}" keyTimes="{key_times}" '
            f'dur="6s" repeatCount="indefinite"/></g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1180" height="610" viewBox="0 0 1180 610" role="img" aria-labelledby="title desc">
<title id="title">Salim Amajjoute - profile.sh live</title><desc id="desc">Terminal inspired profile card with a dithered portrait, developer information, and animated coding symbols.</desc>
<defs>
  <clipPath id="portrait-clip"><rect x="36" y="144" width="390" height="442" rx="10"/></clipPath>
  <filter id="soft-glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <style>
    text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .key {{ fill:{colors['muted']};font-size:14px;letter-spacing:.4px }}
    .value {{ fill:{colors['text']};font-size:15px;font-weight:600 }}
    .leader {{ stroke:{colors['leader']};stroke-width:1;stroke-dasharray:1 6;stroke-linecap:round }}
    .symbol {{ fill:{colors['purple']};font-size:26px;font-weight:700 }}
    @media (prefers-reduced-motion: reduce) {{ #symbol-0 {{ opacity:1 }} animate, animateMotion {{ display:none }} }}
  </style>
</defs>
<rect width="1180" height="610" rx="24" fill="{colors['page']}"/>
<rect x="12" y="12" width="1156" height="586" rx="20" fill="{colors['panel']}" stroke="{colors['border']}" stroke-width="1.5"/>
<path d="M32 70H1148" stroke="{colors['border']}"/>
<circle cx="42" cy="42" r="6" fill="#FB7185"/><circle cx="63" cy="42" r="6" fill="#FBBF24"/><circle cx="84" cy="42" r="6" fill="{colors['green']}"/>
<text x="112" y="48" fill="{colors['muted']}" font-size="16">profile.sh --live</text>
<rect x="917" y="26" width="218" height="34" rx="17" fill="{colors['page']}" stroke="{colors['border']}"/>
<text x="934" y="48" fill="{colors['purple']}" font-size="14" font-weight="700">@amajjoute</text>
<text x="1054" y="48" fill="{colors['green']}" font-size="10" font-weight="700" letter-spacing="1">LIVE</text>
<circle cx="1110" cy="43" r="4" fill="{colors['green']}" filter="url(#soft-glow)"><animate attributeName="opacity" values="1;.35;1" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="36" y="112" fill="{colors['cyan']}" font-size="13" letter-spacing="2">VISUAL.MAP</text>
<text x="472" y="112" fill="{colors['cyan']}" font-size="13" letter-spacing="2">SYSTEM.INFO</text>
<g clip-path="url(#portrait-clip)"><rect x="36" y="144" width="390" height="442" fill="{colors['portrait']}"/><image x="36" y="144" width="390" height="442" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{image}" xlink:href="data:image/png;base64,{image}"/></g>
<rect x="36" y="144" width="390" height="442" rx="10" fill="none" stroke="{colors['border']}"/>
<text x="488" y="145" fill="{colors['muted']}" font-size="12" letter-spacing="1.5">IDENTITY / 01</text>
<g>{''.join(symbol_groups)}</g>
<path d="M1011 153 C1040 171 1070 171 1102 153" fill="none" stroke="{colors['leader']}" stroke-dasharray="2 5"/>
<g fill="{colors['cyan']}" filter="url(#soft-glow)">
  <circle r="3" opacity="0"><animate attributeName="opacity" values="0;1;1;0" dur="2.8s" repeatCount="indefinite"/><animateMotion dur="2.8s" repeatCount="indefinite" path="M1011 153 C1040 171 1070 171 1102 153"/></circle>
  <circle r="2.5" opacity="0"><animate attributeName="opacity" values="0;1;1;0" dur="2.8s" begin="-.9s" repeatCount="indefinite"/><animateMotion dur="2.8s" begin="-.9s" repeatCount="indefinite" path="M1011 153 C1040 171 1070 171 1102 153"/></circle>
  <circle r="2" opacity="0"><animate attributeName="opacity" values="0;1;1;0" dur="2.8s" begin="-1.8s" repeatCount="indefinite"/><animateMotion dur="2.8s" begin="-1.8s" repeatCount="indefinite" path="M1011 153 C1040 171 1070 171 1102 153"/></circle>
</g>
{''.join(row_svg)}
<path d="M472 548H1138" stroke="{colors['border']}"/>
<text x="488" y="573" fill="{colors['muted']}" font-size="11" letter-spacing="1">BUILDING · LEARNING · SHIPPING</text>
<text x="1138" y="573" fill="{colors['green']}" font-size="11" text-anchor="end">SYSTEM ONLINE</text>
</svg>'''


if __name__ == "__main__":
    for mode in ("dark", "light"):
        (ROOT / f"{mode}.svg").write_text(render(mode), encoding="utf-8")
