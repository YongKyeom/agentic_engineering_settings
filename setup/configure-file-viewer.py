# /// script
# requires-python = ">=3.11"
# dependencies = ["tomlkit>=0.13,<1"]
# ///
"""Configure the installed Herdr file viewer with available renderers."""

from __future__ import annotations

import json
import os
import shlex
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

import tomlkit


def command_output(*args: str) -> str:
    return subprocess.check_output(args, text=True).strip()


def main() -> None:
    plugin_list = json.loads(command_output("herdr", "plugin", "list", "--json"))
    plugin = next(
        (item for item in plugin_list["result"]["plugins"]
         if item.get("plugin_id") == "herdr-file-viewer"),
        None,
    )
    if plugin is None:
        raise SystemExit("herdr-file-viewer is not installed.")

    plugin_root = Path(plugin["plugin_root"])
    example = plugin_root / "config.example.toml"
    if not example.is_file():
        raise SystemExit(f"Plugin configuration example not found: {example}")

    config_dir = Path(
        command_output("herdr", "plugin", "config-dir", "herdr-file-viewer")
    ).expanduser()
    config = config_dir / "config.toml"
    source = config.read_text() if config.is_file() else example.read_text()
    document = tomlkit.parse(source)

    renderers: dict[str, str] = {}
    for name in ("glow", "delta", "bat"):
        executable = shutil.which(name)
        if executable is None:
            raise SystemExit(
                f"{name} is not on PATH; run {plugin_root / 'scripts/install-renderers.sh'} first."
            )
        renderers[name] = shlex.quote(executable)

    settings = {
        "markdown": f"{renderers['glow']} -s dark -w 0 -",
        "diff": f"{renderers['delta']} --dark",
        "syntax": (
            f"{renderers['bat']} --color=always --style=numbers "
            "--paging=never --file-name={name} -"
        ),
    }
    for key, value in settings.items():
        document[key] = value

    updated = tomlkit.dumps(document)
    if source != updated:
        if config.is_file():
            backup = (
                Path.home() / ".local/state/agent-setup"
                / f"herdr-file-viewer-{datetime.now():%Y%m%d-%H%M%S-%f}-{os.getpid()}"
            )
            backup.mkdir(parents=True, exist_ok=True)
            shutil.copy2(config, backup / "config.toml")
            print(f"Backup: {backup}")
        config_dir.mkdir(parents=True, exist_ok=True)
        config.write_text(updated)

    print(f"Config: {config}")
    for key, value in settings.items():
        print(f"{key} = {value}")


if __name__ == "__main__":
    main()
