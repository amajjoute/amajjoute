"""Generate theme-specific animated profile cards with a scattered pixel reveal."""

from math import cos, pi, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PORTRAIT_PATH = ROOT / "assets/generated/portrait-preview.png"
GRID = (300, 340)
PORTRAIT_BOX = (36, 144, 426, 586)
CARD = (1180, 610)

THEMES = {
    "dark": {
        "page": "#0A101F", "panel": "#0F172A", "border": "#243149",
        "text": "#F8FAFC", "muted": "#94A3B8", "purple": "#A78BFA",
        "cyan": "#22D3EE", "green": "#10B981", "leader": "#334155",
    },
    "light": {
        "page": "#F1F5F9", "panel": "#FFFFFF", "border": "#CBD5E1",
        "text": "#0F172A", "muted": "#64748B", "purple": "#7C3AED",
        "cyan": "#0891B2", "green": "#059669", "leader": "#CBD5E1",
    },
}

ROWS = [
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


def font(size: int, bold: bool = False):
    name = "consolab.ttf" if bold else "consola.ttf"
    path = Path("C:/Windows/Fonts") / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def cubic(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
            u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1])


def portrait_layers():
    with Image.open(PORTRAIT_PATH) as source:
        grid = source.convert("RGB").resize(GRID, Image.Resampling.NEAREST)
    portrait = grid.resize((PORTRAIT_BOX[2]-PORTRAIT_BOX[0], PORTRAIT_BOX[3]-PORTRAIT_BOX[1]), Image.Resampling.NEAREST)
    rounded = Image.new("L", portrait.size, 0)
    ImageDraw.Draw(rounded).rounded_rectangle((0, 0, portrait.width-1, portrait.height-1), radius=10, fill=255)
    grid_pixels = grid.load()
    active = [(x, y) for y in range(GRID[1]) for x in range(GRID[0]) if grid_pixels[x, y] != (10, 16, 31)]
    Random(84230).shuffle(active)
    return portrait, rounded, active


def render(theme_name, reveal_count, phase, portrait_data):
    c = THEMES[theme_name]
    portrait, rounded, active = portrait_data
    canvas = Image.new("RGB", CARD, c["page"])
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((12, 12, 1168, 598), radius=20, fill=c["panel"], outline=c["border"], width=2)
    d.line((32, 70, 1148, 70), fill=c["border"], width=1)

    # Terminal chrome and title.
    for x, color in ((42, "#FB7185"), (63, "#FBBF24"), (84, c["green"])):
        d.ellipse((x-6, 36, x+6, 48), fill=color)
    d.text((112, 34), "profile.sh --live", font=font(16), fill=c["muted"])
    d.rounded_rectangle((917, 26, 1135, 60), radius=17, fill=c["page"], outline=c["border"], width=1)
    d.text((934, 34), "@amajjoute", font=font(14, True), fill=c["purple"])
    d.text((1054, 38), "LIVE", font=font(10, True), fill=c["green"])
    pulse = 4 + (1 if phase % 8 < 4 else 0)
    d.ellipse((1110-pulse, 43-pulse, 1110+pulse, 43+pulse), fill=c["green"])

    # Section labels and portrait reveal. The pixel order is shuffled, never a wipe.
    d.text((36, 98), "VISUAL.MAP", font=font(13), fill=c["cyan"])
    d.text((472, 98), "SYSTEM.INFO", font=font(13), fill=c["cyan"])
    d.rounded_rectangle(PORTRAIT_BOX, radius=10, fill="#0A101F", outline=c["border"], width=1)
    if reveal_count:
        mask = Image.new("L", GRID, 0)
        md = ImageDraw.Draw(mask)
        for x, y in active[:reveal_count]:
            md.point((x, y), fill=255)
        mask = mask.resize(portrait.size, Image.Resampling.NEAREST)
        canvas.paste(Image.composite(portrait, Image.new("RGB", portrait.size, "#0A101F"), mask),
                     PORTRAIT_BOX[:2], rounded)

    # Right-side readout with dotted leaders.
    d.text((488, 127), "IDENTITY / 01", font=font(12), fill=c["muted"])
    symbols = ("</>", "{ }", "$")
    symbol = symbols[(phase // 8) % len(symbols)]
    d.text((1037, 117), symbol, font=font(26, True), fill=c["purple"])
    path = ((1011, 153), (1040, 171), (1070, 171), (1102, 153))
    for j in range(3):
        t = (phase / 16 + j / 3) % 1
        x, y = cubic(*path, t)
        r = 2 if j else 3
        d.ellipse((x-r, y-r, x+r, y+r), fill=c["cyan"])
    for i, (label, value) in enumerate(ROWS):
        y = 188 + i * 29
        d.text((488, y-10), label, font=font(14), fill=c["muted"])
        for x in range(650, 806, 7):
            d.ellipse((x, y-3, x+1.5, y-1.5), fill=c["leader"])
        d.text((826, y-11), value, font=font(15, True), fill=c["cyan"] if label.startswith("Grid.") else c["text"])

    d.line((472, 548, 1138, 548), fill=c["border"], width=1)
    d.text((488, 558), "BUILDING | LEARNING | SHIPPING", font=font(11), fill=c["muted"])
    d.text((1027, 558), "SYSTEM ONLINE", font=font(11), fill=c["green"])
    return canvas


def make_frames(theme_name):
    portrait_data = portrait_layers()
    count = len(portrait_data[2])
    total = 60
    reveals = []
    durations = []
    for i in range(12):
        reveals.append(round(count * (i + 1) / 12))
        durations.append(100)
    for _ in range(36):
        reveals.append(count)
        durations.append(100)
    for i in range(6):
        reveals.append(round(count * (5 - i) / 6))
        durations.append(80)
    for _ in range(total - len(reveals)):
        reveals.append(0)
        durations.append(80)
    return [render(theme_name, visible, index, portrait_data) for index, visible in enumerate(reveals)], durations


def save_gif(theme_name):
    frames, durations = make_frames(theme_name)
    # One shared palette prevents color flicker across animation frames.
    palette = frames[11].quantize(colors=256, method=Image.Quantize.MEDIANCUT)
    indexed = [frame.quantize(palette=palette) for frame in frames]
    indexed[0].save(ROOT / f"{theme_name}.gif", save_all=True, append_images=indexed[1:],
                     duration=durations, loop=0, disposal=2, optimize=True)


if __name__ == "__main__":
    for theme in THEMES:
        save_gif(theme)
