# AI Agent Settings

Codex, Claude Code, Antigravity CLI 개발환경을 새 머신에서 재현하기 위한 설정 저장소.

## 핵심 목적

- 전역 agent 운영 규칙(`AGENTS.md`, `CLAUDE.md`)을 GitHub로 관리
- 직접 관리할 custom/third-party skill을 `skills/` 아래에 실제 파일로 보관
- Python 프로젝트 템플릿을 `python-project/`에 보관

이 레포 자체는 Python 프로젝트가 아니다. 루트에서 `uv init`을 하지 않는다.

## Repository 구조

```text
.
├── AGENTS.md               # Codex와 Antigravity의 전역 지침 원본
├── CLAUDE.md               # 전역 AI agent 운영 규칙 (Claude Code용)
├── README.md               # 이 파일
├── setup/
│   ├── claude-code.md      # Claude Code 셋업 가이드
│   ├── claude-code.sh      # Claude Code 자동 셋업 스크립트
│   ├── codex.sh            # Codex 자동 셋업 스크립트
│   ├── antigravity.sh      # Antigravity CLI와 전역 설정 설치
│   ├── dev-env.sh          # 개발 환경 셋업 스크립트 (shell + tmux)
│   ├── herdr.sh            # Herdr TUI, zsh·이동 키·agent 연동
│   ├── configure-herdr.py  # Herdr 설정 병합과 공식 Markdown 설치
│   ├── zshrc               # ~/.zshrc 템플릿 (dev-env.sh가 복사)
│   └── p10k.zsh            # powerlevel10k 프롬프트 설정 백업
├── skills/
│   ├── README.md
│   └── <skill-name>/
│       ├── SKILL.md
│       └── [agents/, assets/, references/, scripts/]
└── python-project/         # Python 프로젝트 템플릿
    ├── AGENTS.md
    ├── CLAUDE.md
    └── docs/
        ├── README.md
        ├── plan/
        ├── handoff/
        ├── decisions/
        ├── architecture.md     # 실제 시스템 아키텍처 (프로젝트별 작성)
        └── agentic-engineering.md
```

## Quick Start

새 머신에서 셋업할 때:

```sh
git clone <github-repo-url> agent_settings
cd agent_settings

# 1. 개발 환경 (oh-my-zsh, powerlevel10k, tmux + TPM, claude alias)
./setup/dev-env.sh

# 2. Claude Code
./setup/claude-code.sh                # 기본
./setup/claude-code.sh --with-slidev  # Slidev 포함

# 2. Codex (Claude Code 대신)
./setup/codex.sh
./setup/codex.sh --with-slidev

# 또는 Antigravity CLI만 설치 (macOS, Homebrew 필요)
./setup/antigravity.sh
```

Antigravity만 사용한다면 clone 후 `./setup/antigravity.sh`부터 실행하면 된다. 공통 셸 환경이나 Codex·Claude Code 설치는 필요 없다. [Antigravity 셋업 가이드](setup/README.md#antigravity-cli).

발표자료의 팔레트와 레이아웃을 고르거나 시안을 비교할 때는 [`presentation-templates`](skills/presentation-templates/SKILL.md)를 사용한다. PDF는 `presentation-slidev`, 편집 가능한 PowerPoint는 Anthropic `pptx`로 제작한다. [발표자료 도구 설치](setup/README.md#발표자료-도구)

`dev-env.sh`는 `~/.zshrc`, `~/.tmux.conf`, `~/.p10k.zsh`를 항상 repo 기준으로 덮어쓴다. 기존 설정이 있어도 그대로 덮어씌워진다.

`setup/codex.sh`와 `setup/claude-code.sh`는 최신 RTK와 Serena도 전역 설치한다. Claude Code 셋업은 Codex 플러그인과 Mermaid 터미널 렌더링 플러그인도 사용자 범위로 설치한다. MCP와 hook만 구성하려면 `./setup/rtk.sh` 다음 `./setup/serena.sh`를 실행한다. 기존 설정 백업, hook 공존 방식, 수동 설치는 [setup 가이드](setup/README.md#rtk와-serena-전역-설치)를 참고한다.

Codex, Claude Code, Antigravity 셋업은 라이브러리 공식 문서 조회용 Context7 MCP를 각 클라이언트의 전역 설정에 등록한다. [Context7 단독 설치](setup/README.md#context7-mcp).

Codex 셋업은 모델별 이모지와 컨텍스트 칸 게이지가 있는 Workspace statusline도 전역 설치하고 선택한다. 재시작하면 모든 프로젝트에서 사용한다. 상태줄만 설치·갱신하려면 `rtk proxy uv run setup/configure-statusline.py`를 실행한다. 표시 항목과 복구 방법은 [상태줄 가이드](setup/README.md#codex-커스텀-상태줄)를 참고한다.

Codex, Claude Code, Antigravity 셋업은 Herdr TUI와 각 CLI의 공식 연동도 설치한다. 기존 Antigravity에 Herdr를 추가하려면 `./setup/herdr.sh antigravity`를 실행한다. 새 zsh에서 `herdr`를 입력하면 프로젝트별 세션에 연결하고, 첫 터미널은 실행한 경로에서 시작한다. `prefix+h/j/k/l` 또는 `prefix+방향키`로 패널을 이동하고, `prefix+m`으로 `htop` 팝업을 연다. [Herdr 가이드](setup/README.md#herdr-터미널과-agent-연동).

스크립트는 자동화 가능한 부분만 처리한다. Claude Dashboard 플러그인 설치 등 수동 단계는 셋업 가이드 참고.

- **Claude Code 셋업 가이드**: [`setup/claude-code.md`](setup/claude-code.md)
- **setup 폴더 가이드**: [`setup/README.md`](setup/README.md)

실행 후 `source ~/.zshrc` → `tmux` 순으로 확인.

### oh-my-zsh

| 항목 | 내용 |
|------|------|
| 테마 | `powerlevel10k` — 프롬프트 스타일, 설정은 `setup/p10k.zsh` 백업 |
| `zsh-autosuggestions` | 히스토리 기반 자동완성 |
| `zsh-syntax-highlighting` | 명령어 실시간 문법 하이라이트 |
| `fzf` | 퍼지 파인더 (Ctrl+R 히스토리, Ctrl+T 파일 탐색) |
| `zoxide` | 스마트 디렉토리 이동 (`z <keyword>`) |

### tmux + TPM

| 플러그인 | 설명 |
|----------|------|
| `tmux-sensible` | 합리적인 기본값 모음 |
| `tmux-resurrect` | 세션 저장/복원 (`Ctrl+b Ctrl+s / Ctrl+r`) |
| `tmux-continuum` | 세션 자동 저장 (resurrect 연동) |
| `tmux-yank` | 드래그 선택 → 클립보드 자동 복사 |
| `dracula/tmux` | 상태바 테마 (cwd, git, CPU, RAM, 시간) |

### CLI 도구

| 도구 | 설명 |
|------|------|
| `btop` | 시스템 모니터 (CPU, 메모리, 프로세스) |
| `ncdu` | 디스크 사용량 시각화 |

## 관리하는 Skill 목록

| Skill | 설명 |
|-------|------|
| `handoff` | 세션 인계·개발자/유관부서 협의 문서. 상단 요약 → 항목별 상세, 도식 포함, `docs/handoff/` 저장 |
| `humanizer` | AI 문체 제거, 자연스러운 산문 |
| `git-commit-helper` | 커밋 메시지 작성 |
| `requirements-clarity` | 요구사항 명확화 |
| `work-plan` | 실행 Plan 작성·갱신·재개, 현재 현황과 근거 관리 |
| `agent-md-refactor` | AGENTS.md / CLAUDE.md 리팩터 |
| `skill-judge` | 스킬 검토 및 수정 |
| `lesson-learned` | 반복 실수에서 규칙 추출 |
| `writing-clearly-and-concisely` | 명확하고 간결한 글쓰기 |
| `karpathy-guidelines` | Karpathy 코딩 원칙 (과잉 구현 방지, 외과적 수정) |
| `packet-review` | frozen packet의 계획 정합성·코드 품질 통합 리뷰 (대형 packet은 범위 분할 병렬 리뷰) |
| `decision-record` | 장기 기술 결정을 ADR로 기록 (산출물은 각 프로젝트 `docs/decisions/`) |
| `structured-prompt-template` | provider-neutral XML 스타일 Jinja2 system prompt 설계·검증 |
| `presentation-slidev` | Slidev로 발표자료 작성 및 반복 수정 (학위논문/사이드 프로젝트) |
| `presentation-templates` | 발표자료 팔레트·레이아웃, HTML 비교 시안, Slidev·PPTX 스타터 |
| `architecture-docs` | Markdown 아키텍처 작성·현행화·정합성 검토, ASCII/Mermaid 선택, 필요시 상세 문서 분리 |
| `mermaid-diagrams` | Mermaid 다이어그램 작성·편집 및 Markdown 일괄 렌더링 검증 |
| `excalidraw` | 러프 스케치 다이어그램 |
| `code-review` | diff 기준 코드 리뷰 (버그, 타입, 스타일, 보안). Claude Code 내장(`/code-review`), Codex는 custom skill |
| `deep-research` | 멀티 소스 fan-out 리서치 → 사실 검증 → 인용 포함 리포트. Claude Code 내장(`/deep-research`), Codex는 custom skill |

## Skill 관리 원칙

`skills/`에는 직접 관리할 custom/third-party skill만 둔다. 공식 system skill이나 공식 플러그인에서 다시 설치할 수 있는 범용 skill은 보관하지 않는다.

직접 관리하는 스킬·지침은 다음 순서로 갱신한다.

1. 이 저장소의 `skills/`와 관련 지침·프로젝트 템플릿을 먼저 수정한다. 새 스킬은 관리 목록과 `AGENTS.md`·`CLAUDE.md`에도 등록한다.
2. 형식·참조·대표 작업의 동작을 확인한다. 외부 원본의 변경은 의미·권한·로컬 규칙을 보존하는 범위에서 선별 반영한다.
3. Codex·Claude·Antigravity 전역 설치본에 반영한다. Claude의 `code-review`·`deep-research` 제외와 클라이언트별 설치 경로를 유지한다.
4. 공유가 필요한 프로젝트의 스킬·지침을 맞춘다. 프로젝트 고유 정책을 보존하고, Codex에서 전역본을 쓰기 위해 프로젝트본을 비활성화한 경우 새 스킬도 같은 정책을 적용한다.
5. 변경과 검증 결과를 확인하고 승인된 범위에서 로컬 commit한다.

## Python 프로젝트 템플릿

새 Python 프로젝트에 이 구조를 복사해서 사용한다.

```sh
cp -R python-project/. <target-python-project>/
```

복사 후 해당 프로젝트에 맞게 `AGENTS.md`, `CLAUDE.md`, `docs/` 내용을 수정한다.
