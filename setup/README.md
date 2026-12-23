# Setup Scripts

이 폴더는 새 머신에서 공통 개발환경과 AI agent 설정을 재현하기 위한 셋업 파일을 보관한다.

## 파일 역할

| 파일 | 역할 |
|------|------|
| `dev-env.sh` | zsh, oh-my-zsh, powerlevel10k, tmux, TPM, 기본 CLI 도구를 설치하고 `~/.zshrc`, `~/.tmux.conf`, `~/.p10k.zsh`를 이 레포 기준으로 덮어쓴다. |
| `zshrc` | `dev-env.sh`가 `~/.zshrc`로 복사하는 zsh 템플릿. |
| `p10k.zsh` | `dev-env.sh`가 `~/.p10k.zsh`로 복사하는 powerlevel10k 설정. |
| `claude-code.sh` | Claude Code 전역 설정, custom skills, Codex·Mermaid plugins, 기본 settings, alias를 설치한다. |
| `claude-code.md` | Claude Code 셋업 세부 가이드. Dashboard plugin처럼 수동 확인이 필요한 내용도 포함한다. |
| `codex.sh` | Codex 전역 지침, custom skills, RTK, Serena, Herdr와 커스텀 상태줄을 설치한다. |
| `antigravity.sh` | macOS에 Antigravity CLI, RTK, Serena, Herdr, 전역 지침과 스킬을 설치한다. |
| `antigravity-rtk.md` | Antigravity 전역 지침에서 불러오는 RTK 문서의 원본. |
| `configure-statusline.py` | Codex 전역 설정에 상태줄 제공자를 설치하고 기본으로 선택한다. |
| `statusline.py` | 모델별 이모지와 컨텍스트 칸 게이지를 표시하는 stdio MCP 제공자. |
| `rtk.sh` | 최신 RTK와 Codex/Claude 전역 native hook을 설치한다. |
| `serena.sh` | Serena를 전역 설치하고 MCP와 RTK 공존 hook을 병합한다. |
| `configure-agent-hooks.py` | 기존 설정을 백업하고 관리 대상 hook과 MCP만 갱신한다. |
| `configure-context7.py` | 선택한 클라이언트에 Context7 원격 MCP를 전역 등록한다. |
| `herdr.sh` | Herdr TUI와 플러그인을 설치하고 기본 설정과 CLI 연동을 적용한다. |
| `configure-herdr.py` | 기존 TOML을 보존하면서 Herdr 설정을 병합하고 공식 Markdown과 전역 조건부 지침을 갱신한다. |
| `configure-file-viewer.py` | 설치된 파일 뷰어의 예제 기반 설정과 외부 렌더러 경로를 병합한다. |
| `herdr.zsh` | `herdr`의 프로젝트별 세션을 선택하고 zsh의 `codex`를 기본적으로 `--no-daemon`으로 실행한다. |

## 실행 순서

```sh
# 1. 공통 shell/tmux 환경
./setup/dev-env.sh

# 2-A. Claude Code 환경
./setup/claude-code.sh
./setup/claude-code.sh --with-slidev

# 2-B. Codex 환경
./setup/codex.sh
./setup/codex.sh --with-slidev
```

`dev-env.sh`는 dotfile을 덮어쓰는 것이 의도된 동작이다. 개인 설정을 보존해야 하는 머신에서는 실행 전에 백업한다.

## Antigravity CLI

새 macOS에서 Homebrew를 설치한 뒤, clone한 저장소의 루트에서 실행한다. 이 단계에서 `agy`, RTK, uv, Serena, Herdr, htop을 설치한다. Serena 설치에는 Python 3.13을 사용한다. Codex, Claude Code, `dev-env.sh` 없이 실행할 수 있다. [Homebrew](https://brew.sh/).

```sh
./setup/antigravity.sh
```

- 저장소의 `AGENTS.md`와 RTK 지침을 `~/.gemini/`에 복사한다. `AGENTS.md`는 같은 폴더의 `RTK.md`를 불러온다.
- 저장소 `skills/`의 각 스킬을 `~/.gemini/config/skills/`에 복사한다. 지침과 스킬은 일반 파일로 설치하므로 설치 뒤 저장소를 옮겨도 사용할 수 있다.
- `~/.gemini/config/hooks.json`에 `rtk hook antigravity`를 등록하고, `mcp_config.json`에 Antigravity 컨텍스트로 Serena를 등록한다. Codex·Claude용 Serena hook은 해당 클라이언트에서만 사용한다.
- 재실행하면 저장소의 지침, 스킬 파일, 관리 대상 훅과 MCP를 갱신한다. 다른 훅·MCP·스킬은 보존하며, 변경 전 지침과 JSON은 `~/.local/state/agent-setup/`에 백업한다.

설치 후 새 zsh에서 `herdr`를 열고 패널에서 `agy`를 실행해 로그인한다. `/skills`, `/hooks`, `/mcp`에서 스킬, RTK·Herdr 훅, Serena 연결을 확인한다. Serena에 프로젝트가 활성화되어 있지 않으면 첫 대화에서 현재 프로젝트를 활성화하도록 요청한다. [Antigravity CLI 시작 가이드](https://antigravity.google/docs/cli/getting-started), [Serena 연동 문서](https://oraios.github.io/serena/02-usage/030_clients.html#antigravity).

## Context7 MCP

`codex.sh`, `claude-code.sh`, `antigravity.sh`를 실행하면 해당 클라이언트에 Context7이 전역 등록된다. 이미 설치한 클라이언트에 Context7만 추가하려면 저장소 루트에서 실행한다.

```sh
rtk proxy uv run --no-project setup/configure-context7.py codex
# codex 대신 claude, antigravity 또는 all을 지정할 수 있다.
```

전역 등록 위치는 Codex의 `~/.codex/config.toml`, Claude Code의 `~/.claude.json`, Antigravity의 `~/.gemini/config/mcp_config.json`이다. Codex와 Claude Code는 각각 `CODEX_HOME`, `CLAUDE_CONFIG_DIR`을 따르며, `context7` 항목이 이미 있으면 그대로 사용한다. 변경 전 파일은 `~/.local/state/agent-setup/`에 백업한다.

이 구성은 원격 HTTP 서버를 사용한다. 익명 호출에는 사용량 제한이 있다. 새 세션의 `/mcp`에서 연결을 확인하고, 예를 들어 “Context7로 FastAPI 경로 파라미터 공식 문서를 찾아줘”라고 요청한다. [Context7 문서](https://context7.com/docs/overview).

## Codex 커스텀 상태줄

`./setup/codex.sh`는 Workspace statusline을 설치하고 전역 기본값으로 선택한다. Codex CLI를 재시작하면 모든 프로젝트의 새 세션에 적용된다. Codex CLI 0.172.0에서 검증했으며, 해당 기능을 지원하는 CLI와 Python 3, uv가 필요하다.

기존 환경에서 상태줄만 설치하거나 저장소의 최신 디자인을 적용하려면 저장소 루트에서 실행한다.

```sh
rtk proxy uv run setup/configure-statusline.py
rtk proxy codex mcp get workspace-statusline
```

제공자를 `~/.codex/statusline/statusline.py`로 복사하고, `~/.codex/config.toml`에 아래 항목을 병합한다. `CODEX_HOME`이 설정되어 있으면 해당 경로를 사용하며, Python 실행 경로는 설치 환경에서 탐지한다. 설치 후 저장소를 옮겨도 복사된 제공자가 실행된다. 재실행하면 제공자와 관리 설정을 갱신하며 다른 설정과 TOML 주석을 보존한다. 변경 전 파일은 Codex 설정 폴더의 `backups/statusline-<timestamp>/`에 보관한다.

```toml
[features]
tui_extensions_statusline = true

[tui]
status_line_provider = { server = "workspace-statusline", tool = "statusline" }
status_line_use_colors = true

[mcp_servers.workspace-statusline]
command = "/absolute/path/to/python3"
args = ["-u", "/absolute/path/to/.codex/statusline/statusline.py"]
enabled = true
```

표시 예시는 다음과 같다. 수치와 제목은 현재 표시 중인 대화에서 가져오며, Codex가 아직 제공하지 않은 값은 생략한다.

```text
☀️ GPT-6.2-Sol medium │ Context ▧□□□□□□□ 15% · Window 475K · Used 99K · Credits 19.6 │ ● Ready Full Access │ 대화 제목 │ Standard v0.172.0
```

- 모델 앞 모양은 Luna 🌙, Terra 🌍, Sol ☀️, Astra ✨이며 그 외에는 ◆다.
- Context는 8칸 중 사용률에 해당하는 칸을 빗금으로 채운다. 75%부터 노란색, 90%부터 빨간색으로 표시한다.
- 압축 등으로 수치 전달이 끊기면 같은 대화의 마지막 값을 유지하고 해당 라벨에 `(last)`를 붙인다. 새 값이 오면 즉시 갱신한다. 캐시는 제공자 프로세스 메모리에 최대 64개 대화까지 보관하며, 재시작 후에는 첫 수신 값부터 표시한다.
- Window는 컨텍스트 전체 용량, Used는 누적 입력에서 캐시 읽기를 제외한 값과 출력 토큰의 합계다. Credits는 해당 대화의 크레딧 사용량이다.
- 제공되는 경우 5시간·주간 한도 잔여율도 표시한다. 실행 상태, 권한, 대화 제목, 처리 모드와 CLI 버전이 뒤따른다.

테마 색상과 옅은 구분자를 사용하며, 창 폭이 좁으면 자동으로 여러 줄에 걸쳐 표시한다. Codex 0.172.0에서 고정 위치의 강제 줄바꿈은 동작하지 않았다. 단축키 안내, IDE 컨텍스트와 경고는 Codex 자체 하단 UI에 표시된다.

기존 세션에서 기본 상태줄이 계속 보이면 `/statusline` → `Choose a status line provider`에서 MCP 검색이 끝날 때까지 기다린 뒤 `Workspace statusline`을 선택한다. 연결은 `/mcp`에서 확인한다. 제공자 오류는 F2로 확인하고, 오류를 수정한 뒤 제공자를 다시 선택하면 polling이 재개된다. 소스를 수정한 후 위 설치 명령을 다시 실행하고 Codex CLI를 재시작한다. 기본 상태줄로 돌아가려면 같은 메뉴에서 `Default status line`을 선택한다.

회사 인증서 환경에서 uv 다운로드가 `UnknownIssuer`로 실패하면 시스템 인증서 구성을 확인한 뒤 `UV_SYSTEM_CERTS=true rtk proxy uv run setup/configure-statusline.py`로 실행한다.

## Herdr 터미널과 agent 연동

`codex.sh`, `claude-code.sh`, `antigravity.sh`는 Herdr 설정도 함께 적용한다. 기존 CLI에 Herdr 설정을 적용할 때는 다음 명령을 사용한다.

```sh
./setup/herdr.sh           # Codex와 Claude 모두 설정
./setup/herdr.sh codex     # Codex만 연동
./setup/herdr.sh claude    # Claude만 연동
./setup/herdr.sh antigravity # Antigravity CLI만 연동
```

macOS·Linux를 대상으로 하며 `uv`가 필요하다. zsh, htop, Python 3, Herdr가 없으면 설치한다. Herdr는 Homebrew가 있으면 `brew install herdr`, 없으면 공식 설치 스크립트로 설치한다. 플러그인까지 설치하려면 Herdr 0.9.3 이상이 필요하다. 설정 병합용 `tomlkit`은 `uv run`의 격리 환경에서 사용한다. [Herdr 설치 문서](https://herdr.dev/tui/docs/install/).

### 플러그인

셋업은 현재 사용자에게 다음 플러그인을 설치한다. 이미 등록된 플러그인은 기존 버전과 활성화 상태를 유지한다.

| 플러그인 | 설치 버전 | 단축키 | Herdr 패널에서 여는 명령 |
| --- | --- | --- | --- |
| [Plugin Manager](https://github.com/speardragon/herdr-plugin-manager/tree/v0.6.0) | `v0.6.0` | `prefix+shift+m` | `herdr plugin action invoke open --plugin ray.plugin-manager` |
| [Shepherdr](https://github.com/eliasstravik/shepherdr/tree/v2.0.0) | `v2.0.0` | `prefix+shift+s` | `herdr plugin action invoke open --plugin herdr-projects` |
| [reviewr](https://github.com/persiyanov/herdr-reviewr/tree/v0.52.2) | `v0.52.2` | `prefix+shift+f` | `herdr plugin pane open --plugin persiyanov.reviewr --entrypoint pane --placement tab --focus --cwd "$HERDR_ACTIVE_PANE_CWD"` |
| [Herdr Mermaid Preview](https://github.com/Volpestyle/herdr-plugin-mermaid-preview/tree/b5c88991c5cc76d3887a3ae028dcedc438cce88f) | `b5c8899` | `prefix+shift+v` | `herdr plugin action invoke dev.volpestyle.mermaid-preview.open` |
| [herdr-file-viewer](https://github.com/smarzban/herdr-file-viewer/tree/d17a068ee753daf5ba205bafd59c130b81b8c6c0) | `v1.18.0` | `prefix+shift+e` | `herdr plugin action invoke open-file-viewer-tab --plugin herdr-file-viewer` |

Herdr 셋업은 플러그인의 `scripts/install-renderers.sh`를 실행해 `glow`, `delta`, `bat`을 설치하고, `config.example.toml`을 바탕으로 플러그인 전역 `config.toml`을 생성한다. 각 렌더러는 탐지된 절대 경로로 저장하며, Markdown에는 `glow -s dark -w 0 -`, diff에는 `delta --dark`, 코드에는 줄 번호와 파일명을 표시하는 `bat` 명령을 설정한다. 기존 config 파일이 있으면 다른 설정과 주석을 보존하며 변경 전 백업한다.

Prefix를 누르고 뗀 뒤 Shift와 각 글자를 누른다. 기본 Prefix는 `Ctrl+b`다. 같은 키가 이미 사용자 설정에 있으면 기존 설정을 유지한다.

`prefix+shift+g`는 `lazygit`을 새 탭에서 연다. 이 단축키를 사용하려면 `lazygit` 실행 파일이 PATH에 있어야 한다.

Mermaid Preview는 Codex 또는 Claude Code 세션의 Mermaid 코드 블록을 Herdr 탭에 표시한다. Node.js 22.12 이상이 필요하며, 에이전트별 Herdr 세션 연동은 `./setup/herdr.sh codex` 또는 `./setup/herdr.sh claude`에서 설치한다. TUI에서 보려면 Kitty 그래픽을 지원하는 터미널(예: Ghostty)이 필요하다. 설정 스크립트는 `[experimental] kitty_graphics = true`를 켠다. 처음 활성화한 뒤에는 Herdr 클라이언트를 한 번 분리했다가 다시 연결해야 그래픽 지원을 협상한다. 단축키 대신 `herdr plugin action invoke dev.volpestyle.mermaid-preview.open`으로 직접 열 수도 있다.

`herdr plugin list`로 설치 상태를 확인할 수 있다. Shepherdr 2.0은 새 Herdr 서버에서 로컬 웹 보드를 시작한다. 기존 세션에서도 `open` 액션으로 보드를 열 수 있다. 원격 접근은 Shepherdr에서 별도로 설정한다. reviewr는 `prefix+shift+f`로 활성 패널의 경로를 이어받아 새 탭에서 열리며, `s` 키는 같은 워크스페이스에서 Herdr가 인식한 에이전트의 입력창에 댓글을 붙여넣는다. 입력창에서 내용을 검토한 뒤 제출한다. [Herdr 플러그인 문서](https://herdr.dev/tui/docs/plugins/), [reviewr 사용법](https://github.com/persiyanov/herdr-reviewr/tree/v0.52.2#quick-start).

### 기본 설정

`~/.config/herdr/config.toml`에 아래 값을 병합한다. `default_shell`에는 탐지한 zsh의 절대 경로를 저장한다. `HERDR_CONFIG_PATH`를 지정했다면 해당 파일을 사용한다. 기존 `prefix+m` 사용자 명령을 htop 팝업으로 갱신하며, 이 설정에서 다루지 않는 키와 TOML 주석은 보존한다.

```toml
onboarding = false

[terminal]
default_shell = "/bin/zsh" # 예시: 설치 환경에서 탐지한 경로
shell_mode = "auto"
new_cwd = "follow"

[keys]
focus_pane_left = ["prefix+h", "prefix+left"]
focus_pane_down = ["prefix+j", "prefix+down"]
focus_pane_up = ["prefix+k", "prefix+up"]
focus_pane_right = ["prefix+l", "prefix+right"]

[[keys.command]]
key = "prefix+m"
type = "popup"
command = "htop"
description = "시스템 리소스 확인"

[[keys.command]]
key = "prefix+shift+e"
type = "plugin_action"
command = "herdr-file-viewer.open-file-viewer-tab"
description = "open file viewer in tab"

[[keys.command]]
key = "prefix+shift+g"
type = "shell"
command = "herdr tab new -- lazygit"
description = "open lazygit in new tab"

[ui]
tab_bar_position = "top"
pane_scrollbars = false
pane_borders = "auto"
sidebar_collapsed_mode = "compact"

[ui.toast]
delivery = "system"
delay_seconds = 1

[ui.sound]
enabled = true

[advanced]
scrollback_limit_bytes = 20_000_000

[experimental]
reveal_hidden_cursor_for_cjk_ime = true
kitty_graphics = true
```

설치 스크립트는 `~/.config/agent-setup/herdr.zsh`를 설치하고 `~/.zshrc`에 불러오는 줄을 추가한다. `ZDOTDIR`이 설정되어 있으면 그 아래의 `.zshrc`를 사용한다. 새 zsh에서 프로젝트 경로로 이동한 뒤 `herdr`만 입력하면 프로젝트별 고정 세션에 연결한다. Git 저장소에서는 최상위 경로, 그 밖에서는 현재 경로의 SHA-256 앞 16자리를 사용해 `project-<hash>` 세션을 선택한다. 경로의 공백을 지원하며 같은 저장소의 하위 폴더는 세션을 공유한다.

새 프로젝트 세션의 첫 터미널은 `herdr`를 실행한 디렉터리에서 시작한다. 같은 프로젝트에 다시 연결하면 기존 패널과 작업 경로를 복원한다. `herdr config check` 같은 인자가 있는 명령과 `--session` 지정은 그대로 전달한다. Herdr 패널 안이거나 `HERDR_SESSION`·`HERDR_SOCKET_PATH`로 대상을 정한 경우에도 자동 선택을 건너뛴다. 기존 공용 세션은 보존하며 `command herdr`로 연결할 수 있다.

`new_cwd = "follow"`는 새 패널과 탭이 호출한 원본 패널의 작업 디렉터리를 이어받게 한다. 단, plugin pane 명령은 플러그인 루트를 실행 기준 경로로 사용할 수 있으므로 이 정책만으로 경로 상속을 기대하면 안 된다. reviewer 단축키는 Herdr가 custom command에 제공하는 `HERDR_ACTIVE_PANE_CWD`를 `--cwd`로 명시해 활성 패널 경로를 전달한다. [Herdr 설정 문서](https://herdr.dev/tui/docs/configuration/#terminal-defaults), [plugin pane CLI](https://herdr.dev/tui/docs/cli-reference/#plugins)에 관련 옵션이 설명되어 있다.

`shell_mode = "auto"`는 macOS에서 로그인 셸을 사용한다. 기존 패널의 셸과 디렉터리는 그대로이며 새로 만드는 패널부터 기본값을 사용한다. `prefix`는 기존 설정을 보존하며, 미설정 시 `Ctrl+b`다. 따라서 기본 설정에서는 `Ctrl+b` 다음 `h/j/k/l` 또는 방향키로 이동한다. tmux 안에서 중첩 실행하면 같은 prefix를 먼저 tmux가 받으므로 tmux의 전달 키를 사용하거나 둘 중 하나의 prefix를 변경한다.

### 공식 Markdown과 전역 지침

설치된 CLI의 `herdr --skill` 출력을 `HERDR.md`에, `hc`도 설치되어 있으면 `hc --skill` 출력을 `HERDR-CORE.md`에 수정 없이 저장한다.

| 대상 | 공식 Markdown | 조건부 실행 지침 |
| --- | --- | --- |
| Codex | `~/.codex/HERDR.md`, `HERDR-CORE.md` | `~/.codex/AGENTS.md` |
| Claude | `~/.claude/HERDR.md`, `HERDR-CORE.md` | `~/.claude/CLAUDE.md` |
| Antigravity | `~/.gemini/HERDR.md`, `HERDR-CORE.md` | `~/.gemini/AGENTS.md` |

`CODEX_HOME`과 `CLAUDE_CONFIG_DIR`을 지정하면 해당 경로를 사용한다. TUI는 `HERDR_ENV=1`과 `herdr`, Herdr 앱의 터미널은 `HC_TERMINAL_ID`와 `hc`를 사용한다. 앱의 창·배치는 `~/.config/herdr-app/AGENTS.md`를 따른다. 전역 지침은 요청된 작업에 맞는 공식 파일만 읽도록 한다. Herdr 밖에서는 일반 셸 작업을 계속하며 다른 세션의 패널·agent를 조회하거나 제어하지 않는다. 공식 파일을 모든 작업에 자동으로 가져오는 `@` import는 사용하지 않는다.

Codex·Claude 상태 연동은 `herdr integration install codex` / `claude`로 설치한다. 기존 RTK·Serena hook을 유지하면서 Herdr가 관리하는 항목을 병합한다. 변경 전 설정과 전역 지침은 `~/.local/state/agent-setup/herdr-<timestamp>-<pid>/`에 백업한다. 설정 파일은 `herdr config check`를 통과한 뒤 적용한다.

Antigravity는 `herdr integration install antigravity-cli`로 공식 훅을 설치한다. 훅은 기본적으로 `~/.gemini/config/hooks.json`에 추가된다. `ANTIGRAVITY_CLI_CONFIG_DIR`을 지정하면 RTK·Serena·스킬 설정과 Herdr 훅 모두 해당 경로를 사용한다. Herdr 패널에서 `agy`로 첫 프롬프트를 보내면 Herdr가 대화 ID를 받아 서버 재시작 시 같은 대화를 복원할 수 있다. 작업·대기 상태는 Herdr가 패널 출력에서 감지한다. [Herdr Antigravity CLI 연동 문서](https://herdr.dev/tui/docs/integrations/#antigravity-cli).

### Codex가 관리 터미널을 인식하지 못할 때

Codex 0.170.0의 `shell_environment_policy.inherit = "core"`는 `HERDR_*`와 `HC_*`를 셸 도구에서 제거한다. 설치 스크립트는 기존 기본 변수·명시적 override의 허용 범위를 유지하면서 이 두 접두사만 추가로 통과시키도록 `inherit = "all"`과 `include_only`를 병합한다. 기존 제외 규칙은 보존하며, 실행 중인 패널 ID나 소켓 경로를 설정에 고정하지 않는다. 키 기반 `filters`는 유지하되, 같은 변수의 제외 규칙과 명시적 override를 함께 보존해야 하는 경우에는 동등한 `exclude`·`include_only` 배열로 변환한다.

공유 Codex 서버가 다른 터미널의 실행 문맥을 쓰지 않도록, 설치한 zsh 함수는 모든 프로젝트에서 `codex`에 `--no-daemon`을 기본으로 추가한다. Herdr App, Herdr TUI, 일반 터미널에서 이 함수를 불러온 zsh에 적용된다. 명시적인 `--no-daemon`·`--remote` 옵션과 `remote-control` 명령은 그대로 전달한다. `hc run`이나 템플릿이 Codex 바이너리를 직접 실행한다면 `codex --no-daemon`을 지정한다. Codex 0.170.0에서 확인한 옵션이며, 이전 CLI에 옵션이 없다면 갱신 후 사용한다.

이미 열린 셸에서는 `source ~/.config/agent-setup/herdr.zsh`로 함수를 다시 읽는다. 실행 중인 Codex는 새 옵션을 받을 수 없으므로 사용자가 종료 후 `codex resume --last`로 재개하거나 새로 시작한다. Herdr 서버나 옆 패널을 중지할 필요는 없다. 이후 TUI에서는 `HERDR_ENV`, 앱에서는 `HC_TERMINAL_ID`가 Codex의 셸 도구에서도 전달되는지 확인한다. UI가 Herdr 안인데 변수가 비어 있으면 환경 필터와 Codex 실행 방식을 먼저 조사한다.

### 확인과 갱신

```sh
rtk proxy herdr --version
rtk proxy herdr config check
rtk proxy herdr integration status
rtk proxy herdr server reload-config # 실행 중인 서버에 설정 반영

# Herdr 패널 안에서만 1이 출력되는지 확인
rtk proxy printenv HERDR_ENV
```

현재 세션에 연결되어 있다면 메뉴의 `reload config`로 클라이언트 키 설정도 다시 읽을 수 있다. 서버를 중지하거나 기존 패널을 닫을 필요는 없다.

Herdr 갱신은 설치 방식에 맞춘다. Homebrew에서는 `brew update` 후 `brew upgrade herdr`, 공식 설치 스크립트로 설치했다면 `herdr update`를 사용한다. 갱신 후 `./setup/herdr.sh`를 다시 실행하면 설치된 버전의 공식 Markdown과 연동을 갱신한다. 설치와 설정 병합만으로 셸이나 tmux를 자동 실행하지는 않는다.

## RTK와 Serena 전역 설치

`uv`, Python 3, 해당 agent CLI가 설치되어 있어야 한다. RTK와 Serena만 설정하려면:

```sh
./setup/rtk.sh                 # 최신 RTK + Codex/Claude native hook
./setup/serena.sh              # uv tool install --upgrade serena-agent + MCP/hook 병합
# 한 클라이언트만 선택: 각 스크립트 뒤에 codex 또는 claude
```

`codex.sh`와 `claude-code.sh`도 위 두 스크립트를 호출한다. RTK는 Homebrew로 설치한 경우 `brew update`와 `brew upgrade rtk`, 그 외에는 공식 설치 스크립트를 사용한다. Serena는 `uv tool install --upgrade serena-agent`로 설치하거나 갱신한다. 실행 시점의 안정 버전을 사용하며, 2026-11-17 확인 버전은 RTK 1.2.0, Serena 2.1.0이다.

일반적인 수동 설치:

```sh
# macOS (Homebrew)
brew install rtk
# 기존 설치 갱신
brew update
brew upgrade rtk

# Linux 등 공식 설치 스크립트
curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/master/install.sh -o /tmp/rtk-install.sh
sh /tmp/rtk-install.sh

uv tool install serena-agent
rtk init -g --codex
rtk init -g --auto-patch     # Claude; --codex와 --auto-patch는 함께 쓰지 않는다
codex mcp add serena -- serena start-mcp-server --context codex --project-from-cwd --open-web-dashboard false
claude mcp add --scope user serena -- serena start-mcp-server --context claude-code --project-from-cwd --open-web-dashboard false
```

MCP 등록 명령만으로 Serena hook이 설치되지는 않는다. `./setup/serena.sh`를 실행하면 아래 구성을 병합한다. 이미 설치된 Serena도 최신 버전으로 갱신하므로, 갱신 없이 hook만 다시 적용하려면 `python3 setup/configure-agent-hooks.py all`을 실행한다.

### 전역 설정과 hook 공존

| 대상 | 설정 파일 |
|------|-----------|
| Codex RTK 지침 | `~/.codex/RTK.md`, `~/.codex/AGENTS.md` |
| Codex MCP | `~/.codex/config.toml`의 `mcp_servers.serena` |
| Codex hook | `~/.codex/hooks.json` |
| Claude RTK 지침 | `~/.claude/RTK.md`, `~/.claude/CLAUDE.md` |
| Claude MCP | `~/.claude.json`의 사용자 범위 `mcpServers.serena` |
| Claude hook | `~/.claude/settings.json` |

`configure-agent-hooks.py`는 실행 파일을 자동 탐지해 절대 경로로 저장한다. GUI나 제한된 PATH에서도 hook과 MCP 실행 파일을 찾을 수 있다. Codex MCP는 공식 `codex mcp add`, Claude MCP는 사용자 범위 JSON 병합을 사용한다. 기존 전역 파일은 `~/.local/state/agent-setup/<timestamp>/`에 백업하며, 관리 대상 RTK/Serena hook만 교체하고 다른 hook과 설정은 보존한다. 재실행해도 관리 대상 hook은 중복되지 않는다.

| 이벤트 | Codex | Claude Code |
|--------|-------|-------------|
| `PreToolUse: Bash` | `rtk hook codex` + Serena `remind` | `rtk hook claude` + Serena `remind` |
| `PreToolUse: Read/Grep/Glob` | — | Serena `remind` |
| `PreToolUse: Serena MCP` | `plan-guard` 한 번 | `auto-approve` (클라이언트의 허용 모드에 따름) |
| `PostToolUse: Serena MCP` | `reset` | `reset` |
| `SessionStart: startup/resume` | `activate` | `activate` |
| `UserPromptSubmit` | `plan-context` | — |
| `SessionEnd` | `cleanup` | `cleanup` |

RTK는 셸 명령 rewrite를 담당하고 Serena는 reminder와 plan 제한을 담당한다. Serena 2.1.0의 reminder parser는 `rtk grep`, `rtk proxy rg` 같은 RTK prefix를 해석하지 못해 해당 명령을 검색 횟수에 집계하지 않는다. 원래 검색 명령과 Claude의 Read/Grep/Glob은 집계되며, plan guard와 reset은 별도로 동작한다. Bash hook은 같은 그룹에 등록하며, Serena MCP에는 별도 matcher를 사용한다. 이미지 예시의 중복 `plan-guard`와 머신별 다른 hook은 추가하지 않는다. 이전 `rtk-rewrite.sh` 등록도 native hook으로 교체한다. Codex hook의 Serena timeout은 기본 5초, `SessionEnd`는 지원 범위에 맞춰 3초다. `SessionEnd` 사용에는 Codex 0.145.0 이상이 필요하다.

전역 설정 후 Codex와 Claude Code를 재시작한다. Codex에서는 `/hooks`로 로드 상태를, 두 클라이언트에서는 `/mcp`로 Serena 연결을 확인한다. 프로젝트 hook에 대한 trust 요청이 있으면 해당 클라이언트에서 검토한다.

MCP 실행 인자에 `--open-web-dashboard false`를 지정해 Serena 시작 때 대시보드 창이 자동으로 열리지 않게 한다. 대시보드 서버는 유지되므로 필요하면 표시된 로컬 주소로 직접 접속할 수 있다. 인터페이스를 기본 브라우저로 고정하고 자동 열기도 끄려면 전역 설정 파일 `~/.serena/serena_config.yml`에 다음을 설정한다. `web_dashboard_interface`는 전역 설정 항목이며 `.serena/project.yml`에서 프로젝트별로 지정할 수 있는 항목은 아니다.

```yaml
web_dashboard_interface: browser
web_dashboard_open_on_launch: false
```

### 검증과 문제 해결

```sh
rtk --version
uv tool list
serena-hooks --help
codex mcp get serena
claude mcp get serena
```

회사 인증서 환경에서 uv가 `UnknownIssuer`로 실패하면 시스템 인증서가 신뢰되도록 구성한 후 `UV_SYSTEM_CERTS=true ./setup/serena.sh`를 사용할 수 있다. 이는 일반 설치에 필수인 옵션은 아니다.

일반 명령으로 `rtk`를 직접 실행할 때는 PATH에 설치 디렉터리가 필요하다. Codex의 `shell_environment_policy.inherit = "core"` 환경에서 찾지 못하면 RTK 설치 디렉터리를 해당 정책의 PATH에 추가하거나, 실행 가능한 절대 경로를 사용한다. 스크립트가 등록하는 hook과 MCP는 절대 경로를 사용한다. `rtk.sh codex`는 기존 설치 방식과 같이 `/usr/local/bin/rtk` symlink 생성을 시도한다. 권한이 없고 대화형 sudo도 사용할 수 없으면 복구 명령을 출력한다.

공식 참고: [RTK quick start](https://www.rtk-ai.app/docs/getting-started/quick-start/), [Serena client 설정](https://github.com/oraios/serena/blob/main/docs/02-usage/030_clients.md).

## 발표자료 도구

저장소의 `presentation-templates`는 시안과 서식을, `presentation-slidev`는 PDF 제작을 담당한다. 문구 검수에는 `humanizer`를 사용한다. Codex와 Claude Code, Antigravity CLI의 전체 셋업은 이 세 스킬을 복사한다. Antigravity 데스크톱과 기존 환경에서는 아래 명령으로 발표자료 관련 스킬만 설치할 수 있다.

### 기존 환경에 스킬 복사

macOS와 WSL·Linux에서 저장소 루트로 이동한 뒤 사용할 클라이언트의 설치 줄을 선택한다. WSL에서 실행하는 클라이언트는 WSL 안에 설치한다. 같은 이름의 파일은 저장소 버전으로 갱신되므로 개인 수정본은 먼저 보관한다.

```sh
install_presentation_skills() {
  mkdir -p "$1" || return 1
  for skill in presentation-templates presentation-slidev humanizer; do
    mkdir -p "$1/$skill" || return 1
    cp -R "skills/$skill/." "$1/$skill/" || return 1
    test -s "$1/$skill/SKILL.md" || return 1
  done
  test -s "$1/presentation-templates/assets/pptx/architecture.pptx"
}

install_presentation_skills "${CODEX_HOME:-$HOME/.codex}/skills"
install_presentation_skills "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
install_presentation_skills "${ANTIGRAVITY_CLI_CONFIG_DIR:-$HOME/.gemini/config}/skills"
install_presentation_skills "$HOME/.gemini/antigravity/skills"
```

이전 `dark-theme-pdf` 스킬을 사용했다면 새 설치본의 `assets/slidev/legacy-dark-magenta/`를 확인한 뒤 기존 스킬 폴더를 검색 경로 밖으로 옮긴다. [HTML 시안](../skills/presentation-templates/assets/preview.html)과 [PPTX 예시](../skills/presentation-templates/assets/pptx/architecture.pptx)는 바로 열 수 있다.

### Slidev와 공식 PPTX 스킬

번들 스타터의 Node.js 요구 버전은 22.22.0 이상이다. 기존 덱에서는 프로젝트 로컬 의존성과 잠금 파일을 따른다. 아래 명령은 전역 Slidev와 Anthropic의 공식 PPTX 스킬을 설치한다. RTK를 설치하지 않은 환경에서는 명령 앞의 `rtk proxy`를 생략한다.

```sh
rtk proxy npm install -g @slidev/cli@latest
rtk proxy slidev --version
rtk proxy npx --yes skills add anthropics/skills --skill pptx -g -a codex claude-code -y --no-telemetry
```

위 명령은 공식 `pptx` 패키지를 `~/.agents/skills/pptx`에 놓는다. Antigravity CLI와 데스크톱에서 이 패키지를 처음 연결하려면 아래 명령을 사용한다. 이미 같은 이름의 설치본이 있으면 대상부터 확인한다.

```sh
agy_skills="${ANTIGRAVITY_CLI_CONFIG_DIR:-$HOME/.gemini/config}/skills"
rtk proxy mkdir -p "$agy_skills" "$HOME/.gemini/antigravity/skills"
for target in "$agy_skills/pptx" "$HOME/.gemini/antigravity/skills/pptx"; do
  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    rtk proxy ln -s "$HOME/.agents/skills/pptx" "$target"
  fi
  test -s "$target/SKILL.md" || echo "설치 경로 확인 필요 $target"
done
```

`presentation-slidev`와 `presentation-templates`는 이 저장소에서 관리하며 클라이언트 셋업에서 복사한다. WSL·Linux의 기존 클라이언트에 스킬만 설치할 때는 [스킬 복사와 스타터 실행](../skills/presentation-templates/references/platforms.md)을 참고한다. 출력과 호환성은 [공식 Slidev 문서](https://sli.dev/guide/exporting)와 [Anthropic PPTX 스킬](https://github.com/anthropics/skills/tree/main/skills/pptx)을 참고한다.

macOS의 LibreOffice로 PPTX를 PDF로 미리볼 때 한글이 네모로 나오면 `pdffonts`로 대체 글꼴을 확인한다. 원본 PPTX에 지정 서체와 한글 텍스트가 있다면, 해당 서체가 설치된 디렉터리를 포함하는 Fontconfig 설정을 렌더 명령의 `FONTCONFIG_FILE`에 지정하고 별도 임시 프로필에서 다시 확인한다.
