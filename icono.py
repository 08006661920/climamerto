"""Ícono: el sol con cara de Genio y una nube de tormenta adelante."""

import io
import math

from PIL import Image, ImageDraw

from genio import NEGRO

SOL, BORDE, NUBE, LUZ = "#ffcc33", "#e8912a", "#4b3a78", "#7d66b8"


def dibujar():
    img = Image.new("RGBA", (48, 48))
    d = ImageDraw.Draw(img)
    cx, cy = 26, 20
    for g in range(-150, 91, 30):  # rayos, salvo del lado de la cara
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        d.line(
            (cx + 17 * c, cy + 17 * s, cx + 21 * c, cy + 21 * s), fill=BORDE, width=3
        )
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=SOL, outline=NEGRO)
    # Nariz, y la boca abierta como un tajo transparente en el disco.
    d.polygon([(13, 16), (12, 19), (7, 22), (7, 25), (14, 25), (18, 20)], fill=SOL)
    d.line([(13, 15), (12, 19), (7, 22), (7, 25), (13, 25), (11, 28)], fill=NEGRO)
    d.polygon([(5, 27), (25, 26), (26, 29), (13, 40), (5, 40)], fill=(0, 0, 0, 0))
    d.polygon([(26, 29), (14, 34), (15, 39), (24, 40), (34, 32)], fill=SOL)
    d.line([(14, 34), (15, 39), (24, 40)], fill=NEGRO)
    d.polygon([(25, 28), (13, 33), (14, 35), (25, 31)], fill="#ffffff", outline=NEGRO)
    d.polygon([(11, 27), (26, 25), (26, 27), (11, 30)], fill="#ffffff", outline=NEGRO)
    for x in (15, 19, 23):
        d.line((x, 27, x, 28), fill=NEGRO)
    d.line([(26, 27), (26, 29)], fill=NEGRO)
    d.ellipse((13, 11, 22, 19), fill="#ffffff", outline=NEGRO)
    d.rectangle((13, 13, 16, 17), fill="#3a8fe0")
    # Nube oscura con rayo.
    bolas = ((21, 34, 31, 43), (27, 29, 38, 42), (35, 32, 46, 43))
    for x0, y0, x1, y1 in bolas:
        d.ellipse((x0 - 1, y0 - 1, x1 + 1, y1 + 1), fill=NEGRO)
    for b in bolas:
        d.ellipse(b, fill=NUBE)
    d.rectangle((26, 38, 41, 42), fill=NUBE)
    d.line((26, 43, 41, 43), fill=NEGRO)
    for x0, y0, x1, _ in bolas:
        d.arc((x0 + 2, y0 + 1, x1 - 2, y0 + 9), 200, 300, fill=LUZ, width=2)
    d.polygon(
        [(34, 36), (29, 42), (33, 42), (30, 47), (39, 40), (35, 40), (38, 36)],
        fill=SOL,
        outline=NEGRO,
    )
    return img.resize((192, 192), Image.Resampling.NEAREST)


def png():
    salida = io.BytesIO()
    dibujar().save(salida, "PNG")
    return salida.getvalue()
