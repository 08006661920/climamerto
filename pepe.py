"""Pepe Argento en pixel art, a los gritos bajo la lluvia."""

from PIL import Image, ImageDraw

NEGRO, PIEL, SOMBRA, PELO = "#0b0b12", "#f0bd92", "#d6966c", "#3b2417"
CELESTE, BLANCO, ROJO = "#7cc4f0", "#ffffff", "#c22335"


def retrato(ancho, alto, u):
    an, al = ancho // u, alto // u
    img = Image.new("RGBA", (an, al))
    d = ImageDraw.Draw(img)
    for x, y in (
        (3, 4),
        (9, 14),
        (2, 22),
        (42, 6),
        (37, 15),
        (44, 24),
        (7, 30),
        (39, 32),
    ):
        d.line((x + 1, y, x, y + 3), fill="#3aa7ff", width=2)
    # Camiseta de Racing y cuello.
    d.polygon(
        [(6, al), (9, 41), (17, 38), (30, 38), (38, 41), (41, al)],
        fill=BLANCO,
        outline=NEGRO,
    )
    for x in (11, 19, 27, 35):
        d.rectangle((x, 42 if x in (11, 35) else 40, x + 3, al), fill=CELESTE)
    d.rectangle((18, 35, 29, 40), fill=SOMBRA)
    d.line([(17, 38), (23, 43), (30, 38)], fill=NEGRO)
    # Orejas, cabeza y pelo corto con entradas.
    for x in (9, 34):
        d.ellipse((x, 17, x + 4, 24), fill=PIEL, outline=NEGRO)
    d.rounded_rectangle((11, 4, 36, 38), radius=9, fill=PIEL, outline=NEGRO)
    d.polygon(
        [
            (11, 17),
            (11, 9),
            (15, 4),
            (21, 2),
            (28, 2),
            (33, 4),
            (36, 9),
            (36, 17),
            (34, 15),
            (33, 9),
            (29, 10),
            (26, 7),
            (21, 7),
            (18, 10),
            (14, 9),
            (13, 15),
        ],
        fill=PELO,
        outline=NEGRO,
    )
    # Cejas en alto, ojos desorbitados.
    d.line([(14, 14), (17, 12), (21, 13)], fill=PELO, width=2)
    d.line([(26, 13), (30, 12), (33, 14)], fill=PELO, width=2)
    for x in (15, 26):
        d.ellipse((x, 15, x + 6, 21), fill=BLANCO, outline=NEGRO)
        d.rectangle((x + 3, 17, x + 4, 19), fill=NEGRO)
        d.line((x + 1, 23, x + 5, 23), fill=SOMBRA)
    # Nariz, bigote y grito.
    d.polygon([(23, 18), (21, 24), (22, 25), (26, 25), (27, 24), (24, 18)], fill=SOMBRA)
    d.polygon(
        [(23, 25), (17, 27), (15, 30), (32, 30), (30, 27), (25, 25)],
        fill=PELO,
        outline=NEGRO,
    )
    d.rounded_rectangle((18, 30, 29, 36), radius=2, fill=ROJO, outline=NEGRO)
    d.rectangle((19, 31, 28, 32), fill=BLANCO)

    grande = Image.new("RGBA", (ancho, alto))
    grande.paste(img.resize((an * u, al * u), Image.Resampling.NEAREST))
    return grande
