#!/bin/bash
# Gera o .dmg do Mac a partir de dist/BaixaFacil.app.
# Uso: bash packaging/make_dmg.sh <versão> <AppleSilicon|Intel>
set -euo pipefail
VERSION="$1"
LABEL="$2"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
APP="$ROOT/dist/BaixaFacil.app"
STAGE="$ROOT/build/dmg"
OUT="$ROOT/installers/BaixaFacil-$VERSION-Mac-$LABEL.dmg"

# Assinatura local (ad-hoc), sem conta de desenvolvedor da Apple. É o mínimo
# para o app rodar em Macs com chip Apple.
codesign --force --deep --sign - "$APP"
codesign --verify --deep --strict "$APP"

rm -rf "$STAGE"
mkdir -p "$STAGE" "$ROOT/installers"
cp -R "$APP" "$STAGE/Baixa Fácil.app"
ln -s /Applications "$STAGE/Aplicativos"
cp "$ROOT/packaging/mac-primeira-abertura.txt" "$STAGE/LEIA - Primeira abertura.txt"
rm -f "$OUT"
hdiutil create -volname "Baixa Fácil" -srcfolder "$STAGE" -ov -format UDZO "$OUT"
echo "$OUT"
