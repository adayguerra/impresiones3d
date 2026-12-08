#!/bin/bash
set -euo pipefail
# Ejecutar desde el paquete descargado, si se dispone de permiso de redistribución.
HERE="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone --depth 1 --filter=blob:none --sparse https://github.com/adayguerra/impresiones3d.git "$TMP/repo"
cd "$TMP/repo"
git sparse-checkout set goblins-rol-a10pro-02
mkdir -p goblins-rol-a10pro-02
# Completar solo los binarios; no reemplazar el README ni el perfil ya publicados.
cp "$HERE"/{Goblins_A10Pro_02.3mf,mapa_voladizos.png} goblins-rol-a10pro-02/
git add goblins-rol-a10pro-02
if ! git diff --cached --quiet; then
  git commit -m 'Añadir cama 3MF y mapa de voladizos de ocho goblins'
  git push origin HEAD:main
fi
