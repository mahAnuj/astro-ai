"""Generate Bhagya's PWA icon set from the Kundli-diamond logo design.

Run from repo root:
    uv run --with pillow python scripts/generate_icons.py

Outputs to src/astro_ai/static/icons/:
    icon-192.png            — Android Chrome PWA install icon
    icon-512.png            — high-res splash + install
    icon-maskable-512.png   — Android adaptive icon (content inside safe zone)
    favicon-32.png          — crisp browser-tab favicon
    apple-touch-icon.png    — iOS home-screen icon (180x180 is Apple's canonical size)

Design: an empty North Indian kundli (square, diagonals, and the diamond
through the edge midpoints: the 12 houses) with a turmeric Sun at its centre,
on bhagya-night. The header draws the same mark in indigo on white.

Re-run any time the brand palette or shape changes.
"""
from pathlib import Path

from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT = REPO_ROOT / "src" / "astro_ai" / "static" / "icons"
OUT.mkdir(parents=True, exist_ok=True)

# Palette — the `bhagya` tokens (tailwind.config.js, 2026-12-29), the same
# three generate_og_card.py uses. BG matches manifest.webmanifest theme_color.
BG = (14, 20, 64)         # #0E1440 bhagya-night
FG = (255, 255, 255)      # #FFFFFF bhagya-white
ACCENT = (246, 190, 44)   # #F6BE2C bhagya-turmeric (turmeric), the Sun


def draw_kundli(size: int, *, r_ratio: float = 0.33, stroke_ratio: float = 0.032,
                dot_ratio: float = 0.105, bg_alpha: int = 255,
                bg: tuple | None = None, fg: tuple | None = None,
                accent: tuple | None = None) -> Image.Image:
    """Render the kundli mark at `size`x`size`.

    r_ratio:      half the square's side as a fraction of the canvas. Its
                  corners reach r_ratio * 1.41 from the centre, so 0.27 is the
                  most that stays inside Android's adaptive safe zone (0.4).
    stroke_ratio: line width as a fraction of canvas size.
    dot_ratio:    the Sun's radius as a fraction of canvas size.
    bg/fg/accent: optional RGB overrides, default to the module constants (#381).

    Drawn at 4x and scaled down: Pillow does not smooth a slanted line.
    """
    bg = BG if bg is None else bg
    fg = FG if fg is None else fg
    accent = ACCENT if accent is None else accent
    big = size * 4
    img = Image.new("RGBA", (big, big), bg + (bg_alpha,))
    d = ImageDraw.Draw(img)
    c, r = big / 2, big * r_ratio
    stroke = round(big * stroke_ratio)
    line = lambda pts: d.line(pts, fill=fg + (255,), width=stroke, joint="curve")  # noqa: E731
    half = stroke / 2
    d.rectangle([(c - r - half, c - r - half), (c + r + half, c + r + half)], outline=fg + (255,), width=stroke)
    line([(c - r, c - r), (c + r, c + r)])
    line([(c + r, c - r), (c - r, c + r)])
    line([(c, c - r), (c + r, c), (c, c + r), (c - r, c), (c, c - r)])
    # The Sun, inside a ring of the ground colour so the lines stop short of it.
    dot = big * dot_ratio
    for radius, colour in ((dot + stroke * 0.9, bg), (dot, accent)):
        d.ellipse([(c - radius, c - radius), (c + radius, c + radius)], fill=colour + (255,))
    return img.resize((size, size), Image.LANCZOS)


def save(img: Image.Image, name: str) -> None:
    path = OUT / name
    img.save(path, "PNG", optimize=True)
    print(f"  {name:<30s} {path.stat().st_size // 1024:>4d} KB")


def main() -> None:
    print(f"Writing icons to {OUT.relative_to(REPO_ROOT)}/")
    # PWA install icons (normal — vertices corners well inside the canvas).
    save(draw_kundli(192), "icon-192.png")
    save(draw_kundli(512), "icon-512.png")
    # Maskable — vertices shrunk inside the safe-zone circle (radius 0.4*size)
    # so Android's adaptive-icon masking can crop to circle/squircle/etc.
    save(draw_kundli(512, r_ratio=0.27, stroke_ratio=0.028, dot_ratio=0.088),
         "icon-maskable-512.png")
    # Browser-tab favicon — slightly thicker stroke at 32px keeps the lines
    # visible against the night ground.
    save(draw_kundli(32, r_ratio=0.40, stroke_ratio=0.055, dot_ratio=0.15),
         "favicon-32.png")
    # iOS home-screen icon (Apple's canonical size).
    save(draw_kundli(180), "apple-touch-icon.png")
    print("Done.")


if __name__ == "__main__":
    main()
