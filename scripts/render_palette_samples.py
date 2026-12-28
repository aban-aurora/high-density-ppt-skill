# -*- coding: utf-8 -*-
"""Step 2.1 配色方案试样工具：用同一页真实正文内容一键渲染多套梯度配色，拼成对比卡供用户选色。

用法:
    python render_palette_samples.py --spec deck_spec.json --out palette-choices.png [--themes sky_gov_red,crimson_gold,teal_coral,sage_terracotta]
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from render_deck import render_deck, resolve_spec_assets
from themes import THEMES

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def load_label_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        # Windows
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        # macOS
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        # Linux
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    ]
    for p in candidates:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def pick_sample_slide(slides: list[dict], slide_index: int | None) -> dict:
    if slide_index is not None:
        if slide_index < 0 or slide_index >= len(slides):
            raise ValueError(f"--slide-index 超出范围：0..{len(slides) - 1}，收到 {slide_index}")
        return slides[slide_index]
    # 默认跳过 cover / ending，优先抽取第一页正文内容做试色（色系差异更直观）
    for s in slides:
        if s.get("layout") not in ("cover", "ending"):
            return s
    return slides[0]


def build_palette_sheet(
    spec_path: Path,
    out_png: Path,
    theme_keys: list[str],
    slide_index: int | None = None,
) -> Path:
    raw = json.loads(spec_path.read_text(encoding="utf-8-sig"))
    raw = resolve_spec_assets(raw, spec_path.parent)
    slides = raw.get("slides", [])
    if not slides:
        raise ValueError("spec 缺少 slides 数组")

    valid_keys = [tk for tk in theme_keys if tk in THEMES]
    invalid_keys = [tk for tk in theme_keys if tk not in THEMES]
    if invalid_keys:
        sys.stderr.write(
            f"[palette] 警告：已跳过未知配色 {invalid_keys}。可用配色：{', '.join(THEMES.keys())}\n"
        )
    if not valid_keys:
        raise ValueError(f"没有有效的配色 key。可用 12 套配色：{', '.join(THEMES.keys())}")

    sample_slide = dict(pick_sample_slide(slides, slide_index), page_no=1)

    thumbs: list[tuple[str, str, str, Image.Image]] = []
    with tempfile.TemporaryDirectory(prefix="ppt_pal_") as td:
        tmp_root = Path(td)
        for tk in valid_keys:
            clean_meta = {k: v for k, v in raw.get("meta", {}).items() if k != "theme_overrides"}
            clean_meta["theme"] = tk
            clean_meta["total_pages"] = 1
            sub_spec = {
                "meta": clean_meta,
                "slides": [sample_slide],
            }
            sp = tmp_root / f"{tk}.json"
            sp.write_text(json.dumps(sub_spec, ensure_ascii=False), encoding="utf-8")
            out_dir = tmp_root / tk
            rep = render_deck(sp, out_dir, pptx_out=None, strict=False)
            png_path = Path(rep["slides"][0]["png"])
            im = Image.open(png_path).convert("RGB").resize((960, 540), Image.Resampling.LANCZOS)
            thumbs.append((tk, THEMES[tk]["name"], THEMES[tk].get("scene", ""), im))

    cols = 2 if len(thumbs) > 1 else 1
    rows = (len(thumbs) + cols - 1) // cols
    tw, th = 960, 540
    header_h = 54
    gap = 28
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * (th + header_h) + (rows + 1) * gap), "#E6ECF5")
    draw = ImageDraw.Draw(canvas)
    f_title = load_label_font(22)
    f_sub = load_label_font(16)

    for idx, (tk, name, scene, im) in enumerate(thumbs):
        r, c = divmod(idx, cols)
        x = gap + c * (tw + gap)
        y = gap + r * (th + header_h + gap)
        draw.rounded_rectangle([x, y, x + tw, y + header_h - 6], radius=8, fill="#FFFFFF", outline="#CBD7E8", width=2)
        badge_col = THEMES[tk]["deep"]
        draw.rounded_rectangle([x + 12, y + 9, x + 52, y + header_h - 15], radius=6, fill=badge_col)
        draw.text((x + 32, y + (header_h - 6) // 2), chr(65 + idx), font=f_title, fill="#FFFFFF", anchor="mm")
        draw.text((x + 66, y + (header_h - 6) // 2), f"{name}  ({tk})", font=f_title, fill="#16253C", anchor="lm")
        if scene:
            draw.text((x + tw - 16, y + (header_h - 6) // 2), scene[:24], font=f_sub, fill="#55667E", anchor="rm")
        canvas.paste(im, (x, y + header_h))

    out_png.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_png)
    return out_png


def main() -> int:
    parser = argparse.ArgumentParser(description="生成多套配色试样对比图（Step 2.1 选色门禁，支持 12 套配色）")
    parser.add_argument("--spec", required=True, type=Path, help="输入 deck-spec.json")
    parser.add_argument("--out", required=True, type=Path, help="输出对比图 PNG 路径")
    parser.add_argument(
        "--themes",
        default="sky_gov_red,sage_terracotta,crimson_gold,obsidian_gold",
        help="逗号分隔的配色 key 列表（共 12 套可选）",
    )
    parser.add_argument(
        "--slide-index",
        type=int,
        default=None,
        help="抽取第几页做配色试样（默认自动跳过封面抽第 1 页正文）",
    )
    args = parser.parse_args()

    keys = [k.strip() for k in args.themes.split(",") if k.strip()]
    saved = build_palette_sheet(args.spec, args.out, keys, slide_index=args.slide_index)
    print(f"SAVED: {saved.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
