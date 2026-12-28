#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
install_fonts=false
sync_projects=false
for option in "$@"; do
  case "$option" in
    --install) install_fonts=true ;;
    --sync) sync_projects=true ;;
    *) echo "Usage: ./build.sh [--install] [--sync]" >&2; exit 2 ;;
  esac
done

fontforge -lang=py -script src/build.py

# Build a fresh archive. Updating an existing zip retains obsolete files.
bundle_dir="$(mktemp -d docs/.bundle.XXXXXXXX)"
trap 'rm -f "$bundle_dir/bengutas-fonts.zip"; rmdir "$bundle_dir"' EXIT
faces=(Bengutas{Display,DisplayTR,Sans}-{Regular,Bold})
files=()
for face in "${faces[@]}"; do
  files+=("dist/ttf/$face.ttf" "dist/otf/$face.otf" "dist/web/$face.woff" "dist/web/$face.woff2")
done
zip -q -MM "$bundle_dir/bengutas-fonts.zip" "${files[@]}"
mv "$bundle_dir/bengutas-fonts.zip" docs/bengutas-fonts.zip
echo "Built ${#files[@]} font files and docs/bengutas-fonts.zip"

if "$install_fonts"; then
  target="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/Bengutas"
  mkdir -p "$target"
  cp dist/ttf/Bengutas{Display,DisplayTR,Sans}-{Regular,Bold}.ttf "$target/"
  fc-cache -f "$target"
fi
if "$sync_projects"; then
  ./sync.sh
fi
