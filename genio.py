"""El meme "Genio!" en pixel art, transformado según el clima."""

import random

from PIL import Image, ImageDraw

NEGRO = "#0b0b12"
# Uno por fila de la plancha: pelo, piel, ojo y efecto.
ESTILOS = [
    ("#ffcc33", "#fff1d6", "#3a8fe0", "rayos"),  # sol
    ("#ffffff", "#fff1d6", "#3a8fe0", "gorra"),  # parcial: con visera, por el OAAA
    ("#c9b8f0", "#ffffff", "#3a8fe0", "nube"),
    ("#8fb4f5", "#ffffff", "#e02638", "gotas"),
    ("#ffcc33", "#8a5fc4", "#ffffff", "laser"),  # tormenta
    ("#ffffff", "#a9d8ff", "#1b46d6", "copos"),
    ("#b9bfcc", "#e4e8f2", "#e02638", "bruma"),
    ("#3350c8", "#ffcc33", "#e02638", "estrellas"),  # noche despejada
    ("#8a5fc4", "#ffd966", "#e02638", "nube"),  # noche nublada
]


def _pt(*puntos):
    """Pasa de las medidas del meme original a "píxeles" del dibujo."""
    return [(round(15 + (x - 97) * 0.27), round(4 + (y - 8) * 0.25)) for x, y in puntos]


def _cara(d, pelo, piel, ojo, alto):
    fondo = alto + 2
    # Perfil completo; el hueco de la boca abierta queda afuera del contorno.
    d.polygon(
        _pt(
            (112, 55),
            (117, 66),
            (116, 84),
            (108, 94),
            (99, 100),
            (100, 108),
            (120, 108),
            (114, 120),
            (118, 129),
            (172, 118),
            (178, 126),
            (164, 146),
            (134, 160),
            (138, 168),
            (130, 184),
        )
        + [(24, fondo), (48, fondo), (48, 10)],
        fill=piel,
        outline=NEGRO,
    )
    # Dientes de arriba y de abajo.
    for tira in (
        ((117, 118), (172, 113), (172, 119), (118, 130)),
        ((134, 160), (166, 144), (160, 152), (138, 168)),
    ):
        d.polygon(_pt(*tira), fill="#ffffff", outline=NEGRO)
    for x in (128, 143, 157):
        d.line(_pt((x, 117), (x, 126)), fill=NEGRO)
    d.line(_pt((150, 152), (152, 158)), fill=NEGRO)
    # Ojo saltón y barba de tres días (siempre la misma: semilla fija).
    d.ellipse(_pt((115, 62), (143, 90)), fill="#ffffff", outline=NEGRO)
    d.rectangle(_pt((117, 70), (125, 82)), fill=ojo)
    azar = random.Random(7)
    for _ in range(16):
        d.point((azar.randint(36, 45), azar.randint(33, alto - 3)), fill="#77706e")
    d.line(_pt((196, 100), (188, 115), (188, 135)), fill=NEGRO)
    if pelo:
        d.polygon(
            _pt(
                (97, 48),
                (108, 42),
                (113, 31),
                (124, 22),
                (150, 12),
                (180, 8),
                (220, 14),
                (220, 76),
                (200, 66),
                (180, 56),
                (140, 59),
                (122, 55),
                (104, 61),
                (103, 52),
            ),
            fill=pelo,
            outline=NEGRO,
        )


def perfil(fila, ancho, alto, u):
    pelo, piel, ojo, efecto = ESTILOS[fila]
    an, al = ancho // u, alto // u
    img = Image.new("RGBA", (an, al))
    d = ImageDraw.Draw(img)
    _cara(d, None if efecto in ("gorra", "nube") else pelo, piel, ojo, al)

    if efecto == "rayos":
        for x0, y0, x1, y1 in (
            (14, 10, 9, 7),
            (19, 5, 16, 0),
            (27, 3, 26, 0),
            (36, 2, 37, 0),
            (12, 16, 6, 16),
        ):
            d.line((x0, y0, x1, y1), fill="#e8912a", width=2)
    elif efecto == "gorra":
        d.polygon(
            [(21, 14), (23, 6), (30, 3), (48, 5), (48, 19)], fill=pelo, outline=NEGRO
        )
        d.polygon([(6, 10), (7, 8), (24, 12), (24, 15)], fill=pelo, outline=NEGRO)
        d.line([(30, 9), (32, 11), (41, 8)], fill=NEGRO)
    elif efecto == "nube":
        bolas = ((14, 7, 27, 18), (20, 1, 36, 17), (31, 3, 50, 20))
        for x0, y0, x1, y1 in bolas:
            d.ellipse((x0 - 1, y0 - 1, x1 + 1, y1 + 1), fill=NEGRO)
        for b in bolas:
            d.ellipse(b, fill=pelo)
        for x0, y0, x1, y1 in bolas:
            d.ellipse((x0 + 2, y0 + 1, x1 - 4, y1 - 5), fill="#fff3ea")
    elif efecto == "gotas":
        for x, y in ((3, 6), (10, 13), (4, 22), (12, 28), (2, 33)):
            d.line((x + 1, y, x, y + 3), fill="#3aa7ff", width=2)
    elif efecto == "laser":
        d.rectangle((0, 20, 20, 24), fill="#3aa7ff")
        d.rectangle((0, 21, 20, 23), fill="#ffffff")
        d.polygon(
            [(8, 0), (3, 9), (7, 9), (4, 17), (13, 6), (9, 6), (13, 0)],
            fill="#ffcc33",
            outline=NEGRO,
        )
    elif efecto == "copos":
        for x, y in ((4, 5), (11, 13), (3, 21), (10, 29)):
            d.line((x - 2, y, x + 2, y), fill="#ffffff")
            d.line((x, y - 2, x, y + 2), fill="#ffffff")
    elif efecto == "bruma":
        for x0, x1, y in (
            (0, 30, 8),
            (4, 14, 17),
            (0, 16, 28),
            (22, 46, 34),
            (0, 12, 35),
        ):
            d.line((x0, y, x1, y), fill="#8fb4f5", width=2)
    elif efecto == "estrellas":
        for x, y in ((5, 6), (11, 17), (3, 27), (30, 8), (39, 7)):
            d.line((x - 1, y, x + 1, y), fill="#ffe680")
            d.line((x, y - 1, x, y + 1), fill="#ffe680")

    grande = Image.new("RGBA", (ancho, alto))
    grande.paste(img.resize((an * u, al * u), Image.Resampling.NEAREST))
    return grande
