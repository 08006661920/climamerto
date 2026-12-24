#!/usr/bin/env python3
"""Builds Climamerto from Climita's APK -> salida/climamerto.apk"""

import json
import struct
import subprocess
import zipfile
from pathlib import Path

from codigo import cambiar_codigo, compilar_aviso
from dibujos import cambiar_dibujos
import icono

AQUI = Path(__file__).resolve().parent
ORIGINAL = AQUI / "original/Climita-0.3.4.apk"
TOOLS = Path.home() / "Android/Sdk/build-tools/36.0.0"
# If this signing key is lost, nobody can update without uninstalling first.
FIRMA = Path.home() / ".config/climamerto"

NOMBRE = "Climamerto"
# Bump both on every release: Android compares the code, people read the name.
VERSION_CODIGO, VERSION = 2, "1.1.0"

# Only these exact strings; class names (ar.climita.app.MainActivity, etc.)
# keep their original form in the code.
VIEJO, NUEVO = "ar.climita.app", "ar.climamerto.app"
PERMISO = ".DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"
MANIFEST = {
    VIEJO: NUEVO,
    VIEJO + PERMISO: NUEVO + PERMISO,
    VIEJO + ".androidx-startup": NUEVO + ".androidx-startup",
    "Climita": NOMBRE,
    "0.3.4": VERSION,
}
# The original icon is a vector; ours is a PNG at a different path.
ICONO_VIEJO, ICONO = "res/drawable/climita_logo.xml", "res/drawable/climamerto_logo.png"
# Widget descriptions and icon path.
RECURSOS = {ICONO_VIEJO: ICONO} | {
    t: t.replace("Climita", NOMBRE)
    for t in (
        "Clima y temperatura sin fondo. Actualizá con la flecha, sin abrir Climita.",
        "Abrir Climita",
        "Actualizar clima sin abrir Climita",
    )
}


def _codificar(texto, utf8):
    if utf8:
        crudo = texto.encode()
        assert len(crudo) < 0x80
        return bytes([len(texto), len(crudo)]) + crudo + b"\0"
    crudo = texto.encode("utf-16-le")
    return struct.pack("<H", len(crudo) // 2) + crudo + b"\0\0"


def cambiar_textos(datos, pos, cambios):
    """Changes strings in the pool starting at pos: appends the new ones at the end
    and points to them. Returns the data and the index of each string."""
    tipo, cab, tam, n, _, flags, inicio, estilos = struct.unpack_from(
        "<HHIIIIII", datos, pos
    )
    assert tipo == 1, "no es un string pool"
    utf8 = bool(flags & 0x100)
    pool = bytearray(datos[pos : pos + tam])
    corte = estilos or tam
    extra, indices = b"", {}
    for i, off in enumerate(struct.unpack_from(f"<{n}I", pool, cab)):
        p = inicio + off
        if utf8:
            p += 2 if pool[p] & 0x80 else 1  # length in characters
            largo = pool[p]
            if largo & 0x80:  # all of ours are short
                continue
            texto = pool[p + 1 : p + 1 + largo].decode("utf-8", "replace")
        else:
            largo = struct.unpack_from("<H", pool, p)[0]
            texto = pool[p + 2 : p + 2 + largo * 2].decode("utf-16-le", "replace")
        indices.setdefault(texto, i)
        if texto in cambios:
            struct.pack_into("<I", pool, cab + 4 * i, corte - inicio + len(extra))
            extra += _codificar(cambios[texto], utf8)
    assert set(cambios) <= set(indices), f"faltan: {set(cambios) - set(indices)}"
    extra += b"\0" * (-len(extra) % 4)
    struct.pack_into("<I", pool, 4, tam + len(extra))
    struct.pack_into("<I", pool, 16, flags & ~1)  # no longer sorted
    if estilos:
        struct.pack_into("<I", pool, 24, estilos + len(extra))
    nuevo = (
        datos[:pos]
        + bytes(pool[:corte])
        + extra
        + bytes(pool[corte:])
        + datos[pos + tam :]
    )
    return nuevo[:4] + struct.pack("<I", len(nuevo)) + nuevo[8:], indices


def cambiar_manifest(datos):
    datos, indices = cambiar_textos(datos, 8, MANIFEST)
    atributo = lambda valor: struct.pack(
        "<IIHBBI", indices["versionCode"], 0xFFFFFFFF, 8, 0, 0x10, valor
    )
    assert datos.count(atributo(8)) == 1, "cambió el versionCode original"
    return datos.replace(atributo(8), atributo(VERSION_CODIGO))


def cambiar_frases(datos):
    arte = json.loads(datos)
    frases = json.loads((AQUI / "frases.json").read_text())
    # The app draws a number based on the weather and uses it in any group.
    assert {len(v) for v in frases.values()} == {8}, "tienen que ser 8 frases por grupo"
    assert set(frases) == set(arte["captions"]) | {"calor", "humedo", "frio"}
    arte["captions"] = frases
    return json.dumps(arte, ensure_ascii=False, separators=(",", ":")).encode()


CAMBIOS = {
    "AndroidManifest.xml": cambiar_manifest,
    "resources.arsc": lambda d: cambiar_textos(d, 12, RECURSOS)[0],
    "classes3.dex": lambda d: cambiar_codigo(d, NOMBRE),
    "assets/art.json": cambiar_frases,
    "assets/personajes-v5.png": cambiar_dibujos,
}


def main():
    salida = AQUI / "salida"
    salida.mkdir(exist_ok=True)
    crudo, final = salida / "sin_firmar.apk", salida / "climamerto.apk"
    with zipfile.ZipFile(ORIGINAL) as ent, zipfile.ZipFile(crudo, "w") as sal:
        for info in ent.infolist():
            if info.filename == ICONO_VIEJO:
                sal.writestr(ICONO, icono.png())
                continue
            datos = ent.read(info)
            if info.filename in CAMBIOS:
                datos = CAMBIOS[info.filename](datos)
            sal.writestr(info, datos, info.compress_type)
        # The original ends at classes5.dex; Android requires consecutive numbers.
        assert "classes6.dex" not in ent.namelist()
        sal.writestr("classes6.dex", compilar_aviso(), zipfile.ZIP_DEFLATED)
    subprocess.run(
        [TOOLS / "zipalign", "-f", "-P", "16", "4", crudo, final], check=True
    )
    crudo.unlink()
    subprocess.run(
        [
            TOOLS / "apksigner",
            "sign",
            "--v4-signing-enabled",
            "false",
            "--ks",
            FIRMA / "firma.jks",
            "--ks-pass",
            f"file:{FIRMA / 'clave'}",
            final,
        ],
        check=True,
    )
    print(final)


if __name__ == "__main__":
    main()
