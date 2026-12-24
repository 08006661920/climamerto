# Climamerto

La versión maleducada de [Climita](https://github.com/Matroddev/climita-app), la app del clima
para Android de **Matías Rodriguez**. Hecha con su permiso: la app es suya; acá cambian las
frases, los dibujos, el nombre y el ícono. Las frases también miran la sensación térmica y la humedad.

El código fuente de Climita no está publicado, así que se parte de su APK.

## Armarla

Necesita Python con Pillow, Java (JDK) y, del SDK de Android, build-tools 36.0.0 y platform 37.0.

1. `original/`: `gh release download v0.3.4 -R Matroddev/climita-app -D original`
2. `herramientas/`: los `smali-*-fat.jar` y `baksmali-*-fat.jar` de [baksmali/smali](https://github.com/baksmali/smali/releases)
3. `~/.config/climamerto/`: la firma (`firma.jks`) y su `clave`. Sin la misma firma no se puede actualizar.
4. `python3 armar.py` → `salida/climamerto.apk`. `./enviar.sh` además la manda al celu por KDE Connect.

En cada versión nueva, subir `VERSION_CODIGO` y `VERSION` en `armar.py`.

## Aviso de versión nueva

Al abrirse, como mucho una vez por día, la app consulta la última versión publicada en GitHub.
Si es mayor, ofrece bajarla. Para que funcione, cada versión publicada tiene que llamarse como
`VERSION` (`v1.2.0`) y llevar el APK con el nombre `climamerto.apk`.

Para publicar, después de armarla y subir los cambios: `gh release create v1.2.0 salida/climamerto.apk`.

## Qué tocar

- `frases.json`: 8 por grupo. `{t}` es la sensación térmica.
- `Frases.smali`: desde qué temperatura y humedad entran `calor`, `humedo` y `frio`.
- `dibujos.py` (tabla `RECETAS`), `genio.py`, `pepe.py`, `icono.py`: las caras y el ícono.
- `Aviso.java`: el aviso de versión nueva.
- `codigo.py`: textos en pantalla y cambios en la lógica.

## Historia

`SESION_2026-12-23.md`: cómo se armó la 1.0.0, por qué, y qué falta probar.
