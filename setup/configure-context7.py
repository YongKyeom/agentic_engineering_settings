# /// script
# requires-python = ">=3.11"
# dependencies = ["tomlkit>=0.13,<1"]
# ///
"""Register the hosted Context7 MCP in the selected user configuration."""

import argparse
import json
import os
import shutil
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

import tomlkit

URL = "https://mcp.context7.com/mcp"


def configure(client: str, path: Path, server_key: str, entry: dict, backup: Path) -> None:
    path = path.resolve()
    original = path.read_text() if path.exists() else ""
    if client == "codex":
        settings = tomlkit.parse(original)
    else:
        settings = json.loads(original) if original else {}
    servers = settings.setdefault(server_key, {})
    if "context7" in servers:
        print(f"Context7 already configured in {path}")
        return
    servers["context7"] = entry
    if client == "codex":
        updated = tomlkit.dumps(settings)
    else:
        updated = json.dumps(settings, indent=2, ensure_ascii=False) + "\n"
    if path.exists():
        target = backup / client / path.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        print(f"Backup: {target}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(updated)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Context7 registered in {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=("codex", "claude", "antigravity", "all"))
    selected = parser.parse_args().client
    os.umask(0o077)
    home = Path.home()
    codex_home = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    claude_home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home).expanduser()
    antigravity_config = home / ".gemini/config"
    backup = home / ".local/state/agent-setup" / datetime.now().strftime("context7-%Y%m%d-%H%M%S-%f")
    clients = {
        "codex": (codex_home / "config.toml", "mcp_servers", {"url": URL}),
        "claude": (claude_home / ".claude.json", "mcpServers", {"type": "http", "url": URL}),
        "antigravity": (antigravity_config / "mcp_config.json", "mcpServers", {"serverUrl": URL}),
    }
    for client in clients if selected == "all" else (selected,):
        configure(client, *clients[client], backup)


if __name__ == "__main__":
    main()
