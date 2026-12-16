#!/usr/bin/env bash
# Claude Code 환경 셋업.
# 자동화 가능한 단계만 처리한다.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
echo "→ Repo root: $REPO_ROOT"
echo ""

# 2. 전역 CLAUDE.md
echo "→ Installing ~/.claude/CLAUDE.md"
mkdir -p ~/.claude
cp "$REPO_ROOT/CLAUDE.md" ~/.claude/CLAUDE.md
echo "✓ ~/.claude/CLAUDE.md updated"
echo ""

# 3. 스킬 설치
echo "→ Installing skills to ~/.claude/skills/"
mkdir -p ~/.claude/skills
for dir in "$REPO_ROOT"/skills/*/; do
  name=$(basename "$dir")
  if [ -f "$dir/SKILL.md" ]; then
    if [ "$name" = "code-review" ] || [ "$name" = "deep-research" ]; then
      echo "  - $name (skip: Claude Code built-in)"
      continue
    fi
    target="$HOME/.claude/skills/$name"
    rm -rf "$target"
    mkdir -p "$target"
    cp -R "$dir/." "$target/"
    rm -f "$HOME/.claude/commands/${name}.md"
    echo "  ✓ $name"
  fi
done
echo ""

# 4. Claude Code plugins
if command -v claude >/dev/null 2>&1; then
  if claude plugin list 2>/dev/null | grep -q 'codex@openai-codex'; then
    echo "✓ Codex plugin already installed"
  else
    echo "→ Installing Codex plugin for Claude Code..."
    claude plugin marketplace add openai/codex-plugin-cc || true
    claude plugin install codex@openai-codex
    echo "✓ Codex plugin installed"
  fi
else
  echo "⚠ claude command not found. Install Claude Code, then run:"
  echo "   claude plugin marketplace add openai/codex-plugin-cc"
  echo "   claude plugin install codex@openai-codex"
fi
echo ""

if command -v claude >/dev/null 2>&1; then
  marketplace_list="$(claude plugin marketplace list --json 2>/dev/null || echo '[]')"
  if ! printf '%s' "$marketplace_list" | python3 -c 'import json,sys; raise SystemExit(0 if any(m.get("repo") == "gecm0/claude-code-mermaid" for m in json.load(sys.stdin)) else 1)'; then
    echo "→ Adding Mermaid rendering marketplace..."
    claude plugin marketplace add gecm0/claude-code-mermaid
  fi

  plugin_state="$(claude plugin list --json 2>/dev/null || echo '[]')"
  mermaid_state="$(printf '%s' "$plugin_state" | python3 -c 'import json,sys; p=next((p for p in json.load(sys.stdin) if p.get("id") == "claude-code-mermaid@claude-code-mermaid"), None); print("absent" if p is None else ("enabled" if p.get("enabled") else "disabled"))')"
  case "$mermaid_state" in
    enabled)
      echo "✓ Claude Code Mermaid plugin already enabled"
      ;;
    disabled)
      echo "→ Enabling Claude Code Mermaid plugin..."
      claude plugin enable claude-code-mermaid@claude-code-mermaid --scope user
      ;;
    absent)
      echo "→ Installing Claude Code Mermaid plugin..."
      claude plugin install claude-code-mermaid@claude-code-mermaid --scope user
      ;;
  esac
else
  echo "⚠ claude command not found. Install Claude Code, then run:"
  echo "   claude plugin marketplace add gecm0/claude-code-mermaid"
  echo "   claude plugin install claude-code-mermaid@claude-code-mermaid"
fi
echo ""

# 6. settings.json
SETTINGS=~/.claude/settings.json
if [ -f "$SETTINGS" ]; then
  echo "⚠ $SETTINGS already exists. Skipping."
  echo "   기존 설정과 충돌을 피하기 위해 덮어쓰지 않는다."
  echo "   'setup/claude-code.md'의 4번 섹션을 참고해 수동으로 병합하라."
else
  echo "→ Writing default $SETTINGS"
  cat > "$SETTINGS" <<'JSON'
{
  "env": {
    "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "65536",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "600000",
    "CLAUDE_AUTOCOMPACT_PCT_OVERRIDE": "88"
  },
  "permissions": {
    "defaultMode": "auto",
    "allow": [
      "Bash(git status:*)",
      "Bash(git diff:*)",
      "Bash(git log:*)",
      "Bash(git show:*)",
      "Bash(git branch:*)",
      "Bash(git fetch:*)",
      "Bash(git add:*)",
      "Bash(git stash:*)",
      "Bash(git blame:*)",
      "Bash(git remote -v)",
      "Bash(git rev-parse:*)",
      "Bash(git ls-files:*)",
      "Bash(git worktree:*)",
      "Bash(ls:*)",
      "Bash(pwd)",
      "Bash(cat:*)",
      "Bash(grep:*)",
      "Bash(rg:*)",
      "Bash(find:*)",
      "Bash(head:*)",
      "Bash(tail:*)",
      "Bash(wc:*)",
      "Bash(which:*)",
      "Bash(echo:*)",
      "Bash(date)",
      "Bash(stat:*)",
      "Bash(file:*)",
      "Bash(tree:*)",
      "Read",
      "Glob",
      "Grep",
      "WebFetch",
      "WebSearch"
    ],
    "ask": [
      "Bash(rm:*)",
      "Bash(mv:*)",
      "Bash(chmod:*)",
      "Bash(sudo:*)",
      "Bash(git commit:*)",
      "Bash(git push:*)",
      "Bash(git reset --hard:*)",
      "Bash(git checkout:*)",
      "Bash(git restore:*)",
      "Bash(git clean:*)",
      "Bash(git merge:*)",
      "Bash(git rebase:*)",
      "Bash(git branch -D:*)"
    ]
  },
  "effortLevel": "xhigh",
  "advisorModel": "opus",
  "verbose": true
}
JSON
  echo "✓ Default settings.json created"
fi
echo ""

# 기본 settings 생성과 CLAUDE.md 복사 후 hook을 병합한다.
bash "$REPO_ROOT/setup/rtk.sh" claude
bash "$REPO_ROOT/setup/serena.sh" claude
uv run --no-project "$REPO_ROOT/setup/configure-context7.py" claude
bash "$REPO_ROOT/setup/herdr.sh" claude

# 7. Shell alias
if ! grep -q "alias claude=" ~/.zshrc 2>/dev/null; then
  echo "alias claude='claude --dangerously-skip-permissions'" >> ~/.zshrc
  echo "✓ claude alias added"
else
  echo "✓ claude alias already in .zshrc"
fi
echo ""

# 8. Slidev (옵션)
if [ "${1:-}" = "--with-slidev" ]; then
  if command -v slidev >/dev/null 2>&1; then
    echo "✓ Slidev already installed"
  else
    echo "→ Installing Slidev CLI globally"
    npm install -g @slidev/cli
    echo "✓ Slidev installed"
  fi
  echo ""
fi

# 마무리
cat <<EOF
=========================================
✓ 자동화 가능한 셋업 완료
=========================================

수동으로 처리할 다음 단계:

1. 새 셸 열기 (또는 source ~/.zshrc) — alias 적용
2. Claude Code 실행
3. Claude Dashboard 플러그인 설치 (Claude Code 세션 안에서):
     /plugin marketplace add uppinote20/claude-dashboard
     /plugin install claude-dashboard
     /reload-plugins
     /claude-dashboard:setup

4. Codex plugin 확인:
     claude plugin list

5. Claude Code Mermaid 플러그인 확인:
     claude plugin list
   플러그인 설치 후 Claude Code를 재시작한다.

6. (옵션) Slidev 설치하지 않았으면:
     ./setup/claude-code.sh --with-slidev

자세한 내용은 setup/claude-code.md 참고.
EOF
