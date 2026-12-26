"""Genera los GIF de demo (docs/demo.gif en español y docs/demo.pt.gif en portugués).

Corre el CLI de verdad sobre examples/ y dibuja la salida cuadro por cuadro,
así cada GIF siempre coincide con lo que hace la versión actual.

Uso (Pillow solo hace falta para este script, no es dependencia del paquete):
    uv run --with pillow python scripts/make_demo_gif.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Humanizador IA"

# Textos de cada versión del GIF.
SCENES = {
    "es": {
        "out": ROOT / "docs" / "demo.gif",
        "before": "examples/antes.md",
        "after": "examples/despues.md",
        "step1": ["# 1. Puntúa un texto que suena a IA"],
        "step2": ["# 2. La versión reescrita, a mano o con la skill de Claude Code"],
        "step3": ["# 3. Antes y después"],
    },
    "pt": {
        "out": ROOT / "docs" / "demo.pt.gif",
        "before": "examples/antes.pt.md",
        "after": "examples/depois.pt.md",
        "step1": ["# 1. Pontua um texto que soa como IA"],
        "step2": ["# 2. A versão reescrita, à mão ou com a skill do Claude Code"],
        "step3": ["# 3. Antes e depois"],
    },
}

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/Library/Fonts/Menlo.ttc",
    "C:/Windows/Fonts/consola.ttf",
]
FALLBACK_PATHS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
FONT_SIZE = 15
COLS, ROWS = 120, 22
PAD = 18

BG = (30, 30, 46)
FG = (205, 214, 244)
DIM = (127, 132, 156)
GREEN = (166, 227, 161)
YELLOW = (249, 226, 175)
RED = (243, 139, 168)
BLUE = (137, 180, 250)
MAUVE = (203, 166, 247)


def load_font(paths: list[str]) -> ImageFont.FreeTypeFont:
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, FONT_SIZE)
    sys.exit(f"No encontré una fuente monoespaciada en {paths}")


FONT = load_font(FONT_PATHS)
FALLBACK = load_font(FALLBACK_PATHS + FONT_PATHS)
CW = round(FONT.getlength("M"))
LH = FONT_SIZE + 6
W, H = COLS * CW + 2 * PAD, ROWS * LH + 2 * PAD + 28


def run(*args: str) -> list[str]:
    cmd = [sys.executable, "-m", "humanizador_ia", *args]
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False).stdout
    return out.rstrip("\n").splitlines()


def colorize(line: str) -> list[tuple[str, tuple[int, int, int]]]:
    """Parte una línea de salida en tramos con color."""
    if line.startswith("$ "):
        return [("$ ", GREEN), (line[2:], FG)]
    m = re.match(r"^(\S+?:\d+:\d+: )\[(fuerte|forte|media|média|leve)\] (\S+: )(.*)$", line)
    if m:
        color = {"fuerte": RED, "forte": RED, "media": YELLOW, "média": YELLOW, "leve": BLUE}[m.group(2)]
        return [(m.group(1), DIM), (f"[{m.group(2)}] ", color), (m.group(3), MAUVE), (m.group(4), FG)]
    if "por 1000 palabras" in line or "por 1000 palavras" in line:
        color = GREEN if ("suena humano" in line or "soa humano" in line) else RED
        return [(line, color)]
    if line.startswith(("cambio", "mudança", "  queda", "  resta")):
        return [(line, GREEN)]
    if line.startswith("#"):
        return [(line, DIM)]
    return [(line, FG)]


def frame(lines: list[str], cursor: bool = False) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # Barra de ventana
    for i, c in enumerate([(243, 139, 168), (249, 226, 175), (166, 227, 161)]):
        d.ellipse((PAD + i * 20, 10, PAD + i * 20 + 12, 22), fill=c)
    d.text((W // 2, 16), TITLE, font=FONT, fill=DIM, anchor="mm")
    y0 = PAD + 28
    visible = lines[-ROWS:]
    for row, line in enumerate(visible):
        x = PAD
        y = y0 + row * LH
        for text, color in colorize(line[:COLS]):
            for ch in text:
                if ch == "\u2705":
                    # Las fuentes del sistema no traen el emoji: se dibuja como casilla verde.
                    d.rounded_rectangle((x, y + 2, x + CW, y + LH - 4), radius=2, fill=(64, 160, 43))
                    d.text((x + 1, y), "\u2713", font=FONT, fill=(255, 255, 255))
                else:
                    font = FONT if ord(ch) < 0x2190 else FALLBACK
                    d.text((x, y), ch, font=font, fill=color)
                x += CW
        if cursor and row == len(visible) - 1:
            d.rectangle((x, y + 2, x + CW - 2, y + LH - 2), fill=FG)
    return img


def build(scene: dict) -> tuple[list[Image.Image], list[int]]:
    frames: list[Image.Image] = []
    durations: list[int] = []

    def add(lines: list[str], ms: int, cursor: bool = False) -> None:
        frames.append(frame(lines, cursor))
        durations.append(ms)

    def type_cmd(screen: list[str], cmd: str) -> list[str]:
        for i in range(0, len(cmd) + 1, 3):
            add([*screen, "$ " + cmd[:i]], 45, cursor=True)
        add([*screen, "$ " + cmd], 350)
        return [*screen, "$ " + cmd]

    def show_output(screen: list[str], output: list[str], hold: int) -> list[str]:
        for line in output:
            screen = [*screen, line]
            add(screen, 70)
        add([*screen, "$ "], hold, cursor=True)
        return screen

    before, after = scene["before"], scene["after"]
    intro = scene["step1"]
    add([*intro, "$ "], 1200, cursor=True)
    s = type_cmd(intro, f"humanizador-ia check {before} -q")
    show_output(s, run("check", before, "-q"), 3200)

    intro = scene["step2"]
    add([*intro, "$ "], 900, cursor=True)
    s = type_cmd(intro, f"cat {after}")
    text = (ROOT / after).read_text(encoding="utf-8").rstrip("\n").splitlines()
    show_output(s, text, 2600)

    intro = scene["step3"]
    add([*intro, "$ "], 900, cursor=True)
    s = type_cmd(intro, f"humanizador-ia compare {before} {after}")
    show_output(s, run("compare", before, after), 4500)
    return frames, durations


def save(scene: dict) -> None:
    frames, durations = build(scene)
    out = scene["out"]
    # Paleta común sacada de varios cuadros para que ningún color se pierda.
    sample = Image.new("RGB", (W, H * 3))
    for i, f in enumerate((frames[0], frames[len(frames) // 3], frames[-1])):
        sample.paste(f, (0, H * i))
    palette = sample.quantize(colors=48, method=Image.Quantize.MEDIANCUT)
    quantized = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    out.parent.mkdir(parents=True, exist_ok=True)
    quantized[0].save(
        out, save_all=True, append_images=quantized[1:], duration=durations, loop=0, optimize=True, disposal=1
    )
    print(
        f"{out.relative_to(ROOT)}: {len(frames)} cuadros, "
        f"{sum(durations) / 1000:.1f} s, {out.stat().st_size // 1024} KB"
    )


def main() -> None:
    for scene in SCENES.values():
        save(scene)


if __name__ == "__main__":
    main()
