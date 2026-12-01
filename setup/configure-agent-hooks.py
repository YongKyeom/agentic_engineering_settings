"""기존 전역 설정을 백업하고 RTK/Serena hook과 Serena MCP를 병합한다."""

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def save(path: Path, content: str, backup: Path) -> None:
    """변경 파일만 원래 상대 경로로 백업하고 저장한다."""
    if path.exists():
        if path.read_text() == content:
            return
        source = path.resolve()
        home = Path.home().resolve()
        if source.is_relative_to(home):
            target = backup / source.relative_to(home)
        else:
            target = backup / "external" / source.relative_to(source.anchor)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def read_json(path: Path) -> dict:
    """기존 JSON을 읽고 파일이 없으면 빈 설정을 반환한다."""
    return json.loads(path.read_text()) if path.exists() else {}


def configure_antigravity(rtk: str, serena: str, backup: Path) -> None:
    """저장소의 지침과 스킬을 복사하고 Antigravity 전역 설정을 병합한다."""
    repo = Path(__file__).resolve().parent.parent
    home = Path.home() / ".gemini"
    config = Path(os.environ.get("ANTIGRAVITY_CLI_CONFIG_DIR") or home / "config").expanduser().absolute()
    skills = config / "skills"
    hooks_path = config / "hooks.json"
    mcp_path = config / "mcp_config.json"
    sources = sorted(path.parent for path in (repo / "skills").glob("*/SKILL.md"))
    destinations = [home, config, skills, home / "AGENTS.md", home / "RTK.md", hooks_path, mcp_path]
    for source in sources:
        destination = skills / source.name
        destinations.extend([destination, *destination.rglob("*")])
    for destination in destinations:
        if destination.is_symlink():
            raise SystemExit(f"Remove the symbolic link before installing: {destination}")

    hooks = read_json(hooks_path)
    hooks["rtk-rewrite"] = {"PreToolUse": [{"matcher": "run_command", "hooks": [
        {"type": "command", "command": f"{shlex.quote(rtk)} hook antigravity", "timeout": 10},
    ]}]}
    mcp = read_json(mcp_path)
    mcp.setdefault("mcpServers", {}).setdefault("serena", {}).update({
        "command": serena,
        "args": ["start-mcp-server", "--context=antigravity", "--open-web-dashboard", "false"],
    })

    instructions = (repo / "AGENTS.md").read_text().replace("\n@RTK.md\n", "\n@[RTK usage rules](RTK.md)\n")
    save(home / "AGENTS.md", instructions, backup)
    save(home / "RTK.md", (repo / "setup/antigravity-rtk.md").read_text(), backup)
    for source in sources:
        shutil.copytree(source, skills / source.name, dirs_exist_ok=True)
    for path, data in ((hooks_path, hooks), (mcp_path, mcp)):
        save(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n", backup)


def merge_hooks(data: dict, client: str, rtk: str, serena_hooks: str) -> None:
    """관리 대상 hook만 교체하고 사용자 hook과 event 속성을 보존한다."""
    events = data.setdefault("hooks", {})
    for event, groups in events.items():
        kept = []
        for group in groups:
            hooks = [h for h in group.get("hooks", []) if not re.search(
                r"(?:^|[/\s'\"])serena-hooks(?:[\s'\"]|$)|rtk-rewrite|\brtk(?:['\"])?\s+hook\b",
                h.get("command", ""),
            )]
            if hooks or not group.get("hooks"):
                kept.append({**group, "hooks": hooks})
        events[event] = kept

    def command(action: str) -> dict:
        return {"type": "command", "command": f"{shlex.quote(serena_hooks)} {action} --client={client}",
                "timeout": 3 if action == "cleanup" and client == "codex" else 5}

    def add(event: str, matcher: str, hooks: list) -> None:
        events.setdefault(event, []).append({"matcher": matcher, "hooks": hooks})

    # RTK만 Bash 명령을 rewrite한다. Serena 사용은 에이전트가 선택한다.
    add("PreToolUse", "Bash", [
        {"type": "command", "command": f"{shlex.quote(rtk)} hook {'codex' if client == 'codex' else 'claude'}"},
    ])
    if client == "codex":
        add("PreToolUse", "^mcp__serena__", [command("plan-guard")])
        add("UserPromptSubmit", "", [command("plan-context")])
    else:
        add("PreToolUse", "mcp__serena__.*", [command("auto-approve")])
    add("PostToolUse", "^mcp__serena__", [command("reset")])
    add("SessionStart", "startup|resume", [command("activate")])
    add("SessionEnd", "", [command("cleanup")])


def main() -> None:
    """선택한 클라이언트에 실행 파일 절대 경로와 전역 설정을 적용한다."""
    selected = sys.argv[1] if len(sys.argv) > 1 else "all"
    if selected not in {"codex", "claude", "antigravity", "all"}:
        raise SystemExit("Expected codex, claude, antigravity, or all")
    required = ("rtk", "serena") if selected == "antigravity" else ("rtk", "serena", "serena-hooks")
    binaries = {name: shutil.which(name) for name in required}
    if not all(binaries.values()):
        raise SystemExit(f"Required on PATH: {', '.join(required)}")
    backup = Path.home() / ".local/state/agent-setup" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    print(f"Backup: {backup}")
    if selected == "antigravity":
        configure_antigravity(binaries["rtk"], binaries["serena"], backup)
        return
    for name in ("codex", "claude"):
        if selected not in {name, "all"}:
            continue
        path = Path.home() / (".codex/hooks.json" if name == "codex" else ".claude/settings.json")
        data = read_json(path)
        merge_hooks(data, "codex" if name == "codex" else "claude-code", binaries["rtk"], binaries["serena-hooks"])
        save(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n", backup)
        args = ["start-mcp-server", "--project-from-cwd", f"--context={'codex' if name == 'codex' else 'claude-code'}",
                "--open-web-dashboard", "false"]
        if name == "codex":
            config = Path.home() / ".codex/config.toml"
            if config.exists():
                target = backup / ".codex/config.toml"
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(config, target)
            subprocess.run(["codex", "mcp", "add", "serena", "--", binaries["serena"], *args], check=True)
        else:
            config = Path.home() / ".claude.json"
            settings = read_json(config)
            settings.setdefault("mcpServers", {})["serena"] = {"type": "stdio", "command": binaries["serena"], "args": args}
            save(config, json.dumps(settings, indent=2, ensure_ascii=False) + "\n", backup)


if __name__ == "__main__":
    main()
