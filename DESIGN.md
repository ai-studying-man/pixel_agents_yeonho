# Pixel Agents Command Center Design System

## 1. Product Context

Pixel Agents is customized as a Korean military command center for Defense Acquisition Program Administration training operations. The interface should read as a live command room where a supervisor and two staff agents coordinate tasks in real time.

## 2. Design Principles

- Command first: supervisor status, agent roles, and task progress must be visible without opening a modal.
- Military motif, not parody: use restrained army green, olive, khaki, navy, brass, and tactical paneling.
- Pixel native: preserve 16-bit pixel-art edges, square corners, hard shadows, tile rhythm, and bitmap typography.
- Korean readable: Korean labels must stay short, high-contrast, and avoid clipping in compact overlays.

## 3. Tokens

Colors:

- `command-bg`: `#111811`
- `command-bg-deep`: `#0a100b`
- `command-panel`: `#1c2619`
- `command-panel-2`: `#26331f`
- `command-border`: `#6f7a49`
- `command-border-soft`: `#394529`
- `army-green`: `#314523`
- `olive`: `#556b2f`
- `khaki`: `#8a7a45`
- `brass`: `#d7b35a`
- `warning-orange`: `#d88932`
- `danger-red`: `#b94636`
- `complete-green`: `#78a85a`
- `operation-navy`: `#1f3540`
- `text-strong`: `rgba(255, 247, 218, 0.96)`
- `text-muted`: `rgba(225, 216, 180, 0.7)`

Typography:

- Primary font: `FS Pixel Sans`
- Compact labels: `16px`
- Body labels: `18px` to `22px`
- Banner text: `26px` to `30px`
- All numeric progress values use tabular figures.

Spacing:

- Base unit: `4px`
- Compact panel padding: `8px`
- Standard panel padding: `12px`
- HUD gap: `8px`

Depth:

- Pixel shadow: `2px 2px 0 #050805`
- Inner command border: `inset 0 0 0 2px rgba(215, 179, 90, 0.12)`
- Vignette: dark green radial falloff, never purple or blue.

## 4. Components

Command banner:

- Top-centered, brass border, dark tactical surface.
- Text: `AI 교육 운영 프로젝트 본부`.

Agent role overlay:

- Supervisor: `정 대령`, rank `대령`, badge `★★★★★`, brass highlight.
- Content agent: `김 소령`, rank `소령`, badge `★★★`, olive highlight.
- Operation agent: `정 대위`, rank `대위`, badge `★★`, navy highlight.

Task board:

- Four fixed columns: `TODO`, `IN_PROGRESS`, `REVIEW`, `DONE`.
- Each task uses a square pixel bullet and concise Korean copy.

Status panel:

- Shows role name, rank, and current status.
- Active: green dot pulse.
- Permission/waiting: orange dot.
- Done: complete green.

## 5. Interaction States

- Active agents show current tool/status as Korean activity copy when possible.
- Waiting for input shows `승인이 필요합니다.`
- Finished waiting bubble shows `대기 중입니다.`
- Hover/selection keeps existing focus behavior and close controls.

## 6. Responsive Rules

- Desktop: command banner at top, task board bottom-left, status panel bottom-right.
- Narrow screens: HUD panels wrap and shrink without covering the center agents.
- Canvas remains interactive; HUD panels use `pointer-events: none` except existing controls.

## 7. Asset Guidance

- Character sprites remain 16-bit pixel art.
- Military role is reinforced by small canvas overlays: cap band, shoulder/rank pixels, and role-color trim.
- Actual rank insignia is simplified into pixel star groups because the character footprint is too small for full-fidelity insignia.

## 8. AI Education Agent Character Assets

Runtime sprite format:

- App runtime files: `webview-ui/public/assets/characters/char_0.png` through `char_2.png`.
- Each runtime PNG is `112x96`: 7 frames per row, 3 direction rows, `16x32` per frame.
- Design reference sheet: `webview-ui/public/assets/characters/ai_education_agents.png`.
- Reference sheet is `448x192`: 7 state columns, 3 role rows, `64x64` per cell.

Role mapping:

- `char_0.png`: 정 대령, 대령, Supervisor, army green command uniform.
- `char_1.png`: 김 소령, 소령, Content Agent, olive drab uniform with document/tablet cue.
- `char_2.png`: 정 대위, 대위, Operation Agent, navy/olive uniform with radio cue.

Character palette:

- Colonel uniform: `#2E3B26`, shadow `#1A2417`, highlight `#5E6F3A`.
- Major uniform: `#3B4A2F`, shadow `#1D2818`, highlight `#6E7F45`.
- Captain uniform: `#1E2A3A`, shadow `#111A24`, highlight `#3E536B`.
- Shared skin: `#F2C9A1`; rank/insignia gold: `#D8A928`; boots: `#111111`.

State interpretation:

- Runtime columns are mapped to the existing Pixel Agents animation pipeline.
- The visible states should read as idle/walking/reading/typing/thinking/waiting/talking even though the engine stores them as seven generic frames per direction.
