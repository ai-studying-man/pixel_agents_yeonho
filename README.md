<h1 align="center">
    <a href="https://github.com/ai-studying-man/pixel_agents_yeonho">
        <img src="webview-ui/public/banner.png" alt="Pixel Agents">
    </a>
</h1>

<h2 align="center" style="padding-bottom: 20px;">
  AI 에이전트가 실제로 일하는 모습을 픽셀 지휘통제실에서 보여주는 인터페이스
</h2>

<div align="center" style="margin-top: 25px;">

[![version](https://img.shields.io/endpoint?url=https%3A%2F%2Fgist.githubusercontent.com%2Fpablodelucca%2F3cd28398fa4a2c0a636e1d51d41aee39%2Fraw%2Fversion.json)](https://github.com/pixel-agents-hq/pixel-agents/releases)
[![marketplaces](https://img.shields.io/endpoint?url=https%3A%2F%2Fgist.githubusercontent.com%2Fpablodelucca%2F3cd28398fa4a2c0a636e1d51d41aee39%2Fraw%2Finstalls.json)](https://marketplace.visualstudio.com/items?itemName=pablodelucca.pixel-agents)
[![stars](https://img.shields.io/github/stars/pixel-agents-hq/pixel-agents?logo=github&color=0183ff&style=flat)](https://github.com/pixel-agents-hq/pixel-agents/stargazers)
[![license](https://img.shields.io/github/license/pixel-agents-hq/pixel-agents?color=0183ff&style=flat)](https://github.com/pixel-agents-hq/pixel-agents/blob/main/LICENSE)
[![good first issues](https://img.shields.io/github/issues/pixel-agents-hq/pixel-agents/good%20first%20issue?color=7057ff&label=good%20first%20issues)](https://github.com/pixel-agents-hq/pixel-agents/issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22)

</div>

<div align="center">
<a href="https://marketplace.visualstudio.com/items?itemName=pablodelucca.pixel-agents">VS Code 마켓플레이스</a> • <a href="https://github.com/pixel-agents-hq/pixel-agents/discussions">토론</a> • <a href="https://github.com/pixel-agents-hq/pixel-agents/issues">이슈</a> • <a href="CONTRIBUTING.md">기여 안내</a> • <a href="CHANGELOG.md">변경 기록</a>
</div>

<br/>

이 저장소는 원본 [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents)를 기반으로, **AI 교육 운영 Multi-Agent System**을 대한민국 군 지휘통제실 콘셉트로 커스터마이징한 버전입니다.

Pixel Agents는 여러 AI 에이전트를 눈으로 보고 관리할 수 있게 만드는 인터페이스입니다. 각 에이전트는 픽셀 아트 오피스 안의 캐릭터가 되며, 걷고, 자리에 앉고, 문서를 읽고, 타이핑하고, 승인을 기다리는 식으로 현재 상태를 시각적으로 표현합니다.

이 커스터마이징 버전의 핵심은 세 명의 AI 참모진입니다.

- **정 대령**: Supervisor. 전체 지휘, 업무 분배, 최종 검토를 담당합니다.
- **김 소령**: Content Agent. 교육 콘텐츠, 홍보물, 교재 초안 작성을 담당합니다.
- **정 대위**: Operation Agent. 일정, 교육장, 예산, 견적 확인을 담당합니다.

![Pixel Agents screenshot](webview-ui/public/Screenshot.jpg)

## AI 교육 운영 Command Center Demo

아래 데모는 회의록 입력부터 Task 자동 생성, Supervisor의 업무 분배, Content/Operation Agent의 수행, Task Board 진행, 최종 완료 배너까지 이어지는 13초 루프 애니메이션입니다.

<p align="center">
  <img src="docs/media/pixel-agents-command-center-demo.gif" alt="AI 교육 운영 Multi-Agent System 데모 애니메이션" width="1000">
</p>

MP4 버전: [pixel-agents-command-center-demo.mp4](docs/media/pixel-agents-command-center-demo.mp4)

## 주요 기능

- **에이전트 1명 = 캐릭터 1명**: 각 AI 에이전트를 독립된 픽셀 캐릭터로 표시합니다.
- **실시간 업무 상태 추적**: 읽기, 작성, 명령 실행, 대기 등 실제 작업 상태에 따라 캐릭터 애니메이션이 바뀝니다.
- **대한민국 군 지휘통제실 테마**: Army Green, Olive, Navy, Gold 색상과 군복/계급장 모티브를 적용했습니다.
- **Supervisor 중심 구조**: 정 대령이 중앙에서 전체 프로젝트 상태와 Task Board를 관리합니다.
- **말풍선 시스템**: 각 에이전트가 현재 수행 중인 업무를 짧은 한국어 문장으로 보여줍니다.
- **Task Board**: `TODO`, `IN_PROGRESS`, `REVIEW`, `DONE` 단계로 업무 진행 상황을 시각화합니다.
- **Office Layout Editor**: 바닥, 벽, 가구를 편집해 원하는 지휘통제실 화면을 구성할 수 있습니다.
- **외부 에셋 디렉터리**: 커스텀 캐릭터와 가구 에셋을 별도 폴더에서 불러올 수 있습니다.
- **하위 에이전트 시각화**: Task 도구로 생성된 sub-agent를 부모 에이전트와 연결된 별도 캐릭터로 표시합니다.

<p align="center">
  <img src="webview-ui/public/assets/characters/ai_education_agents.png" alt="정 대령, 김 소령, 정 대위 픽셀 캐릭터 스프라이트" width="448" height="192" style="image-rendering: pixelated;">
</p>

## 실행 요구사항

- VS Code 1.105.0 이상
- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) 설치 및 설정
- 지원 플랫폼: Windows, Linux, macOS

> 현재 원본 런타임은 Claude Code Hooks를 기준으로 구현되어 있습니다. Codex 구동을 위해서는 별도 `codexProvider`와 Codex 세션 JSONL 파서/런처 분리가 필요합니다.

## 시작하기

확장 프로그램으로 바로 사용하려면 [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=pablodelucca.pixel-agents)에서 Pixel Agents를 설치하면 됩니다. 소스 코드를 수정하거나 이 커스터마이징 버전을 개발하려면 아래 절차를 사용합니다.

### 소스에서 설치

```bash
git clone https://github.com/pixel-agents-hq/pixel-agents.git
cd pixel-agents
npm install      # npm workspaces installs root + server + webview-ui in one shot
npm run build
```

그 다음 VS Code에서 **F5**를 눌러 Extension Development Host를 실행합니다.

Standalone CLI를 로컬에서 실행하려면 아래 명령을 사용합니다.

```bash
node dist/cli.js                 # or npx pixel-agents [--port 3100] after publish
```

Fastify 서버가 시작되고, 브라우저 SPA가 `http://localhost:3100`에서 열립니다. VS Code 확장과 standalone CLI는 같은 `~/.pixel-agents/` 네임스페이스에서 hooks와 layout을 공유할 수 있습니다.

### Browser Preview 및 Hosted Reports

webview의 브라우저 프리뷰 버전은 VS Code 확장 빌드와 분리해서 Vercel 배포용으로 준비할 수 있습니다.

```bash
npm run test
npm run e2e
npm run e2e -- --attach-videos-on-success
npm run vercel:prepare
```

전체 Vercel 산출물을 준비하지 않고 Allure 리포트만 로컬에서 보고 싶다면 `npm run test:report`를 별도로 실행합니다.

Vercel 산출물은 standalone webview를 `/webview/`에, Linux Allure 리포트를 `/reports/allure/`에 제공합니다. GitHub Actions 배포 작업에는 `VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID` secret이 필요합니다.

### 사용 방법

1. **Pixel Agents** 패널을 엽니다. 패널은 터미널과 같은 하단 영역에 표시됩니다.
2. **+ Agent**를 눌러 새 Claude Code 터미널과 캐릭터를 생성합니다.
3. Claude로 작업을 시작하면 캐릭터가 실시간으로 읽기, 타이핑, 대기 상태를 표현합니다.
4. 캐릭터를 클릭해 선택하고, 좌석을 클릭해 배치 위치를 바꿀 수 있습니다.
5. **Layout**을 열어 지휘통제실의 바닥, 벽, 가구, 책상 배치를 커스터마이징합니다.

## Layout Editor

내장 에디터로 오피스 화면을 직접 구성할 수 있습니다.

- **Floor**: HSB 기반 바닥 색상 제어
- **Walls**: 자동 타일링 벽과 색상 커스터마이징
- **Tools**: 선택, 페인트, 지우개, 배치, eyedropper, pick
- **Undo/Redo**: Ctrl+Z / Ctrl+Y 기반 50단계 되돌리기
- **Export/Import**: Settings modal에서 JSON layout 공유

그리드는 최대 64×64 타일까지 확장할 수 있습니다. 현재 그리드 바깥의 ghost border를 클릭하면 크기가 커집니다.

### Office Assets

오피스 에셋은 `webview-ui/public/assets/` 아래에 포함되어 있습니다. 가구, 바닥, 벽 에셋을 별도 구매하거나 가져오지 않아도 기본 실행이 가능합니다.

각 가구는 `assets/furniture/` 아래의 개별 폴더에 있고, `manifest.json`에서 sprite, rotation group, on/off state, animation frame을 정의합니다. 바닥 타일은 `assets/floors/`, 벽 타일 세트는 `assets/walls/`에 있습니다. 이 구조 덕분에 코드 수정 없이 에셋을 추가하거나 교체할 수 있습니다.

새 가구를 추가하려면 `webview-ui/public/assets/furniture/` 아래에 PNG sprite와 `manifest.json`을 가진 폴더를 만들고 다시 빌드합니다. `scripts/asset-manager.html`은 manifest를 만들고 편집할 수 있는 시각적 도구입니다.

외부 폴더의 가구를 사용하려면 Settings에서 **Add Asset Directory**를 선택합니다. manifest 형식과 외부 asset pack 사용법은 [docs/external-assets.md](docs/external-assets.md)를 참고하세요.

원본 캐릭터는 [JIK-A-4, Metro City](https://jik-a-4.itch.io/metrocity-free-topdown-character-pack)의 작업을 기반으로 합니다. 이 fork에서는 정 대령, 김 소령, 정 대위 캐릭터를 별도 군 지휘통제실 콘셉트로 교체했습니다.

## 동작 방식

Pixel Agents는 두 가지 감지 경로를 사용합니다.

- **Hooks mode**: Claude Code의 공식 Hooks API가 `SessionStart`, `PreToolUse`, `Notification`, `Stop` 같은 이벤트를 로컬 Fastify 서버의 `POST /api/hooks/:providerId`로 전송합니다. 빠르고 신뢰도가 높은 경로입니다. 서버 정보는 `~/.pixel-agents/server.json`에서 찾습니다.
- **Heuristic mode**: hooks가 설치되지 않았을 때 `~/.claude/projects/<project-hash>/<session-id>.jsonl` transcript 파일을 polling합니다.

`HookProvider.normalizeHookEvent(raw)`가 각 CLI의 hook payload를 공통 `AgentEvent`로 변환합니다. 공유 `AgentRuntime`은 `AgentEvent.kind`에 따라 `AgentStateStore`를 변경하고, broadcast layer는 해당 상태 이벤트를 active transport 위의 typed `ServerMessage`로 바꿉니다.

webview는 Canvas 2D 기반 game loop, BFS pathfinding, character state machine을 사용합니다. 캐릭터는 idle, walk, type, read 같은 상태로 움직이며, game state는 React 밖의 imperative `OfficeState` 클래스가 관리합니다. React 컴포넌트는 렌더링 시점에 이 상태를 읽지만 직접 소유하지 않습니다.

Claude Code 자체를 수정할 필요는 없습니다. Pixel Agents는 에이전트의 동작을 관찰하고 시각화하는 방식으로 동작합니다.

## 기술 스택

이 저장소는 npm workspaces 기반의 4개 패키지 monorepo입니다.

- **`core/`**: TypeScript protocol과 interface. AsyncAPI 3.0 contract, `HookProvider`, `MessageTransport`, `StateAdapter`를 포함합니다.
- **`server/`**: Fastify v5 기반 HTTP/WebSocket 서버와 Vitest 테스트. `AgentRuntime`, `AgentStateStore`, `SessionRouter`, `DismissalTracker`, file watching, transcript parsing, provider를 담당합니다.
- **`adapters/vscode/`**: VS Code Extension API 어댑터. `core/`와 `server/`를 조합해 VS Code 패널에서 실행합니다.
- **`webview-ui/`**: React 19, Vite, Canvas 2D 기반 UI. VS Code에서는 `PostMessageTransport`, 브라우저에서는 `WebSocketTransport`를 사용합니다.

빌드는 esbuild와 Vite를 사용합니다. 테스트는 Vitest와 Playwright 기반 e2e를 사용합니다.

## 알려진 한계

- **Agent-terminal sync**: Claude Code 터미널 인스턴스와 캐릭터 연결은 아직 완전히 견고하지 않습니다. 터미널을 빠르게 열고 닫거나 복원할 때 desync가 발생할 수 있습니다.
- **Heuristic 기반 상태 감지**: Claude Code의 JSONL transcript는 에이전트가 사용자 입력을 기다리는지, turn을 끝냈는지 명확한 신호를 항상 제공하지 않습니다. 현재는 idle timer와 turn-duration 이벤트 기반 heuristic을 사용합니다.
- **Codex 전환 작업 필요**: 현재 `AgentRuntime` 연결, hook 설치, launch command 일부가 `claudeProvider`에 직접 연결되어 있습니다. Codex 구동을 위해서는 provider registry와 Codex session parser를 분리해야 합니다.
- **Linux/macOS 실행 팁**: 폴더를 열지 않은 상태에서 VS Code를 실행하면 에이전트가 home directory에서 시작됩니다. 이 경우 Claude session은 home directory 기준의 `~/.claude/projects/` 아래에서 추적됩니다.

## 문제 해결

에이전트가 idle에 멈춰 있거나 캐릭터가 생성되지 않는다면 아래를 확인하세요.

1. **Debug View**: Pixel Agents 패널의 Settings에서 **Debug View**를 켭니다. 에이전트별 JSONL 파일 상태, parsed line 수, 마지막 데이터 timestamp, 파일 경로를 확인할 수 있습니다. "JSONL not found"가 보이면 확장이 session 파일을 찾지 못한 상태입니다.
2. **Debug Console**: 소스에서 실행 중이라면 VS Code의 **View > Debug Console**을 열고 `[Pixel Agents]` 로그를 검색합니다. project directory resolution, JSONL polling, path encoding mismatch, 알 수 없는 JSONL record type 등을 확인할 수 있습니다.

## 앞으로의 방향

장기 목표는 AI 에이전트를 Sims처럼 보고 관리하되, 실제 산출물이 만들어지는 인터페이스입니다.

- **캐릭터로 표현되는 에이전트**: 각 에이전트의 역할, 상태, context 사용량, 도구 사용을 한눈에 볼 수 있습니다.
- **책상 = 디렉터리**: 에이전트를 특정 책상으로 옮겨 project나 working directory를 할당할 수 있습니다.
- **오피스 = 프로젝트**: 벽면 Kanban board에서 idle agent가 다음 task를 가져갈 수 있습니다.
- **깊은 inspection**: 에이전트를 클릭해 model, branch, system prompt, 작업 기록을 확인하고 중단하거나 redirect할 수 있습니다.
- **Token health bar**: rate limit과 context window를 게임식 status로 시각화할 수 있습니다.
- **완전한 커스터마이징**: 캐릭터 sprite, theme, office asset을 직접 업로드할 수 있습니다.

이를 위해 구조는 계속 모듈화되어야 합니다.

- **Platform-agnostic**: 현재는 VS Code extension이지만 Electron app, web app 등 다른 host로 확장할 수 있어야 합니다.
- **Agent-agnostic**: 현재는 Claude Code 중심이지만 Codex, OpenCode, Gemini, Cursor, Copilot 등을 provider adapter로 지원할 수 있어야 합니다.
- **Theme-agnostic**: 커뮤니티가 만든 asset, skin, theme를 쉽게 적용할 수 있어야 합니다.

## 커뮤니티 및 기여

버그 신고와 기능 요청은 [Issues](https://github.com/pixel-agents-hq/pixel-agents/issues)를 사용하세요. 질문과 토론은 [Discussions](https://github.com/pixel-agents-hq/pixel-agents/discussions)를 이용하면 됩니다.

기여 방법은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.

참여 전 [Code of Conduct](CODE_OF_CONDUCT.md)를 읽어 주세요.

## 원본 프로젝트 후원

원본 Pixel Agents가 유용하다면 원저자의 개발을 후원할 수 있습니다.

<a href="https://github.com/sponsors/pablodelucca">
  <img src="https://img.shields.io/badge/Sponsor-GitHub-ea4aaa?logo=github" alt="GitHub Sponsors">
</a>
<a href="https://ko-fi.com/pablodelucca">
  <img src="https://img.shields.io/badge/Support-Ko--fi-ff5e5b?logo=ko-fi" alt="Ko-fi">
</a>

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=pixel-agents-hq/pixel-agents&type=Date)](https://www.star-history.com/?repos=pixel-agents-hq%2Fpixel-agents&type=date&legend=bottom-right)

## 라이선스

이 프로젝트는 [MIT License](LICENSE)를 따릅니다.
