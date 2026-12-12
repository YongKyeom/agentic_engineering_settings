#!/usr/bin/env bash
# Herdr TUI, 기본 설정과 공식 agent 연동을 설치한다.
set -euo pipefail
client="${1:-all}"
case "$client" in codex|claude|antigravity|all) ;; *) echo "Usage: $0 [codex|claude|antigravity|all]" >&2; exit 1 ;; esac
script_dir="$(cd "$(dirname "$0")" && pwd)"
export PATH="$PATH:$HOME/.local/bin"
if ! command -v node >/dev/null 2>&1 || ! node -e '
const [major, minor] = process.versions.node.split(".").map(Number);
process.exit(major > 22 || (major === 22 && minor >= 12) ? 0 : 1);
'; then
  echo "Herdr Mermaid Preview requires Node.js 22.12 or newer." >&2
  exit 1
fi
command -v npm >/dev/null 2>&1 || { echo "Herdr Mermaid Preview requires npm." >&2; exit 1; }
command -v uv >/dev/null 2>&1 || { echo "Install uv first: https://docs.astral.sh/uv/" >&2; exit 1; }

missing=()
for tool in zsh htop python3; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    missing+=("$tool")
  fi
done
if [[ ${#missing[@]} -gt 0 ]]; then
  if command -v brew >/dev/null 2>&1; then
    brew install "${missing[@]}"
  elif command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update
    sudo apt-get install -y "${missing[@]}"
  else
    echo "Install ${missing[*]} and rerun this script." >&2
    exit 1
  fi
fi

if ! command -v herdr >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    brew install herdr
  else
    installer="$(mktemp)"
    trap 'rm -f "$installer"' EXIT
    curl -fLsS https://herdr.dev/install.sh -o "$installer"
    sh "$installer"
  fi
fi
herdr --version
if [[ "$client" == antigravity && "$(herdr integration install --help)" != *antigravity-cli* ]]; then
  echo "Update Herdr to a version with the antigravity-cli integration, then rerun." >&2
  exit 1
fi
uv run "$script_dir/configure-herdr.py" "$client"

installed_plugins="$(herdr plugin list --json | python3 -c '
import json
import sys

print(*(plugin["plugin_id"] for plugin in json.load(sys.stdin)["result"]["plugins"]))
')"

install_plugin() {
  local id="$1" source="$2" ref="$3"
  if [[ " $installed_plugins " != *" $id "* ]]; then
    herdr plugin install --yes --ref "$ref" "$source"
  fi
}

install_plugin ray.plugin-manager speardragon/herdr-plugin-manager v0.6.0
# Shepherdr 3.x is a standalone app. 2.0.0 integrates with Herdr TUI.
install_plugin herdr-projects eliasstravik/shepherdr v2.0.0
install_plugin persiyanov.reviewr persiyanov/herdr-reviewr v0.52.2
install_plugin dev.volpestyle.mermaid-preview Volpestyle/herdr-plugin-mermaid-preview b5c88991c5cc76d3887a3ae028dcedc438cce88f
install_plugin herdr-file-viewer smarzban/herdr-file-viewer d17a068ee753daf5ba205bafd59c130b81b8c6c0

file_viewer_root="$(herdr plugin list --json | python3 -c '
import json
import sys

plugins = json.load(sys.stdin)["result"]["plugins"]
print(next(plugin["plugin_root"] for plugin in plugins if plugin["plugin_id"] == "herdr-file-viewer"))
')"
bash "$file_viewer_root/scripts/install-renderers.sh"
uv run "$script_dir/configure-file-viewer.py"
