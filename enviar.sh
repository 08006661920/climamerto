#!/bin/sh
# Builds the latest version and sends it to the phone over KDE Connect.
set -e
cd "$(dirname "$0")"
python3 armar.py
kdeconnect-cli -n "Galaxy S21 Ultra 5G" --share "$PWD/salida/climamerto.apk"
