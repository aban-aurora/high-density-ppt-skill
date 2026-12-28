# -*- coding: utf-8 -*-
"""由 Chrome CDP 提取的 1920x1080 精确 DOM 布局坐标（layout-boxes.json）1:1 高保真导出原生可编辑 .pptx。

v2.3 高保真修复（对照桌面 PowerPoint/WPS 实测截图逐项消除差异）：
1. 支持 OOXML <a:alpha> 透明度（彻底解决半透明白卡变实心白块吞字）；
2. 彻底清除 PowerPoint 形状默认 3D 阴影（p:style effectRef 置 0 + shadow.inherit=False）；
3. 胶囊/徽章单行文本禁用 word_wrap 并收紧内边距（杜绝“数据说/话”“待回/填”“78.7/%”折行）；
4. 精准嵌入 3x 高清透明 SVG 图标与环形仪表盘（图标、数据环 100% 还原，同时所有文字保持原生可编辑）；
5. 推进箭头使用原生 PENTAGON / CHEVRON 形状，导语红菱形用 DIAMOND，顶栏右上斜切用 RIGHT_TRIANGLE；
6. 导语富文本 runs 分段保留朱红高亮；
7. 还原表格表头渐变与斑马纹隔行底色，卡片外框仅按常规细边绘制，顶部/左侧彩条独立叠加。
"""
from __future__ import annotations

import argparse
import base64
import html
import io
import json
import os
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Emu, Pt

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

EMU_PER_PX = 6350
PT_PER_PX = 0.5
DEFAULT_FONT = os.environ.get("PPT_FONT", "").strip() or "Microsoft YaHei"


def hex_rgb(h: str | None, fallback: str = "16253C") -> RGBColor:
    s = (h or fallback).lstrip("#")
    if len(s) != 6:
        s = fallback
    return RGBColor(int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def px_emu(v: float) -> Emu:
    return Emu(max(0, round(v * EMU_PER_PX)))


def strip_default_shadow(shp) -> None:
    """移除 PowerPoint 给新形状套用的默认投影与主题效果，保持干净现代平面质感。"""
    try:
        shp.shadow.inherit = False
    except Exception:
        pass
    el = shp._element
    style = el.find(qn("p:style"))
    if style is not None:
        eff = style.find(qn("a:effectRef"))
        if eff is not None:
            eff.set("idx", "0")
    sp_pr = el.find(qn("p:spPr"))
    if sp_pr is not None and sp_pr.find(qn("a:effectLst")) is None:
        sp_pr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))


def set_solid_fill_alpha(shp, hex_color: str, alpha: float = 1.0) -> None:
    shp.fill.solid()
    shp.fill.fore_color.rgb = hex_rgb(hex_color)
    if alpha < 0.995:
        a_val = max(1000, min(100000, round(alpha * 100000)))
        sp_pr = shp._element.find(qn("p:spPr"))
        if sp_pr is not None:
            sf = sp_pr.find(qn("a:solidFill"))
            if sf is not None:
                clr = sf.find(qn("a:srgbClr"))
                if clr is not None:
                    old = clr.find(qn("a:alpha"))
                    if old is not None:
                        clr.remove(old)
                    clr.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{a_val}"/>'))


def set_line_alpha(shp, hex_color: str, width_pt: float, alpha: float = 1.0) -> None:
    shp.line.color.rgb = hex_rgb(hex_color)
    shp.line.width = Pt(max(0.5, width_pt))
    if alpha < 0.995:
        a_val = max(1000, min(100000, round(alpha * 100000)))
        sp_pr = shp._element.find(qn("p:spPr"))
        if sp_pr is not None:
            ln = sp_pr.find(qn("a:ln"))
            if ln is not None:
                sf = ln.find(qn("a:solidFill"))
                if sf is not None:
                    clr = sf.find(qn("a:srgbClr"))
                    if clr is not None:
                        old = clr.find(qn("a:alpha"))
                        if old is not None:
                            clr.remove(old)
                        clr.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{a_val}"/>'))


def apply_font(run, font_px: float, bold: bool, color_hex: str, font_name: str = DEFAULT_FONT) -> None:
    safe_font = font_name or DEFAULT_FONT
    run.font.name = safe_font
    run.font.size = Pt(max(6.0, round(font_px * PT_PER_PX * 2) / 2))
    run.font.bold = bold
    run.font.color.rgb = hex_rgb(color_hex)
    rpr = run._r.get_or_add_rPr()
    ea = rpr.find(qn("a:ea"))
    if ea is None:
        rpr.append(parse_xml(f'<a:ea {nsdecls("a")} typeface="{html.escape(safe_font, quote=True)}"/>'))
    else:
        ea.set("typeface", safe_font)


def map_align(align_str: str) -> PP_ALIGN:
    return {
        "center": PP_ALIGN.CENTER,
        "right": PP_ALIGN.RIGHT,
        "end": PP_ALIGN.RIGHT,
    }.get((align_str or "left").lower(), PP_ALIGN.LEFT)


def add_shape_box(slide, node: dict[str, Any], shape_kind: str) -> Any:
    shape_map = {
        "rect": MSO_SHAPE.RECTANGLE,
        "grad-rect": MSO_SHAPE.RECTANGLE,
        "roundrect": MSO_SHAPE.ROUNDED_RECTANGLE,
        "grad-roundrect": MSO_SHAPE.ROUNDED_RECTANGLE,
        "roundrect-text": MSO_SHAPE.ROUNDED_RECTANGLE,
        "rect-text": MSO_SHAPE.RECTANGLE,
        "grad-circle": MSO_SHAPE.OVAL,
        "pentagon": MSO_SHAPE.PENTAGON,
        "chevron": MSO_SHAPE.CHEVRON,
        "diamond": MSO_SHAPE.DIAMOND,
    }
    shape_type = shape_map.get(shape_kind, MSO_SHAPE.RECTANGLE)
    shp = slide.shapes.add_shape(
        shape_type,
        px_emu(node["x"]),
        px_emu(node["y"]),
        px_emu(max(1.0, node["w"])),
        px_emu(max(1.0, node["h"])),
    )
    strip_default_shadow(shp)

    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
        min_dim = max(1.0, min(node["w"], node["h"]))
        adj = min(0.5, max(0.02, float(node.get("radius", 10)) / min_dim))
        try:
            shp.adjustments[0] = adj
        except Exception:
            pass
    elif shape_type in (MSO_SHAPE.PENTAGON, MSO_SHAPE.CHEVRON):
        try:
            shp.adjustments[0] = min(0.22, max(0.06, 20.0 / max(1.0, node["w"])))
        except Exception:
            pass

    gcols = node.get("gradColors")
    f_alpha = float(node.get("fillAlpha", 1.0))
    if isinstance(gcols, list) and len(gcols) >= 2 and gcols[0] and gcols[1] and gcols[0] != gcols[1]:
        shp.fill.gradient()
        shp.fill.gradient_angle = 45.0 if shape_kind == "grad-circle" else 0.0
        stops = shp.fill.gradient_stops
        stops[0].position = 0.0
        stops[0].color.rgb = hex_rgb(gcols[0])
        stops[1].position = 1.0
        stops[1].color.rgb = hex_rgb(gcols[1])
    elif node.get("fill") and f_alpha > 0.01:
        set_solid_fill_alpha(shp, node["fill"], f_alpha)
    else:
        shp.fill.background()

    bw = float(node.get("borderWidth") or 0)
    b_alpha = float(node.get("borderAlpha", 1.0))
    if bw > 0 and node.get("borderColor") and b_alpha > 0.01:
        set_line_alpha(shp, node["borderColor"], bw * PT_PER_PX, b_alpha)
    else:
        shp.line.fill.background()

    # 卡片顶部/左侧彩色强调细条（独立矩形，不再污染整卡四边描边）
    if float(node.get("borderTopWidth") or 0) > 0 and node.get("borderTopColor"):
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            px_emu(node["x"] + 2),
            px_emu(node["y"]),
            px_emu(max(1.0, node["w"] - 4)),
            px_emu(node["borderTopWidth"]),
        )
        strip_default_shadow(bar)
        bar.fill.solid()
        bar.fill.fore_color.rgb = hex_rgb(node["borderTopColor"])
        bar.line.fill.background()

    if float(node.get("borderLeftWidth") or 0) > 0 and node.get("borderLeftColor"):
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            px_emu(node["x"]),
            px_emu(node["y"] + 2),
            px_emu(node["borderLeftWidth"]),
            px_emu(max(1.0, node["h"] - 4)),
        )
        strip_default_shadow(bar)
        bar.fill.solid()
        bar.fill.fore_color.rgb = hex_rgb(node["borderLeftColor"])
        bar.line.fill.background()

    return shp


def add_text_into_frame(frame, node: dict[str, Any], is_pill: bool = False, font_name: str = DEFAULT_FONT) -> None:
    frame.clear()
    frame.word_wrap = not is_pill
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE if is_pill else MSO_ANCHOR.TOP
    if is_pill:
        frame.margin_left = px_emu(2)
        frame.margin_right = px_emu(2)
        frame.margin_top = px_emu(1)
        frame.margin_bottom = px_emu(1)
    else:
        frame.margin_left = px_emu(node.get("padLeft", 0))
        frame.margin_right = px_emu(node.get("padRight", 0))
        frame.margin_top = px_emu(node.get("padTop", 0))
        frame.margin_bottom = px_emu(node.get("padBottom", 0))

    runs_data = node.get("runs")
    if isinstance(runs_data, list) and runs_data:
        p = frame.paragraphs[0]
        p.alignment = map_align(node.get("textAlign", "center"))
        for rd in runs_data:
            r = p.add_run()
            r.text = rd.get("text", "")
            apply_font(r, float(node.get("fontSize", 18)), bool(rd.get("bold", False)), rd.get("color", node.get("color", "16253C")), font_name=font_name)
        return

    lines = (node.get("text") or "").split("\n")
    bold = int(node.get("fontWeight", 400)) >= 600
    align = PP_ALIGN.CENTER if is_pill else map_align(node.get("textAlign", "left"))
    for idx, ln in enumerate(lines):
        p = frame.paragraphs[0] if idx == 0 else frame.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = ln
        apply_font(r, float(node.get("fontSize", 18)), bold, node.get("color", "16253C"), font_name=font_name)


def _add_picture_safe(slide, src: str, x: float, y: float, w: float, h: float) -> bool:
    p = Path(src)
    if not src or not p.exists():
        return False
    target_ratio = max(0.05, float(w) / max(1.0, float(h)))
    try:
        with Image.open(p) as im:
            iw, ih = im.size
            src_ratio = iw / max(1, ih)
            ext = p.suffix.lower()
            needs_crop = abs(src_ratio - target_ratio) / target_ratio > 0.03
            needs_convert = ext not in (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff")
            if not needs_crop and not needs_convert:
                slide.shapes.add_picture(str(p), px_emu(x), px_emu(y), px_emu(w), px_emu(h))
                return True
            # 模拟 CSS object-fit: cover 居中无变形裁剪，防止手机竖拍/4:3 照片在 PPTX 里拉伸
            if needs_crop:
                if src_ratio > target_ratio:
                    new_w = max(1, round(ih * target_ratio))
                    left = (iw - new_w) // 2
                    im = im.crop((left, 0, left + new_w, ih))
                else:
                    new_h = max(1, round(iw / target_ratio))
                    top = (ih - new_h) // 2
                    im = im.crop((0, top, iw, top + new_h))
            buf = io.BytesIO()
            fmt = "PNG" if ("A" in im.getbands() or ext == ".png") else "JPEG"
            if fmt == "JPEG":
                im.convert("RGB").save(buf, format="JPEG", quality=92)
            else:
                im.convert("RGBA").save(buf, format="PNG")
            buf.seek(0)
            slide.shapes.add_picture(buf, px_emu(x), px_emu(y), px_emu(w), px_emu(h))
            return True
    except Exception:
        return False


def build_pptx_from_layout(layout_json: Path, output_pptx: Path) -> dict[str, Any]:
    data = json.loads(layout_json.read_text(encoding="utf-8-sig"))
    meta_font = (data.get("meta") or {}).get("font") or DEFAULT_FONT
    prs = Presentation()
    prs.slide_width = Emu(1920 * EMU_PER_PX)
    prs.slide_height = Emu(1080 * EMU_PER_PX)
    blank = prs.slide_layouts[6]

    expected_texts: list[list[str]] = []
    missing_images: list[dict[str, Any]] = []

    for s_idx, s_data in enumerate(data.get("slides", []), 1):
        slide = prs.slides.add_slide(blank)
        slide_texts: list[str] = []

        for node in s_data.get("nodes", []):
            kind = node.get("kind")

            if kind == "header-cut":
                tri = slide.shapes.add_shape(
                    MSO_SHAPE.RIGHT_TRIANGLE,
                    px_emu(node["x"] + 8),
                    px_emu(node["y"]),
                    px_emu(max(1.0, node["w"] - 8)),
                    px_emu(node["h"]),
                )
                strip_default_shadow(tri)
                tri.fill.solid()
                tri.fill.fore_color.rgb = hex_rgb("FFFFFF")
                tri.line.fill.background()
                tri.rotation = 180
                continue

            if kind in ("table-head", "table-row"):
                if node.get("fill") or node.get("gradColors"):
                    add_shape_box(slide, node, "grad-rect" if node.get("gradColors") else "rect")
                blw = float(node.get("bottomLineWidth") or 0)
                if kind == "table-row" and blw > 0 and node.get("bottomLineColor"):
                    ln = slide.shapes.add_shape(
                        MSO_SHAPE.RECTANGLE,
                        px_emu(node["x"]),
                        px_emu(node["y"] + node["h"] - blw),
                        px_emu(node["w"]),
                        px_emu(max(1.0, blw)),
                    )
                    strip_default_shadow(ln)
                    ln.fill.solid()
                    ln.fill.fore_color.rgb = hex_rgb(node["bottomLineColor"])
                    ln.line.fill.background()
                continue

            if kind in ("svg-icon", "svg-gauge"):
                durl = node.get("pngDataUrl", "")
                if durl.startswith("data:image/png;base64,"):
                    raw = base64.b64decode(durl.split(",", 1)[1])
                    slide.shapes.add_picture(
                        io.BytesIO(raw),
                        px_emu(node["x"]),
                        px_emu(node["y"]),
                        px_emu(node["w"]),
                        px_emu(node["h"]),
                    )
                continue

            if kind in ("rect", "roundrect", "grad-rect", "grad-roundrect", "grad-circle", "pentagon", "chevron", "diamond"):
                add_shape_box(slide, node, kind)
            elif kind in ("roundrect-text", "rect-text"):
                n2 = dict(node, x=max(0.0, node["x"] - 2), w=node["w"] + 4)
                shp = add_shape_box(slide, n2, kind)
                txt = (node.get("text") or "").strip()
                if txt:
                    add_text_into_frame(shp.text_frame, node, is_pill=True, font_name=meta_font)
                    slide_texts.append(txt)
            elif kind in ("text", "rich-text"):
                txt = (node.get("text") or "").strip()
                if not txt:
                    continue
                w_safe = node["w"] + 16
                x_adj = node["x"]
                al = (node.get("textAlign") or "left").lower()
                if al == "right":
                    x_adj = max(0.0, node["x"] - 16)
                elif al == "center":
                    x_adj = max(0.0, node["x"] - 8)
                tb = slide.shapes.add_textbox(px_emu(x_adj), px_emu(node["y"]), px_emu(w_safe), px_emu(max(node["h"] + 6, 18)))
                add_text_into_frame(tb.text_frame, node, is_pill=False, font_name=meta_font)
                slide_texts.append(txt)
            elif kind == "line-top":
                ln = slide.shapes.add_shape(
                    MSO_SHAPE.RECTANGLE,
                    px_emu(node["x"]),
                    px_emu(node["y"]),
                    px_emu(node["w"]),
                    px_emu(max(1.5, float(node.get("lineWidth", 1.5)))),
                )
                strip_default_shadow(ln)
                ln.fill.solid()
                ln.fill.fore_color.rgb = hex_rgb(node.get("lineColor", "CDE0F6"))
                ln.line.fill.background()
            elif kind == "image":
                src = node.get("src", "")
                if not _add_picture_safe(slide, src, node["x"], node["y"], node["w"], node["h"]):
                    missing_images.append({"slide_index": s_idx, "src": src})

        expected_texts.append(slide_texts)

    output_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_pptx))

    reopened = Presentation(str(output_pptx))
    slide_checks = []
    total_missing = 0
    for idx, sl in enumerate(reopened.slides):
        actual_texts = [shp.text.strip() for shp in sl.shapes if shp.has_text_frame and shp.text.strip()]
        actual_counter = Counter(actual_texts)
        actual_blob = "\n".join(actual_texts)
        missing = []
        for t in expected_texts[idx]:
            if actual_counter[t] > 0:
                actual_counter[t] -= 1
            elif t not in actual_blob:
                missing.append(t)
        total_missing += len(missing)
        slide_checks.append({
            "slide_index": idx + 1,
            "shape_count": len(sl.shapes),
            "missing_texts": missing,
        })

    return {
        "ok": total_missing == 0 and len(missing_images) == 0,
        "output_pptx": str(output_pptx.resolve()),
        "font": meta_font,
        "slide_count": len(reopened.slides),
        "width_pt": round(reopened.slide_width / 12700, 1),
        "height_pt": round(reopened.slide_height / 12700, 1),
        "total_missing_texts": total_missing,
        "missing_images": missing_images,
        "slides": slide_checks,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="将 layout-boxes.json 1:1 高保真导出为原生可编辑 .pptx")
    parser.add_argument("--layout", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    summary = build_pptx_from_layout(args.layout, args.out)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
