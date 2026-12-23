"""Vuelve agresivos a los personajes: borra la cara original y dibuja otra encima."""

import io

from PIL import Image

import genio
import pepe

U = 3  # lado de un "píxel" del dibujo original, en píxeles reales
# La app recorta la plancha con esta grilla fija (está en su código).
XS = (0, 180, 350, 515, 680, 850, 1024)
YS = (0, 200, 375, 530, 695, 850, 1005, 1160, 1330, 1536)
X0, X1 = 26, 168  # franja de la primera columna que ocupa el personaje

PALETA = {
    "K": "#0b0b12",
    "W": "#ffffff",
    "R": "#e02638",
    "Y": "#ffcc33",
    "O": "#e8912a",
    "B": "#3aa7ff",
    "G": "#b9bfcc",
    "M": "#7a4a22",
    "m": "#a5682f",
    "V": "#43c45a",
    "P": "#8a4fd0",
    "C": "#f08a7a",
}

MANO = """
.....KKK....
....KYYYK...
....KYYYK...
....KYYYK...
....KYYYK...
.KKKKYYYKKK.
KYYKKYYYKYYK
KYYKKYYYKYYK
KYYYYYYYYYYK
KOYYYYYYYYYK
.KOYYYYYYYK.
..KOOYYYYK..
..KOOOYYYK..
..KKKKKKKK.."""
LENTES = """
KKKKKKKKKKKKKKKKKKK
.KWKWKKKK.KWKWKKKK.
.KKWKWKKK.KKWKWKKK.
..KKKKKK...KKKKKK.."""
FASO = """
......G.
.....G..
......G.
.....G..
KKKKKKK.
WWWWWRRK
KKKKKKK."""
BIRRA = """
.WWWWWW....
WWWWWWWW...
KWWWWWWKKK.
KYYYYYYK.K.
KYWYYWYK.K.
KYWYYWYK.K.
KYWYYWYKKK.
KYYYYYYK...
KOOOOOOK...
KKKKKKKK..."""
SORETE = """
.....KK....
....KmK....
...KmmMK...
..KmmmMMK..
..KMMMMMK..
.KmmmmmMMK.
KmmmmmMMMMK
KKKKKKKKKKK"""
FERNET = """
...KKK...
...KRK...
...KVK...
..KVVVK..
.KVVVVVK.
.KWWWWWK.
.KWRRRWK.
.KWWWWWK.
.KVVVVVK.
.KVVVVVK.
.KKKKKKK."""
VASO = """
KWWWWWWK
KmmWmmmK
KMMMMMMK
KMWMMWMK
KMMMMMMK
KMMMWMMK
.KMMMMK.
.KKKKKK."""
TETRA = """
.KKKKKKK.
KWWWWWWWK
KKKKKKKKK
KPPPPPPPK
KPWPPPWPK
KPWPPPWPK
KPPWPWPPK
KPPPWPPPK
KPPPPPPPK
KWWWWWWWK
KKKKKKKKK"""
PORRO = """
......G...
.....G..G.
......GG..
.....G....
KKKKKKKKK.
WWWWVWWRRK
KWWVWWWRRK
.KKKKKKKK."""
HONGO = """
...KKKKK...
..KRRWRRK..
.KRWRRRRRK.
KRRRRRWWRRK
KRWWRRWWRRK
KKKKKKKKKKK
..KWWWWWK..
..KWWWWWK..
...KKKKK..."""
BERENJENA = """
.......KKK.
.....KKVVK.
....KVVVVK.
...KPPVVVK.
..KPWPPPVK.
.KPWPPPPK..
.KPPPPPPK..
KPPPPPPK...
KPPPPPK....
.KPPPK.....
..KKK......"""
CONCHA = """
....KKKKK....
..KKCWCWCKK..
.KCWCCWCCWCK.
KCWCCCWCCCWCK
KCCWCCWCCWCCK
KCCWCCWCCWCCK
.KCCWCWCWCCK.
..KCCWWWCCK..
...KKCCCKK...
..KCCKCKCCK..
..KKKKKKKKK.."""
MATE = """
........KK
.......KGK
......KGK.
.KKKKKGKK.
KGGVVGVGGK
.KVVVVVVK.
KmMMMMMMMK
KmMMMMMMMK
KmMMMMMMMK
.KmMMMMMK.
..KKKKKK.."""
TORTA = """
..KKKKKK..
.KOYYYYOK.
KOYYYYYYOK
KYYYKKYYYK
KYYYKKYYYK
KOYYYYYYOK
.KOYYYYOK.
..KKKKKK.."""
VENA = """
.R.R.
RR.RR
.....
RR.RR
.R.R."""
CEJA = """
KK....
KKKK..
..KKKK
....KK"""
OJO = """
KKKK
KRRK
KRRK
KKKK"""
OJO_FUMADO = """
KKKKKK
RRKKRR
.RKKR."""
OJO_LADO = """
KKKKKK
WWWKKK
WWWKKK
.WWWW."""
OJO_RISA = """
.KKK.
KK.KK
K...K"""
LAGRIMAS = """
BB
BB
BW
BB
BB"""
TRISTE = """
..KKKKKK..
.KK....KK.
KK......KK"""
GRITO = """
.KKKKKKKK.
KKWWWWWWKK
KKKKKKKKKK
KKRRRRRRKK
.KKRRRRKK.
..KKKKKK.."""
DIENTES = """
KKKKKKKKKKK
KWWKWWKWWWK
KKKKKKKKKKK
KWWKWWKWWWK
KKKKKKKKKKK"""
TROLL = """
KK..............K
KWKK..........KKK
KWWWKKKKKKKKKKWWK
.KWWKWWKWWKWWKWK.
..KKKWWKWWKWWKK..
....KKKKKKKKK...."""
RISOTA = """
KKKKKKKKKKK
KWWWWWWWWWK
KKRRRRRRRKK
.KKRRRRRKK.
..KKKKKKK.."""
LENGUA = """
KKKKKKKKK
..KRRRK..
..KRRRK..
..KRRRK..
...KKK..."""
VOMITO = "\nKKKKKKKK" + "\nRRYYVVBB" * 11 + "\nRRYYVVPP\n.R.Y.VB."

OBJETOS = {
    "birra": BIRRA,
    "fernet": FERNET,
    "vaso": VASO,
    "tetra": TETRA,
    "hongo": HONGO,
    "berenjena": BERENJENA,
    "concha": CONCHA,
    "mate": MATE,
}

LETRAS = {
    "A": "010101111101101",
    "D": "110101101101110",
    "F": "111100110100100",
    "G": "011100101101011",
    "I": "111010010010111",
    "J": "001001001101010",
    "L": "100100100100111",
    "X": "101101010101101",
    "Z": "111001010100111",
    "O": "111101101101111",
    "E": "111100110100111",
    "K": "101101110101101",
    "M": "101111111101101",
    "N": "110101101101101",
    "P": "110101110100100",
    "B": "110101110101110",
    "R": "110101110101101",
    "U": "101101101101111",
    "S": "011100010001110",
    "T": "111010010010010",
    "#": "101111101111101",
    "@": "111101111100111",
    "!": "010010010000010",
    "?": "110001010000010",
}


def cartel(texto, cola=True):
    ancho = len(texto) * 4 + 3
    filas = ["." + "K" * (ancho - 2) + ".", "K" + "W" * (ancho - 2) + "K"]
    for f in range(5):
        puntos = "W".join(LETRAS[c][f * 3 : f * 3 + 3] for c in texto)
        filas.append("KW" + puntos.replace("1", "K").replace("0", "W") + "WK")
    if not cola:
        return "\n".join([*filas, "K" + "W" * (ancho - 2) + "K", filas[0]])
    filas += [
        "K" + "W" * (ancho - 2) + "K",
        ".KKW" + "K" * (ancho - 5) + ".",
        "..KK" + "." * (ancho - 4),
    ]
    return "\n".join(filas)


def espejo(dibujo):
    return "\n".join(f[::-1] for f in dibujo.strip("\n").split("\n"))


def pintar(img, dibujo, cx, cy):
    """Dibuja centrado en (cx, cy), sin salirse de la imagen."""
    filas = dibujo.strip("\n").split("\n")
    an, al = max(map(len, filas)) * U, len(filas) * U
    x = min(max(cx - an // 2, 0), img.width - an)
    y = min(max(cy - al // 2, 0), img.height - al)
    for j, fila in enumerate(filas):
        for i, c in enumerate(fila):
            if c != ".":
                img.paste(
                    PALETA[c], (x + i * U, y + j * U, x + i * U + U, y + j * U + U)
                )


def borrar(img, x0, y0, x1, y1):
    """Tapa un rectángulo interpolando entre sus bordes izquierdo y derecho."""
    p = img.load()
    for y in range(y0, y1):
        a, b = p[x0 - 1, y], p[x1, y]
        for x in range(x0, x1):
            t = (x - x0 + 1) / (x1 - x0 + 1)
            p[x, y] = tuple(round(m + (n - m) * t) for m, n in zip(a, b))


# Por fila: ojos, boca, y qué borrar de la cara original. Coordenadas de la plancha.
def _nube(y):  # y = centro de los ojos
    return (
        (80, y),
        (114, y),
        (98, y + 19),
        [
            (73, y - 10, 88, y + 11),
            (106, y - 10, 121, y + 11),
            (85, y + 12, 111, y + 29),
        ],
    )


CARAS = [
    (
        (82, 112),
        (115, 112),
        (98, 130),
        [(75, 103, 90, 121), (107, 103, 122, 121), (85, 121, 111, 140)],
    ),
    (
        (83, 268),
        (110, 268),
        (97, 279),
        [(76, 260, 90, 276), (103, 260, 117, 276), (88, 273, 106, 281)],
    ),
    _nube(451),
    _nube(599),
    (
        (82, 766),
        (114, 766),
        (98, 780),
        [(70, 748, 92, 775), (104, 748, 127, 775), (82, 773, 115, 789)],
    ),
    _nube(921),
    _nube(1066),
    (
        (66, 1245),
        (90, 1245),
        (82, 1264),
        [(56, 1239, 75, 1253), (81, 1239, 97, 1252), (74, 1257, 92, 1269)],
    ),
    ((66, 1405), None, None, [(57, 1400, 76, 1413)]),
]

# Una receta por celda: gesto + accesorios.
RECETAS = [
    ["sadico mano", "genio GENIO!", "risa birra OOAAA", "troll berenjena", "derretido"],
    ["fumado tetra", "genio OAAA!!", "bronca mano", "lado berenjena", "bronca POKEMON"],
    ["bronca mano", "fumado porro", "vomito tetra", "troll hongo", "genio GENIO!"],
    ["pis birra", "bronca mano", "llora F", "pepe BOLUDO!", "feliz mate torta"],
    ["furia vena", "dientes mano", "furia #@!", "genio PELOTUDO!"],
    [
        "dientes fernet",
        "bronca mano",
        "lentes berenjena",
        "bronca sorete",
        "genio GATO!",
    ],
    ["fumado porro", "bronca mano", "lentes faso", "genio FANTASMA!", "lado concha"],
    [
        "bronca mano",
        "fumado porro",
        "lado GIL",
        "risa birra",
        "furia GATO",
        "genio GENIO!",
    ],
    ["fumado tetra", "bronca mano", "lado concha", "genio POKEMON!", "bronca sorete"],
]


def dibujar(base, fila, receta):
    gesto, *extras = receta.split()
    if gesto in ("genio", "pepe"):  # reemplazan al personaje entero; el texto va abajo
        img = (
            genio.perfil(fila, *base.size, U)
            if gesto == "genio"
            else pepe.retrato(*base.size, U)
        )
        pintar(img, cartel(extras[0], cola=False), 0, img.height)
        return img

    img = base.copy()
    izq, der, boca, _ = CARAS[fila]
    aqui = lambda p: (p[0] - X0, p[1] - YS[fila])
    ojos = [aqui(o) for o in (izq, der) if o]
    medio = (sum(x for x, _ in ojos) // len(ojos), ojos[0][1])
    b = aqui(boca) if boca else None

    def en_ojos(dibujo, dy=0):
        for i, (x, y) in enumerate(ojos):
            pintar(img, espejo(dibujo) if i else dibujo, x, y + dy)

    def en_boca(dibujo, dy=0):
        # En "partly" la boca queda contra la nube: entra solo si es chata.
        if b and (fila != 1 or dibujo.strip("\n").count("\n") < 3):
            pintar(img, dibujo, b[0], b[1] + dy)

    if gesto in ("bronca", "furia", "dientes", "llora"):
        en_ojos(OJO, 3)
        en_ojos(CEJA, -8)
        en_boca(
            {"bronca": TRISTE, "llora": TRISTE, "furia": GRITO, "dientes": DIENTES}[
                gesto
            ],
            3,
        )
        if gesto == "llora":
            en_ojos(LAGRIMAS, 16)
    elif gesto == "lentes":
        pintar(img, LENTES, *medio)
        en_boca("KKKKKKK\n......K", 2)
    elif gesto == "fumado":
        en_ojos(OJO_FUMADO, 1)
        en_boca("K......K\n.KKKKKK.", 3)
    elif gesto == "lado":
        for x, y in ojos:
            pintar(img, OJO_LADO, x, y)
        en_boca("KKKKKKK", 3)
    elif gesto == "risa":
        en_ojos(OJO_RISA)
        en_ojos(LAGRIMAS, 13)
        en_boca(RISOTA, 3)
    elif gesto == "feliz":
        en_ojos(OJO_RISA)
        en_boca("K......K\n.KKKKKK.", 3)
    elif gesto == "sadico":
        en_ojos(OJO, 3)
        en_ojos(CEJA, -8)
        en_boca(TROLL, 6)
    elif gesto == "derretido":  # chorrea por abajo y transpira
        for x, largo in ((44, 5), (53, 9), (62, 6), (71, 11), (80, 7)):
            pintar(img, "\n".join(["OYYO"] * largo + [".OO."]), x, 145 + largo * U // 2)
        en_ojos("K...K\n.K.K.\n..K..\n.K.K.\nK...K")
        en_boca(LENGUA, 6)
        for x, y in ((36, 92), (92, 88), (100, 112)):
            pintar(img, ".B.\nBWB\nBBB", x, y)
    elif gesto == "troll":
        en_ojos(OJO_RISA, -2)
        en_boca(TROLL, 2)
    elif gesto == "vomito":
        en_ojos("K...K\n.K.K.\n..K..\n.K.K.\nK...K")
        pintar(img, VOMITO, b[0], b[1] + 19)
    elif gesto == "pis":  # la lluvia es pis
        en_ojos(OJO_RISA)
        en_boca(LENGUA, 5)
        p = img.load()
        for y in range(637 - YS[fila], 667 - YS[fila]):
            for x in range(img.width):
                r, g, a, alfa = p[x, y]
                if a > r + 25:
                    p[x, y] = (
                        min(255, a + 10),
                        min(255, int(g * 0.6 + a * 0.35)),
                        r // 2,
                        alfa,
                    )

    ancho, alto = img.size
    for e in extras:
        if e == "mano":
            pintar(img, MANO, ancho - 18, medio[1] + 22)
        elif e == "faso":
            pintar(img, FASO, b[0] + 21, b[1] - 3)
        elif e == "porro":
            pintar(img, PORRO, b[0] + 25, b[1] - 4)
        elif e == "torta":
            pintar(img, TORTA, 14, medio[1] + 24)
        elif e in OBJETOS:
            pintar(img, OBJETOS[e], ancho - 18, medio[1] + 24)
        elif e == "vena":
            pintar(img, VENA, ojos[-1][0] + 18, medio[1] - 22)
        elif e == "sorete":
            pintar(img, SORETE, 62 if fila != 8 else 85, 23 if fila != 8 else 62)
        else:
            # Los carteles largos van arriba de todo para no tapar la cara.
            pintar(img, cartel(e), ancho, 15 if len(e) > 4 else medio[1] - 42)
    return img


def cambiar_dibujos(datos):
    plancha = Image.open(io.BytesIO(datos)).convert("RGBA")
    assert plancha.size == (XS[-1], YS[-1]), "cambió la plancha de personajes"
    nueva = Image.new("RGBA", plancha.size)
    for f, recetas in enumerate(RECETAS):
        limpia = plancha.copy()
        for caja in CARAS[f][3]:
            borrar(limpia, *caja)
        base = limpia.crop((X0, YS[f], X1, YS[f + 1]))
        for c, receta in enumerate(recetas):
            margen = (XS[c + 1] - XS[c] - base.width) // 2
            nueva.paste(dibujar(base, f, receta), (XS[c] + margen, YS[f]))
    salida = io.BytesIO()
    nueva.save(salida, "PNG")
    return salida.getvalue()
