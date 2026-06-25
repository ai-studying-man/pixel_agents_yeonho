from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

try:
    import imageio.v3 as iio
except ImportError as exc:
    raise SystemExit(
        "imageio is required to write MP4. Install with: python -m pip install imageio imageio-ffmpeg"
    ) from exc


ROOT = Path(__file__).resolve().parents[1]
CHAR_SHEET = ROOT / "webview-ui" / "public" / "assets" / "characters" / "ai_education_agents.png"
FONT_CANDIDATES = [
    Path("C:/Windows/Fonts/malgun.ttf"),
    ROOT / "webview-ui" / "public" / "fonts" / "FSPixelSansUnicode-Regular.ttf",
]
FONT_PATH = next(path for path in FONT_CANDIDATES if path.exists())
OUT_DIR = ROOT / "docs" / "media"
FPS = 12
DURATION_SECONDS = 12
FRAME_COUNT = FPS * DURATION_SECONDS
GIF_FRAME_DURATION_MS = 120
W, H = 1280, 720


COLORS = {
    "bg": (16, 23, 14),
    "wall": (54, 65, 43),
    "floor": (49, 43, 32),
    "floor_line": (63, 56, 43),
    "panel": (26, 36, 24),
    "panel_dark": (12, 19, 13),
    "border": (111, 122, 73),
    "brass": (216, 169, 40),
    "text": (255, 247, 218),
    "muted": (222, 210, 168),
    "green": (89, 146, 76),
    "blue": (62, 93, 120),
    "orange": (216, 137, 50),
    "red": (174, 68, 56),
    "paper": (238, 231, 211),
    "ink": (38, 35, 30),
    "desk": (91, 62, 39),
    "desk_edge": (54, 35, 24),
}


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_PATH), size)


FONTS = {
    "title": font(34),
    "h": font(24),
    "body": font(18),
    "small": font(15),
    "tiny": font(13),
}


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    fill: tuple[int, int, int] = COLORS["text"],
    f: ImageFont.FreeTypeFont = FONTS["body"],
    anchor: str | None = None,
) -> None:
    draw.text(xy, text, font=f, fill=fill, anchor=anchor)


def rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    fill: tuple[int, int, int],
    outline: tuple[int, int, int] | None = None,
    width: int = 1,
) -> None:
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def pixel_panel(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    title: str | None = None,
    fill: tuple[int, int, int] = COLORS["panel"],
) -> None:
    x1, y1, x2, y2 = box
    rect(draw, (x1 + 4, y1 + 4, x2 + 4, y2 + 4), COLORS["panel_dark"])
    rect(draw, box, fill, COLORS["border"], 3)
    rect(draw, (x1 + 6, y1 + 6, x2 - 6, y2 - 6), fill, (58, 69, 43), 1)
    if title:
        draw_text(draw, ((x1 + x2) // 2, y1 + 16), title, COLORS["brass"], FONTS["small"], "mm")


def draw_floor(draw: ImageDraw.ImageDraw) -> None:
    rect(draw, (0, 0, W, H), COLORS["bg"])
    rect(draw, (0, 0, W, 172), COLORS["wall"])
    rect(draw, (0, 172, W, H), COLORS["floor"])
    for x in range(-80, W + 80, 48):
        draw.line((x, 172, x + 220, H), fill=COLORS["floor_line"], width=2)
        draw.line((x + 220, 172, x, H), fill=COLORS["floor_line"], width=2)
    rect(draw, (0, 168, W, 174), (34, 31, 24))
    rect(draw, (64, 48, 310, 132), (36, 47, 34), COLORS["border"], 3)
    draw_text(draw, (188, 90), "PROJECT MAP", COLORS["muted"], FONTS["small"], "mm")
    rect(draw, (962, 38, 1052, 140), (239, 235, 218), (43, 45, 38), 3)
    draw_text(draw, (1007, 74), "ROK", COLORS["ink"], FONTS["small"], "mm")


def draw_banner(draw: ImageDraw.ImageDraw, final_alpha: float) -> None:
    rect(draw, (348, 30, 932, 84), COLORS["panel_dark"], COLORS["border"], 3)
    rect(draw, (360, 40, 920, 74), (31, 50, 29))
    draw_text(draw, (640, 57), "AI 교육 운영 프로젝트 본부", COLORS["text"], FONTS["title"], "mm")
    draw_text(draw, (374, 57), "★", COLORS["brass"], FONTS["h"], "mm")
    draw_text(draw, (906, 57), "★", COLORS["brass"], FONTS["h"], "mm")
    if final_alpha > 0:
        fill = tuple(
            int(COLORS["green"][i] * final_alpha + COLORS["panel_dark"][i] * (1 - final_alpha))
            for i in range(3)
        )
        rect(draw, (380, 100, 900, 156), fill, COLORS["brass"], 3)
        draw_text(draw, (640, 128), "AI 교육 운영 계획 완료 OK", COLORS["text"], FONTS["h"], "mm")


def draw_desk(draw: ImageDraw.ImageDraw, center: tuple[int, int], size: tuple[int, int], label: str) -> None:
    cx, cy = center
    ww, hh = size
    x1, y1, x2, y2 = cx - ww // 2, cy - hh // 2, cx + ww // 2, cy + hh // 2
    rect(draw, (x1 + 7, y1 + 9, x2 + 7, y2 + 9), COLORS["desk_edge"])
    rect(draw, (x1, y1, x2, y2), COLORS["desk"], COLORS["desk_edge"], 4)
    rect(draw, (x1 + 12, y1 + 10, x2 - 12, y2 - 12), (112, 78, 49))
    rect(draw, (x1, y2 - 36, x2, y2), COLORS["panel_dark"], COLORS["border"], 2)
    draw_text(draw, (cx, y2 - 23), label, COLORS["text"], FONTS["small"], "mm")


def crop_agent(role_row: int, frame: int, scale: int = 4) -> Image.Image:
    sheet = Image.open(CHAR_SHEET).convert("RGBA")
    sprite = sheet.crop((frame * 64, role_row * 64, frame * 64 + 64, role_row * 64 + 64))
    return sprite.resize((64 * scale, 64 * scale), Image.Resampling.NEAREST)


def paste_agent(base: Image.Image, row: int, frame: int, xy: tuple[int, int], scale: int = 2) -> None:
    sprite = crop_agent(row, frame, scale)
    base.alpha_composite(sprite, xy)


def speech(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, width: int = 255) -> None:
    x, y = xy
    lines = []
    current = ""
    for token in text.split(" "):
        trial = token if not current else f"{current} {token}"
        if draw.textlength(trial, font=FONTS["small"]) > width - 34:
            lines.append(current)
            current = token
        else:
            current = trial
    if current:
        lines.append(current)
    h = 34 + len(lines) * 19
    rect(draw, (x + 4, y + 4, x + width + 4, y + h + 4), (49, 42, 34))
    rect(draw, (x, y, x + width, y + h), (250, 247, 235), (36, 36, 31), 3)
    draw.polygon([(x + 36, y + h), (x + 54, y + h), (x + 44, y + h + 17)], fill=(250, 247, 235), outline=(36, 36, 31))
    for i, line in enumerate(lines):
        draw_text(draw, (x + 18, y + 18 + i * 19), line, COLORS["ink"], FONTS["small"])


def progress_for(t: float) -> tuple[list[str], list[str], list[str], list[str]]:
    tasks = ["회의록 분석", "교재 초안 작성", "교육장 예약", "예산 검토"]
    if t < 2.3:
        return (["회의록 도착"], [], [], [])
    if t < 4.2:
        return (tasks, [], [], [])
    if t < 7.0:
        return ([], tasks[:3], [tasks[3]], [])
    if t < 9.4:
        return ([], [], tasks[:3], [tasks[3]])
    return ([], [], [], tasks)


def draw_task_board(draw: ImageDraw.ImageDraw, t: float) -> None:
    pixel_panel(draw, (85, 508, 895, 688), "TASK BOARD")
    columns = ["TODO", "IN_PROGRESS", "REVIEW", "DONE"]
    groups = progress_for(t)
    col_w = 188
    for i, title in enumerate(columns):
        x = 108 + i * col_w
        rect(draw, (x, 544, x + 170, 668), (20, 31, 21), COLORS["border"], 2)
        draw_text(draw, (x + 85, 562), f"{title} ({len(groups[i])})", COLORS["text"], FONTS["tiny"], "mm")
        for j, task in enumerate(groups[i]):
            y = 586 + j * 22
            color = COLORS["green"] if title == "DONE" else COLORS["orange"] if title == "REVIEW" else COLORS["muted"]
            rect(draw, (x + 12, y, x + 20, y + 8), color)
            draw_text(draw, (x + 28, y - 4), task, COLORS["muted"], FONTS["tiny"])


def draw_status_panel(draw: ImageDraw.ImageDraw, t: float) -> None:
    pixel_panel(draw, (922, 508, 1195, 688), "AGENT STATUS")
    rows = [
        ("정 대령", "대령", "analyzing" if t < 4.5 else "reviewing" if t > 8 else "assigning", COLORS["green"]),
        ("김 소령", "소령", "typing" if t > 5 else "waiting", COLORS["green"]),
        ("정 대위", "대위", "checking" if t > 5.5 else "waiting", COLORS["blue"]),
    ]
    for i, (name, rank, state, color) in enumerate(rows):
        y = 550 + i * 42
        rect(draw, (942, y - 12, 1178, y + 24), (20, 29, 22), (62, 72, 45), 2)
        rect(draw, (954, y - 1, 968, y + 13), color)
        draw_text(draw, (984, y - 5), f"{name} ({rank})", COLORS["text"], FONTS["small"])
        rect(draw, (1105, y - 6, 1164, y + 16), (61, 83, 53) if state != "waiting" else COLORS["orange"])
        draw_text(draw, (1134, y + 5), state, COLORS["text"], FONTS["tiny"], "mm")


def draw_document(draw: ImageDraw.ImageDraw, t: float) -> None:
    if t < 0.7:
        alpha = t / 0.7
    else:
        alpha = 1.0
    if t > 4.3:
        alpha = max(0.0, 1 - (t - 4.3) / 1.2)
    if alpha <= 0:
        return
    shade = tuple(int(220 * alpha + COLORS["desk"][i] * (1 - alpha)) for i in range(3))
    rect(draw, (590, 226, 692, 290), shade, (35, 35, 31), 3)
    draw_text(draw, (641, 246), "회의록", COLORS["ink"], FONTS["small"], "mm")
    for y in (262, 274, 286):
        draw.line((608, y, 674, y), fill=(97, 91, 80), width=2)


def draw_command_scene(t: float) -> Image.Image:
    img = Image.new("RGBA", (W, H), COLORS["bg"] + (255,))
    draw = ImageDraw.Draw(img)
    pulse = math.sin(t * math.pi * 2 / 3) * 2
    draw_floor(draw)
    draw_banner(draw, max(0, min(1, (t - 9.4) / 1.0)))

    draw_desk(draw, (640, 302), (270, 115), "정 대령  Supervisor")
    draw_desk(draw, (390, 430), (230, 100), "김 소령  Content Agent")
    draw_desk(draw, (892, 430), (230, 100), "정 대위  Operation Agent")

    rect(draw, (520, 185, 760, 248), (228, 225, 207), (27, 28, 24), 4)
    draw_text(draw, (640, 211), "전체 상황을", COLORS["ink"], FONTS["small"], "mm")
    draw_text(draw, (640, 232), "확인하고 있습니다.", COLORS["ink"], FONTS["small"], "mm")
    rect(draw, (826, 374, 890, 416), (47, 54, 55), (24, 24, 22), 3)
    rect(draw, (306, 374, 376, 418), (47, 54, 55), (24, 24, 22), 3)
    rect(draw, (888, 363, 940, 386), COLORS["paper"], (30, 31, 28), 2)

    draw_document(draw, t)

    frame = int((t * 5) % 7)
    supervisor_frame = 4 if 1.0 < t < 3.5 else 5 if t > 8 else frame
    content_frame = 3 if 5.0 < t < 9.0 else frame
    operation_frame = 5 if 5.4 < t < 9.0 else frame

    paste_agent(img, 0, supervisor_frame, (574, int(188 + pulse)), 2)
    paste_agent(img, 1, content_frame, (320, int(320 + pulse)), 2)
    paste_agent(img, 2, operation_frame, (824, int(320 - pulse)), 2)

    if t < 3.2:
        speech(draw, (430, 132), "회의 자료를 분석하고 있습니다.", 280)
    elif t < 5.2:
        speech(draw, (438, 132), "김 소령과 정 대위에게 임무를 배분합니다.", 330)
    elif t < 9.2:
        speech(draw, (238, 258), "교육 교재를 작성하고 있습니다.", 292)
        speech(draw, (878, 258), "교육장과 예산을 확인합니다.", 292)
    else:
        speech(draw, (438, 132), "완료된 계획을 최종 검토합니다.", 310)

    if 2.5 < t < 5.5:
        for i, label in enumerate(["교재", "일정", "예산"]):
            x = int(570 + i * 54 + (min(t - 2.5, 1) * 14))
            y = int(332 + math.sin(t * 5 + i) * 4)
            rect(draw, (x, y, x + 72, y + 30), COLORS["paper"], (30, 31, 28), 2)
            draw_text(draw, (x + 36, y + 15), label, COLORS["ink"], FONTS["tiny"], "mm")

    draw_task_board(draw, t)
    draw_status_panel(draw, t)
    return img


def save_outputs() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    frames = [draw_command_scene(i / FPS) for i in range(FRAME_COUNT)]
    mp4_path = OUT_DIR / "pixel-agents-command-center-demo.mp4"
    gif_path = OUT_DIR / "pixel-agents-command-center-demo.gif"

    iio.imwrite(
        mp4_path,
        [frame.convert("RGB") for frame in frames],
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=16,
    )

    gif_frames = [
        frame.resize((800, 450), Image.Resampling.NEAREST).convert("P", palette=Image.Palette.ADAPTIVE)
        for frame in frames
    ]
    gif_frames[0].save(
        gif_path,
        save_all=True,
        append_images=gif_frames[1:],
        duration=GIF_FRAME_DURATION_MS,
        loop=0,
        optimize=True,
    )
    print(f"Wrote {mp4_path}")
    print(f"Wrote {gif_path}")


if __name__ == "__main__":
    save_outputs()
