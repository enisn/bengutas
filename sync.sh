#!/usr/bin/env bash
# Explicitly copy built fonts into the two consuming projects.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
unity="../SteppeKings/Assets/UI/Fonts"
web="../SteppeKingsWeb/public/fonts"
for target in "$unity" "$web"; do
  if [[ ! -d "$target" || ! -w "$target" ]]; then
    echo "Missing or unwritable font directory: $target" >&2
    exit 1
  fi
done

cp dist/ttf/Bengutas{Display,DisplayTR,Sans}-{Regular,Bold}.ttf "$unity/"
cp dist/web/Bengutas{Display,DisplayTR,Sans}-{Regular,Bold}.{woff,woff2} "$web/"
echo "Synced fonts to $unity and $web"
