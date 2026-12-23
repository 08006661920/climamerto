#!/bin/sh
# Arma la última versión y la manda al celu por KDE Connect.
set -e
cd "$(dirname "$0")"
python3 armar.py
kdeconnect-cli -n "Galaxy S21 Ultra 5G" --share "$PWD/salida/climamerto.apk"
