"""Code changes: the app is disassembled to smali, edited and reassembled."""

import subprocess
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SDK = Path.home() / "Android/Sdk"
APP = "Lar/climita/app/"

# On-screen strings. Lowercase "climita" and "Climita/0.2" stay: they are internal
# keys and the identifier sent to the weather server.
TEXTOS = [
    '"Climita"',
    '"Sobre Climita"',
    '"Bienvenido a Climita"',
    '"Eleg\\u00ed una ciudad en Climita."',
    '"Actualizar clima sin abrir Climita"',
    '"Habilit\\u00e1 las notificaciones de Climita en Ajustes."',
    '"Climita usa tu ubicaci\\u00f3n',
    '"Climita \\u00b7 diagn\\u00f3stico',
]
AUTOR = '"Desarrollado por Mat\\u00edas Rodriguez"'
FORK = '"Desarrollado por Mat\\u00edas Rodriguez\\nForkeado por Patricio Bravo"'


def _java(jar, *args):
    ruta = next((AQUI / "herramientas").glob(f"{jar}-*-fat.jar"))
    subprocess.run(["java", "-jar", ruta, *args], check=True)


def _reemplazar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"se esperaba una vez: {viejo}"
    return texto.replace(viejo, nuevo)


def compilar_aviso():
    """Aviso.java -> dex. Kept separate: the app accepts several classesN.dex."""
    android = SDK / "platforms/android-37.0/android.jar"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        subprocess.run(
            ["javac", "--release", "11", "-encoding", "UTF-8", "-cp", android]
            + ["-d", tmp / "clases", AQUI / "Aviso.java"],
            check=True,
        )
        subprocess.run(
            [SDK / "build-tools/36.0.0/d8", "--release", "--min-api", "26"]
            + ["--lib", android, "--output", tmp, *(tmp / "clases").rglob("*.class")],
            check=True,
        )
        return (tmp / "classes.dex").read_bytes()


def cambiar_codigo(datos, nombre):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "viejo.dex").write_bytes(datos)
        _java("baksmali", "d", "-o", tmp / "smali", tmp / "viejo.dex")
        app = tmp / "smali/ar/climita/app"

        cambios = {t: t.replace("Climita", nombre) for t in TEXTOS}
        cambios |= {'"Mi GitHub': '"GitHub de Mat\u00edas'} | {
            '"CLIMITA"': f'"{nombre.upper()}"',
            AUTOR: FORK,
        }
        faltan = set(cambios)
        for archivo in app.glob("*.smali"):
            original = texto = archivo.read_text()
            for viejo, nuevo in cambios.items():
                if viejo in texto:
                    texto = texto.replace(viejo, nuevo)
                    faltan.discard(viejo)
            if texto != original:
                archivo.write_text(texto)
        assert not faltan, f"no están en el código: {faltan}"

        # Phrases come from caption(): we change the group and fill in {t}.
        arte = app / "PixelArt.smali"
        texto = arte.read_text()
        inicio = texto.index(".method public final caption(")
        fin = texto.index(".end method", inicio)
        metodo = _reemplazar(
            texto[inicio:fin],
            f"invoke-virtual {{p1}}, {APP}Weather;->getAppearanceKey()",
            f"invoke-static {{p1}}, {APP}Frases;->grupo({APP}Weather;)",
        )
        metodo = _reemplazar(
            metodo,
            "    return-object v1\n",
            f"    invoke-static {{v1, p1}}, {APP}Frases;->completar(Ljava/lang/String;{APP}Weather;)Ljava/lang/String;\n"
            "    move-result-object v1\n    return-object v1\n",
        )
        arte.write_text(texto[:inicio] + metodo + texto[fin:])
        (app / "Frases.smali").write_text((AQUI / "Frases.smali").read_text())

        # When the app opens, Aviso.java checks for a new version.
        principal = app / "MainActivity.smali"
        crear = (
            "    invoke-super {p0, p1}, Landroidx/activity/ComponentActivity;"
            "->onCreate(Landroid/os/Bundle;)V\n"
        )
        principal.write_text(
            _reemplazar(
                principal.read_text(),
                crear,
                crear + "    invoke-static {p0, p1}, Lar/climamerto/Aviso;"
                "->revisar(Landroid/app/Activity;Landroid/os/Bundle;)V\n",
            )
        )

        _java("smali", "a", "--api", "26", "-o", tmp / "nuevo.dex", tmp / "smali")
        return (tmp / "nuevo.dex").read_bytes()
