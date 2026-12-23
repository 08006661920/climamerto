# Climamerto

La versión maleducada de [Climita](https://github.com/Matroddev/climita-app), la app del clima
para Android de **Matías Rodriguez**. Hecha con su permiso: la app es suya; acá cambian las
frases, los dibujos, el nombre y el ícono. Las frases también miran la sensación térmica y la humedad.

El código fuente de Climita no está publicado, así que se parte de su APK.

## Armarla

Necesita Python con Pillow, Java y Android build-tools 36.0.0.

1. `original/`: `gh release download v0.3.4 -R Matroddev/climita-app -D original`
2. `herramientas/`: los `smali-*-fat.jar` y `baksmali-*-fat.jar` de [baksmali/smali](https://github.com/baksmali/smali/releases)
3. `~/.config/climamerto/`: la firma (`firma.jks`) y su `clave`. Sin la misma firma no se puede actualizar.
4. `python3 armar.py` → `salida/climamerto.apk`. `./enviar.sh` además la manda al celu por KDE Connect.

En cada versión nueva, subir `VERSION_CODIGO` y `VERSION` en `armar.py`.

## Qué tocar

- `frases.json`: 8 por grupo. `{t}` es la sensación térmica.
- `Frases.smali`: desde qué temperatura y humedad entran `calor`, `humedo` y `frio`.
- `dibujos.py` (tabla `RECETAS`), `genio.py`, `pepe.py`, `icono.py`: las caras y el ícono.
- `codigo.py`: textos en pantalla y cambios en la lógica.

## Historia

`SESION_2026-12-23.md`: cómo se armó la 1.0.0, por qué, y qué falta probar.
