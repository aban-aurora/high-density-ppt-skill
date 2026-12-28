# -*- coding: utf-8 -*-
"""PPT 文案定稿自动质检器（Step 1 交付前门禁）。

检查项：
1. 版式零件词泄露（禁止在正文写“数字卡/左栏/右栏/三栏/标签条/圆角卡”等）
2. 重复编号/格式损坏（如 "1. 1. "）
3. 数量逻辑加总异常（支持 2 项、3 项、4 项及以上分类加总核对）
4. 可疑单位量级异常（如重大/共建项目完成投资却标为“万元”级极小值）
5. 待定稿占位（待定稿 / 待回填 / 暂无 / 明确占位 X）清单盘点
6. 每页字数与条数密度检查（含缺少 ## 页标题告警）

用法:
    python outline_qa.py --src output_定稿文案.md [--json report.json] [--allow-words 胶囊,柱状图]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DEFAULT_BANNED_LAYOUT_WORDS = [
    "数字卡", "左栏", "右栏", "三栏", "两栏", "四栏", "标签条", "圆角卡", "条形图", "柱状图", "饼图", "胶囊",
]


def split_pages(md_text: str) -> list[dict[str, Any]]:
    pages: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    in_notes = False
    for idx, raw in enumerate(md_text.splitlines(), 1):
        line = raw.strip()
        if line.startswith("### 备注备查"):
            in_notes = True
            continue
        if line.startswith("## "):
            in_notes = False
            cur = {"heading": line[3:].strip(), "start_line": idx, "lines": []}
            pages.append(cur)
        elif cur is not None and not in_notes and line and line != "---":
            cur["lines"].append((idx, line))
    return pages


def audit_markdown(path: Path, allow_words: set[str] | None = None) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8-sig")
    pages = split_pages(text)
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    placeholders: list[dict[str, Any]] = []
    page_stats: list[dict[str, Any]] = []

    banned_words = [w for w in DEFAULT_BANNED_LAYOUT_WORDS if w not in (allow_words or set())]

    if not pages:
        warnings.append({
            "page": "(全文)",
            "rule": "no_pages_found",
            "detail": "未识别到任何以 '## ' 开头的分页标题，请按每页一个二级标题组织文案。",
        })

    for p in pages:
        heading = p["heading"]
        body_lines = p["lines"]
        joined = "\n".join(ln for _, ln in body_lines)
        plain_chars = len(re.sub(r"[\s\*\-#>`·]", "", joined))
        bullet_count = sum(1 for _, ln in body_lines if re.match(r"^(- |\d+\.\s+)", ln))

        page_stats.append({
            "page": heading,
            "chars": plain_chars,
            "bullets": bullet_count,
        })

        if not any(k in heading for k in ("封面", "结束", "收口", "封底")):
            if plain_chars > 260:
                warnings.append({"page": heading, "rule": "density_high", "detail": f"正文 {plain_chars} 字，偏密（建议 120–220 字，超长部分移入备注）"})
            elif plain_chars < 40:
                warnings.append({"page": heading, "rule": "density_low", "detail": f"正文仅 {plain_chars} 字，偏空"})
            if bullet_count > 10:
                warnings.append({"page": heading, "rule": "too_many_bullets", "detail": f"条目 {bullet_count} 条，超过单页建议上限（6–9 条）"})

        for ln_no, ln in body_lines:
            # 1. 版式零件词泄露
            for bw in banned_words:
                if bw in ln:
                    errors.append({"page": heading, "line": ln_no, "rule": "layout_word_leak", "detail": f"正文出现版式零件词「{bw}」：{ln[:60]}"})

            # 2. 重复编号
            if re.match(r"^\d+\.\s+\d+\.\s+", ln):
                errors.append({"page": heading, "line": ln_no, "rule": "duplicate_numbering", "detail": f"疑似重复编号：{ln[:60]}"})

            # 3. 数量逻辑加总核对：支持 2 项、3 项、4 项及以上（如 "共 23 项，其中 A 5 项、B 12 项、C 6 项"）
            m_head = re.search(r"(\d+)\s*项[^。；\n]{0,20}?其中([^。；\n]+)", ln)
            if m_head:
                total = int(m_head.group(1))
                tail = m_head.group(2)
                sub_nums = [int(n) for n in re.findall(r"(\d+)\s*项", tail)]
                if len(sub_nums) >= 2 and sum(sub_nums) != total:
                    expr = " + ".join(str(n) for n in sub_nums)
                    warnings.append({
                        "page": heading,
                        "line": ln_no,
                        "rule": "sum_mismatch",
                        "detail": f"分类项之和与总数不等：{expr} = {sum(sub_nums)} != {total}（请核对原稿口径）：{ln}",
                    })

            # 4. 可疑单位量级（重大/共建项目完成投资却用万元）
            if re.search(r"(共建项目|重点项目|重大项目)[^，。；\n]{0,12}?投资\s*\d+(?:\.\d+)?\s*万元", ln):
                warnings.append({
                    "page": heading,
                    "line": ln_no,
                    "rule": "suspicious_unit",
                    "detail": f"重大/共建项目投资单位为「万元」，疑似原稿将「亿元」误作「万元」，请核对原稿：{ln}",
                })

            # 5. 待定稿占位盘点（兼容 "同比增长 X%" / "完成 X 项" 带空格写法，同时避免误伤 Model X / X射线）
            if re.search(r"(待定稿|待回填|暂无|待核实|(?<![A-Za-z0-9])[Xx]{1,3}(?=\s*[%个项家元万亿条岁])|XX+)", ln):
                placeholders.append({"page": heading, "line": ln_no, "text": ln})

    if placeholders:
        warnings.append({
            "page": "(全文)",
            "rule": "placeholders_found",
            "detail": f"检测到 {len(placeholders)} 处待定稿/待回填占位，请上会前核实回填。",
        })

    status = "FAIL" if errors else ("WARN" if warnings else "PASS")
    return {
        "status": status,
        "file": str(path.resolve()),
        "page_count": len(pages),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "placeholder_count": len(placeholders),
        "errors": errors,
        "warnings": warnings,
        "placeholders": placeholders,
        "page_stats": page_stats,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="PPT 定稿文案自动事实与格式质检")
    parser.add_argument("--src", required=True, type=Path, help="输入 Markdown 文件")
    parser.add_argument("--json", dest="json_out", type=Path, help="可选：保存 JSON 报告")
    parser.add_argument("--allow-words", default="", help="逗号分隔的行业白名单词（如医药场景传 '胶囊'）")
    args = parser.parse_args()

    allow = {w.strip() for w in args.allow_words.split(",") if w.strip()}
    report = audit_markdown(args.src, allow_words=allow)
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    sys.stdout.write(rendered + "\n")
    return 1 if report["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
