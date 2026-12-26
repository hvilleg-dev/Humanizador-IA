"""Genera docs/social-preview.png (1280x640), la imagen que GitHub muestra al compartir el repo.

Uso: uv run --with pillow python scripts/make_social_preview.py
Después súbela en GitHub: Settings > General > Social preview.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "social-preview.png"
W, H = 1280, 640

BG = (30, 30, 46)
FG = (205, 214, 244)
DIM = (147, 153, 178)
GREEN = (166, 227, 161)
RED = (243, 139, 168)
CHIP = (69, 71, 90)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x = 80
    d.text((x, 70), "Humanizador IA", font=font(SANS_BOLD, 84), fill=FG)
    d.text((x, 185), "Que tu texto escrito con IA suene humano", font=font(SANS, 36), fill=FG)
    d.text((x, 235), "Que seu texto escrito com IA soe humano", font=font(SANS, 36), fill=DIM)

    # Tarjeta de puntaje
    card = (x, 320, x + 620, 470)
    d.rounded_rectangle(card, radius=18, fill=(24, 24, 37), outline=CHIP, width=2)
    mono = font(MONO, 30)
    d.text((x + 30, 345), "antes  ", font=mono, fill=DIM)
    d.text((x + 170, 345), "175.0", font=mono, fill=RED)
    d.text((x + 30, 400), "después", font=mono, fill=DIM)
    d.text((x + 170, 400), "  0.0", font=mono, fill=GREEN)
    d.text((x + 320, 372), "por 1000 palabras", font=font(SANS, 26), fill=DIM)

    # Variantes
    cx = x
    chip_font = font(MONO, 26)
    for code in ["es-PE", "es-MX", "es-CO", "es-AR", "pt-BR"]:
        w = int(chip_font.getlength(code)) + 32
        d.rounded_rectangle((cx, 500, cx + w, 546), radius=23, fill=CHIP)
        d.text((cx + 16, 508), code, font=chip_font, fill=FG)
        cx += w + 14

    d.text(
        (x, 575),
        "Gratis · Código abierto (MIT) · Linter local + skill de Claude Code",
        font=font(SANS, 26),
        fill=DIM,
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
