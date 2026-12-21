#!/usr/bin/env bash
# Build Chrome Web Store upload zips (manifest.json at the zip root) in dist/.
# Usage: scripts/package.sh [theme_dir ...]   (defaults to every theme)
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py "$@"
mkdir -p dist
themes=("$@"); [ ${#themes[@]} -eq 0 ] && themes=($(ls -d */manifest.json | xargs -n1 dirname))
for t in "${themes[@]}"; do
  t=${t%/}
  version=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["version"])' "$t/manifest.json")
  out="dist/${t}-${version}.zip"
  rm -f "$out"
  (cd "$t" && zip -q -X -r "../$out" manifest.json images -x '*.DS_Store' -x '*Cached Theme.pak')
  echo "built $out ($(du -h "$out" | cut -f1))"
done
