#!/bin/bash
set -euo pipefail
# Ejecutar únicamente si se dispone de permiso para redistribuir los modelos.
# Requiere acceso Git autenticado al repositorio.
HERE="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone --depth 1 --filter=blob:none --sparse https://github.com/adayguerra/impresiones3d.git "$TMP/repo"
cd "$TMP/repo"
git sparse-checkout set goblins-rol-a10pro-02
mkdir -p goblins-rol-a10pro-02
cp "$HERE"/{Goblins_A10Pro_02.3mf,README.md,perfil_A10Pro_02_PLA.ini,preparar.py,geometria.txt,analisis_voladizos.csv,mapa_voladizos.png,subir_a_github.sh} goblins-rol-a10pro-02/
git add goblins-rol-a10pro-02
if ! git diff --cached --quiet; then
  git commit -m 'Añadir proyecto 3MF y perfil de calidad de ocho goblins'
  git push origin HEAD:main
fi
