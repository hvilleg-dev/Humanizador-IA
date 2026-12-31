"""Genera el diagrama y las capturas del README en español y en portugués.

- docs/diagrama(.pt).svg: cómo funciona, con el número real de patrones del catálogo.
- docs/captura-hallazgos(.pt).png: salida real de `humanizador-ia check` sobre examples/.
- docs/captura-antes-despues(.pt).png: el texto de ejemplo antes y después, con los
  tics que marca el linter resaltados y el puntaje real de cada versión.

Corre el CLI de verdad, así las capturas siempre coinciden con la versión actual.

Uso (Pillow solo hace falta para este script, no es dependencia del paquete):
    uv run --with pillow python scripts/make_readme_images.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_demo_gif as demo

ROOT = demo.ROOT
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PANEL = (36, 36, 54)
HL_STRONG = (110, 40, 62)
HL_MEDIUM = (96, 80, 40)
HL_LIGHT = (40, 62, 104)

SCENES = {
    "es": {
        "suffix": "",
        "before": "examples/antes.md",
        "after": "examples/despues.md",
        "why": "    por qué:",
        "better": "    mejor:",
        "title_check": "humanizador-ia check examples/antes.md",
        "before_label": "Antes",
        "after_label": "Después",
        "footer": "Resaltado: lo que marca el linter (rojo fuerte, amarillo media, azul leve)",
        "more": "    … {n} hallazgos más",
        "score": "puntaje {score:.0f} · {band} · {hits} hallazgos",
    },
    "pt": {
        "suffix": ".pt",
        "before": "examples/antes.pt.md",
        "after": "examples/depois.pt.md",
        "why": "    por quê:",
        "better": "    melhor:",
        "title_check": "humanizador-ia check examples/antes.pt.md",
        "before_label": "Antes",
        "after_label": "Depois",
        "footer": "Destacado: o que o linter marca (vermelho forte, amarelo média, azul leve)",
        "more": "    … mais {n} ocorrências",
        "score": "pontuação {score:.0f} · {band} · {hits} ocorrências",
    },
}


DIAGRAM = {
    "es": {
        "title": "Cómo funciona Humanizador IA",
        "steps": [
            ("Tu texto", "De ChatGPT, Gemini,", "Claude u otra IA"),
            ("Detecta el idioma", "es, es-PE, es-MX,", "es-CO, es-AR, pt-BR"),
            ("Busca los tics", "{lo} a {hi} patrones", "por variante"),
            ("Hallazgos y puntaje", "por qué suena a IA", "y cómo decirlo mejor"),
            ("Reescribes", "a mano o con la skill", "de Claude Code"),
        ],
        "loop": "Mides otra vez con compare hasta que suene humano",
        "footer": "El linter corre 100 % en tu computadora: sin red y sin telemetría.",
    },
    "pt": {
        "title": "Como o Humanizador IA funciona",
        "steps": [
            ("Seu texto", "Do ChatGPT, Gemini,", "Claude ou outra IA"),
            ("Detecta o idioma", "es, es-PE, es-MX,", "es-CO, es-AR, pt-BR"),
            ("Procura os tiques", "{lo} a {hi} padrões", "por variante"),
            ("Ocorrências e nota", "por que soa como IA", "e como dizer melhor"),
            ("Você reescreve", "à mão ou com a skill", "do Claude Code"),
        ],
        "loop": "Mede de novo com compare até soar humano",
        "footer": "O linter roda 100 % no seu computador: sem rede e sem telemetria.",
    },
}
COLORS = ["#64748b", "#2563eb", "#d97706", "#dc2626", "#16a34a"]


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def diagram(lang: str, suffix: str) -> Path:
    counts = [int(line.split("\t")[1].split()[0]) for line in run("langs").splitlines() if "\t" in line]
    spec = DIAGRAM[lang]
    w, h, m, bw, gap, top, bh = 1280, 400, 40, 208, 40, 92, 150
    font = 'font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif"'
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {font}>',
        f"<title>{esc(spec['title'])}</title>",
        '<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker></defs>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="#f8fafc" stroke="#cbd5e1" '
        'stroke-width="2"/>',
        f'<text x="{w // 2}" y="52" text-anchor="middle" font-size="26" font-weight="700" fill="#0f172a">'
        f"{esc(spec['title'])}</text>",
    ]
    for i, (head, l1, l2) in enumerate(spec["steps"]):
        x = m + i * (bw + gap)
        cx = x + bw // 2
        l1 = l1.format(lo=min(counts), hi=max(counts))
        out += [
            f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" rx="12" fill="#ffffff" stroke="{COLORS[i]}" '
            'stroke-width="2"/>',
            f'<rect x="{x}" y="{top}" width="{bw}" height="8" rx="4" fill="{COLORS[i]}"/>',
            f'<circle cx="{cx}" cy="{top + 38}" r="16" fill="{COLORS[i]}"/>',
            f'<text x="{cx}" y="{top + 44}" text-anchor="middle" font-size="17" font-weight="700" fill="#ffffff">'
            f"{i + 1}</text>",
            f'<text x="{cx}" y="{top + 84}" text-anchor="middle" font-size="18" font-weight="700" fill="#0f172a">'
            f"{esc(head)}</text>",
            f'<text x="{cx}" y="{top + 110}" text-anchor="middle" font-size="14" fill="#475569">{esc(l1)}</text>',
            f'<text x="{cx}" y="{top + 130}" text-anchor="middle" font-size="14" fill="#475569">{esc(l2)}</text>',
        ]
        if i < len(spec["steps"]) - 1:
            y = top + bh // 2
            out.append(
                f'<line x1="{x + bw + 4}" y1="{y}" x2="{x + bw + gap - 4}" y2="{y}" stroke="#475569" '
                'stroke-width="2.5" marker-end="url(#f)"/>'
            )
    x5 = m + 4 * (bw + gap) + bw // 2
    x3 = m + 2 * (bw + gap) + bw // 2
    yb = top + bh
    out += [
        f'<path d="M{x5},{yb + 4} V{yb + 44} H{x3} V{yb + 8}" fill="none" stroke="#16a34a" stroke-width="2.5" '
        'stroke-dasharray="7 5" marker-end="url(#f)"/>',
        f'<text x="{(x3 + x5) // 2}" y="{yb + 68}" text-anchor="middle" font-size="15" fill="#166534">'
        f"{esc(spec['loop'])}</text>",
        f'<text x="{w // 2}" y="{h - 22}" text-anchor="middle" font-size="14" fill="#64748b">'
        f"{esc(spec['footer'])}</text>",
        "</svg>",
    ]
    path = ROOT / "docs" / f"diagrama{suffix}.svg"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    if Path(path).exists():
        return ImageFont.truetype(path, size)
    return demo.FALLBACK


def run(*args: str) -> str:
    cmd = [sys.executable, "-m", "humanizador_ia", *args]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False).stdout


def window(draw: ImageDraw.ImageDraw, width: int, title: str, title_font: ImageFont.FreeTypeFont) -> None:
    for i, c in enumerate([demo.RED, demo.YELLOW, demo.GREEN]):
        draw.ellipse((demo.PAD + i * 20, 10, demo.PAD + i * 20 + 12, 22), fill=c)
    draw.text((width // 2, 16), title, font=title_font, fill=demo.DIM, anchor="mm")


def check_capture(scene: dict[str, str]) -> Path:
    """Captura de la terminal con los primeros hallazgos explicados."""
    out = run("check", scene["before"]).rstrip("\n").splitlines()
    shown = 4  # hallazgos completos que se muestran
    lines = [f"$ {scene['title_check']}"]
    count = 0
    for line in out[:-1]:
        if not line.startswith(" "):
            count += 1
        if count > shown:
            break
        lines.append(line)
    total = sum(1 for line in out[:-1] if not line.startswith(" "))
    lines.append(scene["more"].format(n=total - shown))
    lines.append(out[-1])

    cols = 104
    width = cols * demo.CW + 2 * demo.PAD
    height = len(lines) * demo.LH + 2 * demo.PAD + 28
    img = Image.new("RGB", (width, height), demo.BG)
    d = ImageDraw.Draw(img)
    window(d, width, demo.TITLE, demo.FONT)
    for row, line in enumerate(lines):
        y = demo.PAD + 28 + row * demo.LH
        x = demo.PAD
        if line.startswith(scene["why"]):
            spans = [(line, demo.DIM)]
        elif line.startswith(scene["better"]):
            spans = [(line, demo.GREEN)]
        elif line.startswith("    …"):
            spans = [(line, demo.DIM)]
        else:
            spans = demo.colorize(line[:cols])
        for text, color in spans:
            for ch in text:
                f = demo.FONT if ord(ch) < 0x2190 else demo.FALLBACK
                d.text((x, y), ch, font=f, fill=color)
                x += demo.CW
    path = ROOT / "docs" / f"captura-hallazgos{scene['suffix']}.png"
    img.save(path, optimize=True)
    return path


def segments(text: str, findings: list[dict[str, object]]) -> list[list[tuple[str, int]]]:
    """Parte cada línea en tramos (texto, severidad); severidad 0 = sin marca."""
    lines = text.rstrip("\n").split("\n")
    marks: dict[int, list[tuple[int, int, int]]] = {}
    for f in findings:
        line = int(str(f["line"]))
        col = int(str(f["column"])) - 1
        marks.setdefault(line, []).append((col, col + len(str(f["text"])), int(str(f["severity"]))))
    result = []
    for n, line in enumerate(lines, start=1):
        sev = [0] * len(line)
        for start, end, s in marks.get(n, []):
            for i in range(start, min(end, len(line))):
                sev[i] = max(sev[i], s)
        spans: list[tuple[str, int]] = []
        for ch, s in zip(line, sev, strict=True):
            if spans and spans[-1][1] == s:
                spans[-1] = (spans[-1][0] + ch, s)
            else:
                spans.append((ch, s))
        result.append(spans)
    return result


def wrap(spans: list[tuple[str, int]], f: ImageFont.FreeTypeFont, max_w: int) -> list[list[tuple[str, int]]]:
    """Ajusta una línea con tramos al ancho dado, cortando por espacios."""
    words: list[list[tuple[str, int]]] = [[]]
    for text, s in spans:
        for i, part in enumerate(text.split(" ")):
            if i > 0:
                words.append([])
            if part:
                words[-1].append((part, s))
            # El espacio hereda la marca si está dentro de un tramo marcado.
            if i < len(text.split(" ")) - 1:
                words[-1].append((" ", s))
    rows: list[list[tuple[str, int]]] = [[]]
    width = 0.0
    for word in words:
        w = sum(f.getlength(t) for t, _ in word)
        if rows[-1] and width + w > max_w:
            rows.append([])
            width = 0.0
        rows[-1].extend(word)
        width += w
    return rows


def before_after(scene: dict[str, str]) -> Path:
    report = json.loads(run("check", scene["before"], "--format", "json"))[0]
    after = json.loads(run("check", scene["after"], "--format", "json"))[0]
    texts = [(ROOT / scene["before"]).read_text(encoding="utf-8"), (ROOT / scene["after"]).read_text(encoding="utf-8")]
    body = font(SANS, 17)
    bold = font(SANS_BOLD, 20)
    small = font(SANS, 15)
    width, pad, gap = 1400, 28, 24
    col_w = (width - 2 * pad - gap) // 2
    inner = col_w - 2 * 20
    line_h = 26
    panels = []
    for text, rep in ((texts[0], report), (texts[1], after)):
        rows = []
        for spans in segments(text, rep["findings"]):
            rows.extend(wrap(spans, body, inner) if spans else [[]])
        panels.append((rows, rep))
    body_h = max(len(rows) for rows, _ in panels) * line_h
    height = 40 + 70 + body_h + 40 + 44
    img = Image.new("RGB", (width, height), demo.BG)
    d = ImageDraw.Draw(img)
    window(d, width, demo.TITLE, demo.FONT)
    hl = {3: HL_STRONG, 2: HL_MEDIUM, 1: HL_LIGHT}
    for i, (rows, rep) in enumerate(panels):
        x0 = pad + i * (col_w + gap)
        y0 = 40
        d.rounded_rectangle((x0, y0, x0 + col_w, y0 + 70 + body_h + 30), radius=12, fill=PANEL)
        label = scene["before_label"] if i == 0 else scene["after_label"]
        color = demo.GREEN if rep["hits"] == 0 else demo.RED
        d.text((x0 + 20, y0 + 16), label, font=bold, fill=demo.FG)
        score = scene["score"].format(score=rep["score_per_1000"], band=rep["band"], hits=rep["hits"])
        d.text((x0 + col_w - 20, y0 + 20), score, font=small, fill=color, anchor="ra")
        y = y0 + 64
        for row in rows:
            x = x0 + 20
            for t, s in row:
                pieces = t.split("\u2705")
                for k, piece in enumerate(pieces):
                    if piece:
                        w = body.getlength(piece)
                        if s:
                            d.rectangle((x, y - 2, x + w, y + line_h - 6), fill=hl[s])
                        d.text((x, y), piece, font=body, fill=demo.FG)
                        x += w
                    if k < len(pieces) - 1:
                        # Las fuentes del sistema no traen el emoji: se dibuja como casilla verde.
                        box = (x, y + 1, x + 17, y + 18)
                        if s:
                            d.rectangle((x - 2, y - 2, x + 19, y + line_h - 6), fill=hl[s])
                        d.rounded_rectangle(box, radius=3, fill=(64, 160, 43))
                        d.text((x + 3, y), "\u2713", font=body, fill=(255, 255, 255))
                        x += 21
            y += line_h
    d.text((pad, height - 34), scene["footer"], font=small, fill=demo.DIM)
    path = ROOT / "docs" / f"captura-antes-despues{scene['suffix']}.png"
    img.save(path, optimize=True)
    return path


def main() -> None:
    for lang, scene in SCENES.items():
        for path in (diagram(lang, scene["suffix"]), check_capture(scene), before_after(scene)):
            print(f"{path.relative_to(ROOT)}: {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
