#!/usr/bin/env bash
# macOS에서 Antigravity CLI와 전역 개발 설정을 설치한다.
set -euo pipefail

script_dir="$(cd "$(dirname "$0")" && pwd)"
export PATH="$PATH:$HOME/.local/bin"
if ! command -v brew >/dev/null 2>&1; then
  export PATH="$PATH:/opt/homebrew/bin:/usr/local/bin"
fi
command -v brew >/dev/null 2>&1 || {
  echo "Install Homebrew first: https://brew.sh/" >&2
  exit 1
}

if ! command -v agy >/dev/null 2>&1; then
  brew install --cask antigravity-cli
fi
for tool in rtk uv; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    brew install "$tool"
  fi
done

agy --version
rtk hook antigravity --help >/dev/null
uv tool install serena-agent
export PATH="$(uv tool dir --bin):$PATH"
umask 077
uv run --no-project python "$script_dir/configure-agent-hooks.py" antigravity

echo "Antigravity 셋업 완료. agy를 실행해 로그인하고 /skills, /hooks, /mcp를 확인하세요."
