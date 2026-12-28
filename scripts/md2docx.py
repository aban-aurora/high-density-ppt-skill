# -*- coding: utf-8 -*-
"""Markdown PPT 文案定稿 → Word(.docx) 备查文档转换器（CLI 参数化 + 表格支持）。

用法:
    python md2docx.py --src input.md [--out output.docx] [--accent 1E3152]
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

# ---------- 顶部可配样式常量 ----------
FONT_LATIN = "Times New Roman"
FONT_BODY_CN = "宋体"
FONT_HEAD_CN = "黑体"
FONT_QUOTE_CN = "楷体"

SIZE_H1 = 18
SIZE_H2 = 15
SIZE_H3 = 13
SIZE_BODY = 12
SIZE_QUOTE = 10.5
SIZE_TABLE = 10.5

DEFAULT_ACCENT_HEX = "1E3152"  # 藏青商务（政务红可用 8B1A1A）
QUOTE_COLOR = RGBColor(0x60, 0x60, 0x60)


def hex_to_rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def set_run_font(run, size: float, east_font: str, bold: bool = False, color: RGBColor | None = None):
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = FONT_LATIN
    rpr = run._element.get_or_add_rPr()
    rpr.rFonts.set(qn("w:eastAsia"), east_font)
    if color is not None:
        run.font.color.rgb = color


def add_runs_with_bold(p, text: str, base_size: float = SIZE_BODY, east: str = FONT_BODY_CN, color: RGBColor | None = None):
    parts = re.split(r"(\*\*.+?\*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            set_run_font(r, base_size, east, bold=True, color=color)
        else:
            r = p.add_run(part)
            set_run_font(r, base_size, east, bold=False, color=color)


def set_para(p, before: float = 4, after: float = 4, indent: float = 0, align=None):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.4
    if indent:
        pf.left_indent = Cm(indent)
    if align is not None:
        p.alignment = align


def is_table_sep(line: str) -> bool:
    stripped = line.strip().strip("|").strip()
    return bool(stripped) and all(ch in "-:| " for ch in stripped)


def parse_table_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def set_cell_shading(cell, fill_hex: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def add_markdown_table(doc: Document, rows: list[list[str]], accent_hex: str):
    if not rows:
        return
    cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(rows):
        for c_idx in range(cols):
            val = row[c_idx] if c_idx < len(row) else ""
            cell = table.cell(r_idx, c_idx)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            if r_idx == 0:
                set_cell_shading(cell, accent_hex)
                add_runs_with_bold(p, f"**{val}**", base_size=SIZE_TABLE, east=FONT_HEAD_CN, color=RGBColor(0xFF, 0xFF, 0xFF))
            else:
                if r_idx % 2 == 0:
                    set_cell_shading(cell, "F4F6FA")
                add_runs_with_bold(p, val, base_size=SIZE_TABLE, east=FONT_BODY_CN)


def convert_md_to_docx(src: Path, out: Path, accent_hex: str = DEFAULT_ACCENT_HEX, page_break_h2: bool = True) -> Path:
    doc = Document()
    accent_rgb = hex_to_rgb(accent_hex)

    for sec in doc.sections:
        sec.top_margin = Cm(2.5)
        sec.bottom_margin = Cm(2.5)
        sec.left_margin = Cm(2.8)
        sec.right_margin = Cm(2.8)

    normal = doc.styles["Normal"]
    normal.font.name = FONT_LATIN
    normal.font.size = Pt(SIZE_BODY)
    normal._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), FONT_BODY_CN)

    lines = src.read_text(encoding="utf-8").splitlines()
    first_h2 = True
    i = 0
    n = len(lines)

    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        if not line or line.strip() == "---":
            i += 1
            continue

        # Markdown 表格块
        if line.strip().startswith("|") and i + 1 < n and is_table_sep(lines[i + 1]):
            table_rows = [parse_table_row(line)]
            i += 2  # 跳过分隔线
            while i < n and lines[i].strip().startswith("|"):
                table_rows.append(parse_table_row(lines[i]))
                i += 1
            add_markdown_table(doc, table_rows, accent_hex.lstrip("#"))
            continue

        if line.startswith("# "):
            p = doc.add_paragraph()
            set_para(p, before=0, after=10, align=WD_ALIGN_PARAGRAPH.CENTER)
            r = p.add_run(line[2:].strip())
            set_run_font(r, SIZE_H1, FONT_HEAD_CN, bold=True)
            i += 1
            continue

        if line.startswith("## "):
            if page_break_h2 and not first_h2:
                doc.add_page_break()
            first_h2 = False
            p = doc.add_paragraph()
            set_para(p, before=6, after=6)
            r = p.add_run(line[3:].strip())
            set_run_font(r, SIZE_H2, FONT_HEAD_CN, bold=True, color=accent_rgb)
            i += 1
            continue

        if line.startswith("### "):
            p = doc.add_paragraph()
            set_para(p, before=8, after=4)
            r = p.add_run(line[4:].strip())
            set_run_font(r, SIZE_H3, FONT_HEAD_CN, bold=True)
            i += 1
            continue

        if line.startswith("> "):
            p = doc.add_paragraph()
            set_para(p, before=4, after=4, indent=0.5)
            add_runs_with_bold(p, line[2:].strip(), base_size=SIZE_QUOTE, east=FONT_QUOTE_CN, color=QUOTE_COLOR)
            i += 1
            continue

        m_num = re.match(r"^(\d+)\.\s+(.*)", line)
        if m_num:
            p = doc.add_paragraph()
            set_para(p, before=3, after=3, indent=0.5)
            r0 = p.add_run(m_num.group(1) + ". ")
            set_run_font(r0, SIZE_BODY, FONT_BODY_CN)
            add_runs_with_bold(p, m_num.group(2))
            i += 1
            continue

        if line.startswith("- "):
            p = doc.add_paragraph()
            set_para(p, before=3, after=3, indent=0.5)
            r0 = p.add_run("· ")
            set_run_font(r0, SIZE_BODY, FONT_BODY_CN)
            add_runs_with_bold(p, line[2:].strip())
            i += 1
            continue

        p = doc.add_paragraph()
        set_para(p, before=3, after=3)
        add_runs_with_bold(p, line.strip())
        i += 1

    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="将 PPT 定稿 Markdown 转为备查 Word(.docx) 文档")
    parser.add_argument("--src", required=True, type=Path, help="输入 Markdown 文件路径")
    parser.add_argument("--out", type=Path, help="输出 docx 路径（默认同目录同名 .docx）")
    parser.add_argument("--accent", default=DEFAULT_ACCENT_HEX, help="二级标题与表头强调色 HEX（默认 1E3152）")
    parser.add_argument("--no-page-break", action="store_true", help="不在每个 ## 二级标题前强制分页")
    args = parser.parse_args()

    out = args.out or args.src.with_suffix(".docx")
    saved = convert_md_to_docx(args.src, out, accent_hex=args.accent, page_break_h2=not args.no_page_break)
    print(f"SAVED: {saved.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
