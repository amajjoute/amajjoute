from pathlib import Path
from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/portrait/source.png"
OUT = ROOT / "assets/generated"
# A centered head-and-shoulders crop; kept as source-pixel coordinates for reproducibility.
CROP = (127, 0, 1185, 1199)  # x0, y0, x1, y1 (1058 x 1199; target ratio 300:340)
GRID = (300, 340)
SCALE = 3
PALETTE = ((10, 16, 31), (38, 53, 80), (124, 58, 237), (226, 232, 240))
LEVELS = (0, 85, 170, 255)


def process():
    OUT.mkdir(parents=True, exist_ok=True)
    with Image.open(SOURCE) as original:
        original = original.convert("RGB")
        crop = original.crop(CROP)
        grid = crop.resize(GRID, Image.Resampling.LANCZOS)
        gray_source = ImageOps.grayscale(grid)
        gray = ImageOps.autocontrast(gray_source, cutoff=1)
        gray = ImageEnhance.Contrast(gray).enhance(1.3)
        # Protect facial midtones from collapsing into the brightest palette tone.
        gray = gray.point([round(255 * (v / 255) ** 1.45) for v in range(256)])
        gray = gray.filter(ImageFilter.UnsharpMask(radius=1.0, percent=120, threshold=3))

        # Four-level serpentine Floyd?Steinberg. Near-black source-background cells
        # are fixed to the base tone; error never diffuses across those boundaries.
        # Estimate the backdrop from the crop corners. Strong subject pixels seed
        # the mask; nearby dark pixels are admitted only when they have local
        # texture. This restores dark curls without admitting smooth black backdrop.
        corner = max(2, min(GRID) // 20)
        samples = []
        for ox, oy in ((0, 0), (GRID[0]-corner, 0), (0, GRID[1]-corner),
                       (GRID[0]-corner, GRID[1]-corner)):
            samples.extend(grid.crop((ox, oy, ox+corner, oy+corner)).get_flattened_data())
        bg = tuple(sorted(channel)[len(channel)//2] for channel in zip(*samples))
        channels = grid.split()
        background = [Image.new("L", GRID, value) for value in bg]
        distance = ImageChops.lighter(
            ImageChops.lighter(ImageChops.difference(channels[0], background[0]),
                               ImageChops.difference(channels[1], background[1])),
            ImageChops.difference(channels[2], background[2]))
        strong = distance.point(lambda value: 255 if value >= 15 else 0)
        local_range = ImageChops.subtract(
            gray_source.filter(ImageFilter.MaxFilter(5)),
            gray_source.filter(ImageFilter.MinFilter(5)))
        distance_px, texture_px = distance.load(), local_range.load()
        # Seed from confident foreground, then grow through dark pixels only if
        # local texture supports them. Connectivity rejects isolated background
        # noise while allowing dark curls deeper than a fixed dilation radius.
        candidate = [[distance_px[x, y] >= 15 or
                      (distance_px[x, y] >= 4 and texture_px[x, y] >= 5)
                      for x in range(GRID[0])] for y in range(GRID[1])]
        subject = [[distance_px[x, y] >= 15 for x in range(GRID[0])] for y in range(GRID[1])]
        pending = [(x, y) for y in range(GRID[1]) for x in range(GRID[0]) if subject[y][x]]
        cursor = 0
        while cursor < len(pending):
            x, y = pending[cursor]
            cursor += 1
            for ny in range(max(0, y-1), min(GRID[1], y+2)):
                for nx in range(max(0, x-1), min(GRID[0], x+2)):
                    if candidate[ny][nx] and not subject[ny][nx]:
                        subject[ny][nx] = True
                        pending.append((nx, ny))
        px = [[float(gray.getpixel((x, y))) for x in range(GRID[0])] for y in range(GRID[1])]
        # Connected, textured near-black pixels in the upper head area are the
        # curls, whose luminance otherwise quantizes to the backdrop tone. Lift
        # only those pixels to the first visible tone boundary; smooth black stays black.
        for y in range(min(80, GRID[1])):
            for x in range(GRID[0]):
                if (subject[y][x] and distance_px[x, y] >= 4 and texture_px[x, y] >= 9
                        and px[y][x] < 43):
                    px[y][x] = min(115, 44 + (texture_px[x, y] - 9) * 3)
        for y in range(GRID[1]):
            forward = (y % 2 == 0)
            xs = range(GRID[0]) if forward else range(GRID[0] - 1, -1, -1)
            direction = 1 if forward else -1
            for x in xs:
                if not subject[y][x]:
                    px[y][x] = 0.0
                    continue
                old = max(0.0, min(255.0, px[y][x]))
                q = min(LEVELS, key=lambda v: abs(v - old))
                px[y][x] = q
                err = old - q
                neighbors = ((x + direction, y, 7/16),
                             (x - direction, y + 1, 3/16),
                             (x, y + 1, 5/16),
                             (x + direction, y + 1, 1/16))
                for nx, ny, weight in neighbors:
                    if 0 <= nx < GRID[0] and ny < GRID[1] and subject[ny][nx]:
                        px[ny][nx] += err * weight

        out = Image.new("RGB", GRID, PALETTE[0])
        out_px = out.load()
        for y in range(GRID[1]):
            for x in range(GRID[0]):
                if subject[y][x]:
                    idx = min(range(4), key=lambda i: abs(LEVELS[i] - px[y][x]))
                    out_px[x, y] = PALETTE[idx]
        crisp = out.resize((GRID[0]*SCALE, GRID[1]*SCALE), Image.Resampling.NEAREST)
        crisp.save(OUT / "portrait-preview.png", optimize=True)

        # Side-by-side review board: original crop and the exact dither output.
        board = Image.new("RGB", (GRID[0]*SCALE*2 + 72, GRID[1]*SCALE + 108), (10, 16, 31))
        draw = ImageDraw.Draw(board)
        try:
            font = ImageFont.truetype("consola.ttf", 16)
        except OSError:
            font = ImageFont.load_default()
        draw.text((24, 20), "SOURCE CROP", fill=(148, 163, 184), font=font)
        draw.text((GRID[0]*SCALE + 48, 20), "4-TONE / SERPENTINE FS", fill=(34, 211, 238), font=font)
        source_view = crop.resize((GRID[0]*SCALE, GRID[1]*SCALE), Image.Resampling.LANCZOS)
        board.paste(source_view, (24, 60))
        board.paste(crisp, (GRID[0]*SCALE + 48, 60))
        board.save(OUT / "portrait-comparison.png", optimize=True)

    print(f"Crop: {CROP}; source dimensions: {original.size}; grid: {GRID}")
    print(f"Preview: {OUT / 'portrait-preview.png'}")
    print(f"Comparison: {OUT / 'portrait-comparison.png'}")

if __name__ == "__main__":
    process()

