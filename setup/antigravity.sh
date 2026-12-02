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
# Use a Python version with wheels for Serena's native dependencies.
uv tool install --python 3.13 serena-agent
export PATH="$(uv tool dir --bin):$PATH"
umask 077
uv run --no-project python "$script_dir/configure-agent-hooks.py" antigravity
uv run --no-project "$script_dir/configure-context7.py" antigravity
"$script_dir/herdr.sh" antigravity

echo "Antigravity 셋업 완료. 새 zsh에서 herdr를 열고, 패널에서 agy로 로그인하세요."
