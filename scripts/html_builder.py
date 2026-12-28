# -*- coding: utf-8 -*-
"""deck-spec.json -> 1920x1080 高明度梯度政务/商务 HTML 渲染生成器（v2.2 质感与版式多样性精修版）。

v2.2 核心改进（直接回应用户视觉复核意见）：
1. 全面放大并充实字号阶梯：常规正文/表格/标签 20–24px、核心数据 34–52px，告别“小字空瘪”；
2. 彻底取消无意义的“空圆圈小图标”：百分比与核心数据改用真正的 SVG 渐变环形仪表盘（Ring Gauge，环弧按真实占比绘制，数字直接居中醒目呈现）；
3. 强化表格质感：蓝白斑马纹行、鲜明表头、特粗朱红数据列、清晰列宽分配，让表格饱满有力；
4. 重构多条目页版式（`strategic-house` 战略架构三层异构骨架，替代呆板九宫格方块堆叠）：
   - 顶层：三阶同色梯度推进引擎带（深蓝 -> 宝蓝 -> 亮蓝大斜切/渐变模块 + 突出量化大数）
   - 中层：左右完全异构双翼（左侧红/蓝实心大标签条 + 右侧核心指标大卡与渐变胶囊群）
   - 底层：三联厚实底线托盘带（左侧特大粗指标数字 + 右侧举措，稳托全局）
"""
from __future__ import annotations

import html
import math
import re
from typing import Any

from composite_layouts import COMPOSITE_CSS, render_composite_layout
from diagram_layouts import DIAGRAM_CSS, render_diagram_layout
from editorial_layouts import EDITORIAL_CSS, render_editorial_layout
from editorial_layouts_ext import EDITORIAL_EXT_CSS, render_editorial_ext_layout
from extra_layouts import EXTRA_CSS, render_extra_layout
from themes import get_theme

SVG_ICONS: dict[str, str] = {
    "chart": '<path d="M4 19h16M7 16v-5M12 16V7M17 16v-8" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    "trend": '<path d="M4 16l5-5 4 3 7-7M15 7h5v5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "city": '<path d="M4 20h16M6 20V8l4-2v14M10 20v-9h4v9M14 20V5l4 2v13" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "patent": '<circle cx="12" cy="9" r="4.5" stroke="currentColor" stroke-width="2.3"/><path d="M9.5 13.5L8 20l4-2 4 2-1.5-6.5" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "heart": '<path d="M12 19.5s-7-4.4-7-9.6A4.2 4.2 0 0 1 12 6.8a4.2 4.2 0 0 1 7 3.1c0 5.2-7 9.6-7 9.6z" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round"/>',
    "user": '<circle cx="12" cy="8" r="3.6" stroke="currentColor" stroke-width="2.3"/><path d="M5.5 19.2c.8-3.4 3.4-5.2 6.5-5.2s5.7 1.8 6.5 5.2" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"/>',
    "leaf": '<path d="M19 5c-6.5 0-12 3.2-13.5 10.5C7 17.8 9.2 19 12 19c5 0 7.5-4.5 7-14zM6 19l5.5-5.5" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
    "flag": '<path d="M6 20V5m0 0h10.5l-2 4 2 4H6" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
    "gear": '<circle cx="12" cy="12" r="3.2" stroke="currentColor" stroke-width="2.3"/><path d="M12 3.5v2.2M12 18.3v2.2M3.5 12h2.2M18.3 12h2.2M6 6l1.6 1.6M16.4 16.4L18 18M18 6l-1.6 1.6M7.6 16.4L6 18" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"/>',
    "shield": '<path d="M12 3.5l7 2.8v5.2c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6.3l7-2.8z" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round"/>',
    "coin": '<circle cx="12" cy="12" r="8" stroke="currentColor" stroke-width="2.3"/><path d="M9.5 9.5h5M9.5 13h5M12 9.5v6.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "layers": '<path d="M12 4l8 4.2-8 4.2-8-4.2L12 4zM4 12.5l8 4.2 8-4.2M4 16.5l8 4.2 8-4.2" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "spark": '<path d="M12 3.5l2.2 6.3 6.3 2.2-6.3 2.2L12 20.5l-2.2-6.3L3.5 12l6.3-2.2L12 3.5z" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "check": '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="2.2"/><path d="M8.5 12.3l2.3 2.3 4.8-5.2" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "globe": '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="2.2"/><path d="M3.8 12h16.4M12 3.5c2.6 2.5 4 5.4 4 8.5s-1.4 6-4 8.5c-2.6-2.5-4-5.4-4-8.5s1.4-6 4-8.5z" stroke="currentColor" stroke-width="2"/>',
    "factory": '<path d="M3 20h18M4 20V10l5 3v-3l5 3V6h5v14" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/><path d="M8 16h2M13 16h2" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "award": '<circle cx="12" cy="9" r="5" stroke="currentColor" stroke-width="2.2"/><path d="M8.5 13.5L7 21l5-2.5L17 21l-1.5-7.5" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "train": '<rect x="6" y="4" width="12" height="13" rx="3" stroke="currentColor" stroke-width="2.2"/><path d="M6 11h12M9 14.5h.01M15 14.5h.01M8 17l-2 3M16 17l2 3" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
}


def safe_float(val: Any, default: float = 0.0) -> float:
    """宽容数值解析：兼容 '+18.6%'、'78.5 亿元'、'1,250' 等常见弱模型写法，防 ValueError 崩溃。"""
    if isinstance(val, (int, float)):
        return float(val)
    if val is None:
        return default
    m = re.search(r"[-+]?\d+(?:,\d{3})*(?:\.\d+)?", str(val))
    if not m:
        return default
    try:
        return float(m.group(0).replace(",", ""))
    except Exception:
        return default


def e(val: Any) -> str:
    return html.escape("" if val is None else str(val), quote=True)


def render_inline_emphasis(text: str) -> str:
    parts = re.split(r"(\*\*.+?\*\*)", text or "")
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith("**") and p.endswith("**"):
            out.append(f'<span class="em-red">{e(p[2:-2])}</span>')
        else:
            out.append(e(p))
    return "".join(out)


def icon_svg(kind: str, size: int = 28) -> str:
    body = SVG_ICONS.get(kind, SVG_ICONS["chart"])
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" aria-hidden="true">{body}</svg>'


def ring_gauge_svg(pct: Any, gid: str, c1: str, c2: str, track: str = "#DCEBFB") -> str:
    """真正按数据比例绘制的渐变环形仪表盘 SVG（替代空洞图标圆）。"""
    r = 44
    circ = 2 * math.pi * r
    ratio = max(0.08, min(1.0, safe_float(pct, 75.0) / 100.0))
    dash = circ * ratio
    gap = circ - dash
    return (
        f'<svg class="ring-svg" width="112" height="112" viewBox="0 0 112 112" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<circle cx="56" cy="56" r="{r}" fill="none" stroke="{track}" stroke-width="11"/>'
        f'<circle cx="56" cy="56" r="{r}" fill="none" stroke="url(#{gid})" stroke-width="11" '
        f'stroke-linecap="round" stroke-dasharray="{dash:.1f} {gap:.1f}" transform="rotate(-90 56 56)"/>'
        f'</svg>'
    )


def base_css(t: dict[str, str], custom_font: str = "") -> str:
    font_prefix = f'"{e(custom_font)}", ' if custom_font else ""
    return f"""
:root {{
  --g1: {t['g1']};
  --g2: {t['g2']};
  --g3: {t['g3']};
  --g4: {t['g4']};
  --g5: {t['g5']};
  --ice: {t['ice']};
  --ice-deep: {t['ice_deep']};
  --deep: {t['deep']};
  --head: {t['head']};
  --main: {t['main']};
  --bright: {t['bright']};
  --soft: {t['soft']};
  --tint: {t['tint']};
  --border: {t['border']};
  --red-start: {t['red_start']};
  --red-end: {t['red_end']};
  --a1: {t['a1']};
  --a2: {t['a2']};
  --bg: {t['bg']};
  --surface: {t['surface']};
  --ink: {t['ink']};
  --muted: {t['muted']};
  --white: {t['white']};
  --scrim-dark: {t['scrim_dark']};
  --scrim-rgb: {t['scrim_rgb']};
  --shadow-rgb: {t['shadow_rgb']};
  --g2-rgb: {t['g2_rgb']};
  --accent-rgb: {t['accent_rgb']};
  --accent-soft: {t['accent_soft']};
  --accent-soft-2: {t['accent_soft_2']};
  --accent-border: {t['accent_border']};
  --border-strong: {t['border_strong']};
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1920px;
  height: 1080px;
  overflow: hidden;
  background: var(--bg);
  color: var(--ink);
  font-family: {font_prefix}"Noto Sans SC", "Microsoft YaHei", "PingFang SC", sans-serif;
  -webkit-font-smoothing: antialiased;
  font-variant-numeric: tabular-nums;
}}
.slide {{
  position: relative;
  width: 1920px;
  height: 1080px;
  display: flex;
  flex-direction: column;
  background: radial-gradient(circle at 85% 10%, rgba(255,255,255,0.8), transparent 45%),
              linear-gradient(180deg, var(--tint) 0%, var(--bg) 100%);
  overflow: hidden;
}}
.em-red {{ color: var(--a2); font-weight: 800; }}

/* ========== 顶部亮蓝横向渐变通栏 + 右上纯白斜切 ========== */
.header {{
  position: relative;
  height: 100px;
  padding: 0 52px;
  background: linear-gradient(95deg, var(--deep) 0%, var(--head) 54%, var(--main) 86%, var(--bright) 100%);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
  overflow: hidden;
}}
.header-beam {{
  position: absolute;
  right: 76px;
  top: 0;
  width: 540px;
  height: 100px;
  background: linear-gradient(90deg, rgba(255,255,255,0.03), rgba(255,255,255,0.18));
  transform: skewX(-28deg);
  pointer-events: none;
}}
.header-cut {{
  position: absolute;
  right: 0;
  top: 0;
  width: 96px;
  height: 100px;
  background: var(--white);
  clip-path: polygon(12% 0, 100% 0, 100% 100%);
  pointer-events: none;
}}
.header-title {{
  z-index: 1;
  font-size: 46px;
  font-weight: 800;
  color: var(--white);
  letter-spacing: 1px;
  line-height: 1.3;
  white-space: nowrap;
  text-shadow: 0 2px 10px rgba(8, 48, 120, 0.25);
}}
.header-right {{ z-index: 1; margin-right: 64px; text-align: right; }}
.header-sub {{
  font-size: 21px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.95);
  white-space: nowrap;
}}

/* ========== 居中纯白导语横条（去粗左边线 AI 味，改为双菱形对称悬浮丝带） ========== */
.lead-bar {{
  margin: 16px 44px 0 44px;
  padding: 13px 26px;
  background: linear-gradient(90deg, #FFFFFF 0%, var(--tint) 50%, #FFFFFF 100%);
  border: 1px solid var(--border);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  flex-shrink: 0;
  box-shadow: 0 5px 18px rgba(var(--shadow-rgb), 0.06);
}}
.lead-spacer {{
  width: 11px;
  height: 11px;
  background: var(--g2);
  transform: rotate(45deg);
  flex-shrink: 0;
}}
.lead-text {{
  flex: 1;
  text-align: center;
  font-size: 25px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.35;
}}
.lead-diamond {{
  width: 13px;
  height: 13px;
  background: var(--a2);
  transform: rotate(45deg);
  flex-shrink: 0;
}}

.body {{
  flex: 1;
  padding: 16px 44px 12px 44px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}}
.footer {{
  height: 38px;
  margin: 0 44px 10px 44px;
  border-top: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}}
.footer-source {{ font-size: 16px; color: var(--muted); white-space: nowrap; }}
.footer-page {{ font-size: 17px; font-weight: 800; color: var(--g2); white-space: nowrap; }}

/* ========== 顶部发光渐变圆标 KPI 卡（更大更饱满） ========== */
.glow-kpi-row {{
  display: grid;
  gap: 18px;
  flex-shrink: 0;
}}
.glow-kpi {{
  background: linear-gradient(114deg, #FFFFFF 0%, #FFFFFF 55%, var(--ice) 55.2%, var(--tint) 100%);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 16px 24px;
  display: flex;
  align-items: center;
  gap: 20px;
  box-shadow: 0 8px 22px rgba(var(--shadow-rgb), 0.07);
  min-height: 130px;
}}
.glow-kpi.t1 {{}}
.glow-kpi.t2 {{}}
.glow-kpi.t3 {{}}
.glow-kpi.t4 {{}}
.glow-circle {{
  width: 76px;
  height: 76px;
  border-radius: 50%;
  color: var(--white);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 8px 18px rgba(20, 100, 200, 0.28);
}}
.glow-kpi.t1 .glow-circle {{ background: linear-gradient(145deg, var(--g2), var(--g1)); }}
.glow-kpi.t2 .glow-circle {{ background: linear-gradient(145deg, var(--g3), var(--g2)); }}
.glow-kpi.t3 .glow-circle {{ background: linear-gradient(145deg, var(--g4), var(--g3)); }}
.glow-kpi.t4 .glow-circle {{ background: linear-gradient(145deg, var(--bright), var(--g3)); }}
.glow-kpi-val-line {{ display: flex; align-items: baseline; gap: 6px; }}
.glow-kpi-val {{
  display: inline-block;
  font-size: 50px;
  font-weight: 800;
  color: var(--g1);
  line-height: 1.38;
}}
.glow-kpi-unit {{ font-size: 24px; font-weight: 800; color: var(--g2); }}
.glow-kpi-label {{ font-size: 21px; font-weight: 700; color: var(--muted); line-height: 1.28; }}

/* ========== 通栏大数字带（图一风格） ========== */
.kpi-ribbon {{
  background: linear-gradient(180deg, #FFFFFF 0%, var(--tint) 100%);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 18px 20px;
  display: grid;
  align-items: center;
  box-shadow: 0 6px 18px rgba(18, 95, 195, 0.07);
  flex-shrink: 0;
}}
.ribbon-cell {{
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 5px;
  padding: 2px 14px;
  border-right: 1.5px solid var(--border);
}}
.ribbon-cell:last-child {{ border-right: none; }}
.ribbon-val-wrap {{ display: flex; align-items: baseline; gap: 4px; }}
.ribbon-val {{
  display: inline-block;
  font-size: 50px;
  font-weight: 800;
  color: var(--g1);
  line-height: 1.38;
}}
.ribbon-val.red {{ color: var(--a2); }}
.ribbon-unit {{ font-size: 23px; font-weight: 800; color: var(--g2); }}
.ribbon-label {{ font-size: 20px; font-weight: 700; color: var(--muted); text-align: center; }}

/* ========== 通用纯白高质感内容面板 ========== */
.split-2 {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  flex: 1;
  min-height: 0;
}}
.split-2.asym {{ grid-template-columns: 0.96fr 1.04fr; }}
.clean-panel {{
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 20px 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  box-shadow: 0 8px 24px rgba(18, 95, 195, 0.07);
  min-height: 0;
}}
.panel-top {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 12px;
  border-bottom: 2px solid var(--ice-deep);
  flex-shrink: 0;
}}
.panel-title-wrap {{ display: flex; align-items: center; gap: 12px; }}
.red-bar {{
  width: 7px;
  height: 30px;
  border-radius: 4px;
  background: linear-gradient(180deg, var(--red-start), var(--red-end));
  flex-shrink: 0;
}}
.panel-title {{ font-size: 28px; font-weight: 800; color: var(--g1); line-height: 1.25; }}
.panel-pill {{
  padding: 7px 18px;
  border-radius: 999px;
  background: var(--ice);
  border: 1px solid var(--border);
  color: var(--g1);
  font-size: 19px;
  font-weight: 700;
  white-space: nowrap;
}}

/* ========== 饱满高质感数据表（斑马纹 + 粗大红数字） ========== */
.clean-table {{
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  flex: 1;
}}
.clean-table th {{
  background: linear-gradient(90deg, var(--ice-deep), var(--ice));
  color: var(--g1);
  font-size: 21px;
  font-weight: 800;
  padding: 13px 18px;
  text-align: left;
}}
.clean-table th:first-child {{ border-radius: 10px 0 0 10px; }}
.clean-table th:last-child {{ border-radius: 0 10px 10px 0; }}
.clean-table td {{
  padding: 14px 18px;
  border-bottom: 1px solid var(--ice);
  vertical-align: middle;
}}
.clean-table tbody tr:nth-child(even) td {{ background: var(--tint); }}
.clean-table tr:last-child td {{ border-bottom: none; }}
.td-name {{ font-size: 23px; font-weight: 800; color: var(--ink); white-space: nowrap; }}
.td-val {{ font-size: 34px; font-weight: 800; color: var(--a2); white-space: nowrap; }}
.td-note {{ font-size: 20px; font-weight: 600; color: var(--muted); }}

.check-note {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 19px;
  font-weight: 700;
  color: var(--g2);
  padding: 2px 4px;
  flex-shrink: 0;
}}
.dual-grad-bar {{
  border-radius: 14px;
  background: linear-gradient(92deg, var(--g1) 0%, var(--g2) 48%, var(--g3) 82%, var(--g4) 100%);
  padding: 18px 20px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  align-items: center;
  flex-shrink: 0;
  box-shadow: 0 8px 18px rgba(17, 94, 196, 0.24);
}}
.dual-grad-cell {{
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  padding: 0 14px;
}}
.dual-grad-cell:first-child {{ border-right: 1.5px solid rgba(255,255,255,0.34); }}
.dual-grad-val {{ font-size: 36px; font-weight: 800; color: var(--white); line-height: 1.25; }}
.dual-grad-lab {{ font-size: 18px; font-weight: 600; color: rgba(255,255,255,0.95); }}

/* ========== 真实数据环形仪表盘网格（替代空洞图标圆！） ========== */
.gauge-grid {{
  display: grid;
  gap: 14px;
}}
.gauge-card {{
  background: linear-gradient(180deg, var(--tint) 0%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 14px 10px 12px 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}}
.ring-wrap {{
  position: relative;
  width: 112px;
  height: 112px;
  display: flex;
  align-items: center;
  justify-content: center;
}}
.ring-svg {{ position: absolute; inset: 0; }}
.ring-center {{
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  line-height: 1.1;
}}
.ring-num {{ font-size: 26px; font-weight: 800; color: var(--g1); white-space: nowrap; }}
.ring-num.red {{ color: var(--a2); }}
.ring-unit {{ font-size: 14px; font-weight: 700; color: var(--muted); margin-top: 2px; }}
.gauge-title {{ font-size: 20px; font-weight: 800; color: var(--ink); text-align: center; line-height: 1.25; }}
.gauge-sub {{ font-size: 16px; font-weight: 600; color: var(--muted); text-align: center; line-height: 1.2; }}

/* 饱满胶囊组 + 渐变推进箭头 + 红底徽章卡 */
.sub-heading {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 21px;
  font-weight: 800;
  color: var(--g1);
}}
.sub-diamond {{ width: 10px; height: 10px; transform: rotate(45deg); background: var(--g3); flex-shrink: 0; }}
.sub-diamond.red {{ background: var(--a2); }}

.pill-row {{ display: flex; flex-wrap: wrap; gap: 11px; margin-top: 10px; }}
.pill-hero {{
  padding: 9px 20px;
  border-radius: 999px;
  background: linear-gradient(95deg, var(--red-start), var(--red-end));
  color: var(--white);
  font-size: 19px;
  font-weight: 800;
  white-space: nowrap;
  box-shadow: 0 4px 12px rgba(217, 43, 36, 0.25);
}}
.pill-soft {{
  padding: 9px 18px;
  border-radius: 999px;
  background: linear-gradient(180deg, #FFFFFF, var(--ice));
  border: 1.5px solid var(--border-strong);
  color: var(--g1);
  font-size: 19px;
  font-weight: 700;
  white-space: nowrap;
}}

.chevron-row {{ display: grid; gap: 10px; margin-top: 10px; }}
.chevron-box {{
  padding: 15px 26px 15px 22px;
  color: var(--white);
  clip-path: polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%, 14px 50%);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}}
.chevron-box:first-child {{
  clip-path: polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%);
  padding-left: 20px;
}}
.chevron-box.c0 {{ background: linear-gradient(95deg, var(--g1), var(--g2)); }}
.chevron-box.c1 {{ background: linear-gradient(95deg, var(--g2), var(--g3)); }}
.chevron-box.c2 {{ background: linear-gradient(95deg, var(--g3), var(--main)); }}
.chev-title {{ font-size: 22px; font-weight: 800; color: var(--white); line-height: 1.25; }}
.chev-sub {{ font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.95); line-height: 1.25; }}

.hero-badge-card {{
  border: 1.5px solid var(--border);
  background: linear-gradient(95deg, #FFFFFF 0%, var(--tint) 100%);
  border-radius: 14px;
  padding: 14px 20px;
  display: flex;
  align-items: center;
  gap: 18px;
}}
.red-square-badge {{
  padding: 15px 22px;
  border-radius: 12px;
  background: linear-gradient(135deg, var(--red-start), var(--red-end));
  color: var(--white);
  font-size: 25px;
  font-weight: 800;
  white-space: nowrap;
  flex-shrink: 0;
  box-shadow: 0 6px 16px rgba(217, 43, 36, 0.28);
}}
.badge-card-right {{ display: flex; flex-direction: column; gap: 10px; min-width: 0; flex: 1; }}
.badge-card-title {{ font-size: 20px; font-weight: 800; color: var(--ink); }}
.mini-tags {{ display: flex; flex-wrap: wrap; gap: 9px; }}
.mini-tag {{
  padding: 6px 14px;
  border-radius: 8px;
  background: var(--white);
  border: 1.5px solid var(--border-strong);
  color: var(--g1);
  font-size: 18px;
  font-weight: 700;
  white-space: nowrap;
}}

/* ========== 同色系梯度条形图（更大更饱满） ========== */
.hbar-list {{ flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
.hbar-row {{ display: grid; grid-template-columns: 118px 1fr 132px; align-items: center; gap: 14px; }}
.hbar-cat {{ font-size: 21px; font-weight: 800; color: var(--ink); text-align: right; white-space: nowrap; }}
.hbar-track {{ height: 28px; background: var(--ice); border-radius: 8px; overflow: hidden; }}
.hbar-fill {{ height: 100%; border-radius: 8px; }}
.hbar-val {{ font-size: 23px; font-weight: 800; color: var(--g1); white-space: nowrap; }}
.hbar-val.top1 {{ color: var(--a2); font-size: 25px; }}

/* 其余四大领域数据卡片（替代空圆圈） */
.mini-metric-grid {{ display: grid; gap: 12px; margin-top: 12px; }}
.mini-metric-tile {{
  background: linear-gradient(180deg, var(--tint) 0%, var(--ice) 100%);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
}}
.mini-metric-tile.t0 {{}}
.mini-metric-tile.t1 {{}}
.mini-metric-tile.t2 {{}}
.mini-metric-tile.t3 {{}}
.mm-val {{ font-size: 30px; font-weight: 800; color: var(--a2); line-height: 1.36; }}
.mm-name {{ font-size: 19px; font-weight: 800; color: var(--ink); }}

/* 底部重点投向条（纯洁悬浮白带 + 左侧朱红实色徽章引导，不重复粗左边线） */
.bottom-strip {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 13px 22px;
  display: flex;
  align-items: center;
  gap: 16px;
  flex-shrink: 0;
  box-shadow: 0 5px 16px rgba(var(--shadow-rgb), 0.06);
}}
.bottom-strip-badge {{
  padding: 6px 16px;
  border-radius: 7px;
  background: linear-gradient(95deg, var(--red-start), var(--red-end));
  color: var(--white);
  font-size: 19px;
  font-weight: 800;
  white-space: nowrap;
  flex-shrink: 0;
}}
.bottom-strip-text {{ font-size: 21px; font-weight: 700; color: var(--ink); line-height: 1.35; }}

/* ========== 重磅新骨架：战略架构三层异构图（彻底告别 9 宫格方块堆叠！） ========== */
.arch-wrap {{
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}}

/* 顶层：三大核心引擎 · 梯度斜切推进带（上层引领） */
.arch-top-band {{
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  box-shadow: 0 6px 20px rgba(18, 95, 195, 0.07);
  flex-shrink: 0;
}}
.arch-band-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
}}
.engine-row {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}}
.engine-chevron {{
  position: relative;
  border-radius: 12px;
  padding: 14px 22px 14px 22px;
  color: var(--white);
  clip-path: polygon(0 0, calc(100% - 22px) 0, 100% 50%, calc(100% - 22px) 100%, 0 100%, 16px 50%);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
  min-height: 142px;
}}
.engine-chevron:first-child {{
  clip-path: polygon(0 0, calc(100% - 22px) 0, 100% 50%, calc(100% - 22px) 100%, 0 100%);
  padding-left: 20px;
}}
.engine-chevron.e0 {{ background: linear-gradient(100deg, var(--g1) 0%, var(--deep) 100%); }}
.engine-chevron.e1 {{ background: linear-gradient(100deg, var(--deep) 0%, var(--head) 100%); }}
.engine-chevron.e2 {{ background: linear-gradient(100deg, var(--g2) 0%, var(--g3) 100%); }}
.eng-top {{ display: flex; align-items: baseline; justify-content: space-between; gap: 10px; padding-right: 12px; }}
.eng-title {{ font-size: 25px; font-weight: 800; color: var(--white); white-space: nowrap; }}
.eng-num {{ font-size: 20px; font-weight: 800; color: rgba(255,255,255,0.85); }}
.eng-desc {{ font-size: 18px; font-weight: 500; color: rgba(255,255,255,0.96); line-height: 1.38; padding-right: 14px; }}
.eng-kpi {{
  display: inline-flex;
  align-items: center;
  align-self: flex-start;
  padding: 5px 14px;
  border-radius: 6px;
  background: rgba(8, 38, 98, 0.30);
  font-size: 19.5px;
  font-weight: 800;
  color: var(--white);
}}

/* 中层：左右完全异构双翼（左：红蓝实心标签条；右：大数字KPI+改革胶囊） */
.arch-mid {{
  display: grid;
  grid-template-columns: 1.18fr 0.82fr;
  gap: 18px;
  flex: 1;
  min-height: 0;
  overflow: hidden;
}}
.tag-rows-panel {{
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 6px 20px rgba(18, 95, 195, 0.06);
  min-height: 0;
}}
.solid-tag-row {{
  display: flex;
  align-items: stretch;
  gap: 16px;
  background: linear-gradient(90deg, var(--tint) 0%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-radius: 12px;
  padding: 11px 16px;
  flex: 1;
  min-height: 0;
}}
.solid-tag-pill {{
  width: 218px;
  border-radius: 10px;
  padding: 10px 14px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
  flex-shrink: 0;
  box-shadow: 0 5px 14px rgba(18, 95, 195, 0.2);
}}
.solid-tag-pill.blue {{ background: linear-gradient(135deg, var(--g2), var(--g1)); }}
.solid-tag-pill.red {{ background: linear-gradient(135deg, var(--red-start), var(--red-end)); box-shadow: 0 5px 14px rgba(212, 38, 30, 0.24); }}
.stp-code {{ font-size: 15.5px; font-weight: 800; color: rgba(255,255,255,0.88); }}
.stp-title {{ font-size: 23px; font-weight: 800; color: var(--white); line-height: 1.22; }}
.stp-body {{ display: flex; flex-direction: column; justify-content: center; gap: 6px; flex: 1; min-width: 0; }}
.stp-desc {{ font-size: 19px; font-weight: 600; color: var(--ink); line-height: 1.38; }}
.stp-metric {{ font-size: 20px; font-weight: 800; color: var(--a2); }}

.reform-hub {{
  background: linear-gradient(155deg, #FFFFFF 0%, var(--tint) 100%);
  border: 1.5px solid var(--border-strong);
  border-radius: 16px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 6px 20px rgba(var(--shadow-rgb), 0.06);
  min-height: 0;
}}
.reform-kpis {{
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  min-height: 0;
}}
.reform-kpi-box {{
  background: linear-gradient(165deg, #FFFFFF 0%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-radius: 12px;
  padding: 10px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}}
.rk-val {{ font-size: 46px; font-weight: 900; color: var(--a2); line-height: 1.28; letter-spacing: -0.4px; }}
.rk-val.blue {{ color: var(--g1); }}
.rk-lab {{ font-size: 17px; font-weight: 700; color: var(--muted); margin-top: 2px; }}
.reform-desc-box {{
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 9px 14px;
  font-size: 18px;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.35;
  flex-shrink: 0;
}}
.reform-pills-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  flex-shrink: 0;
}}
.reform-pills-grid .pill-hero,
.reform-pills-grid .pill-soft {{
  text-align: center;
  display: block;
  width: 100%;
  padding: 7px 10px;
  font-size: 17.5px;
}}

/* 底层：三大底线厚实托盘带（深蓝渐变渐变底座） */
.arch-base {{
  background: linear-gradient(95deg, var(--g1) 0%, var(--g2) 52%, var(--g3) 100%);
  border-radius: 16px;
  padding: 14px 20px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  flex-shrink: 0;
  box-shadow: 0 8px 22px rgba(14, 78, 178, 0.25);
}}
.base-pillar {{
  background: rgba(255,255,255,0.12);
  border: 1.5px solid rgba(255,255,255,0.26);
  border-radius: 12px;
  padding: 12px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
}}
.bp-top {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; }}
.bp-title {{ font-size: 23px; font-weight: 800; color: var(--white); }}
.bp-tag {{
  padding: 4px 12px;
  border-radius: 999px;
  background: rgba(255,255,255,0.22);
  color: var(--white);
  font-size: 15.5px;
  font-weight: 800;
  white-space: nowrap;
}}
.bp-desc {{ font-size: 16.5px; font-weight: 600; color: rgba(255,255,255,0.94); line-height: 1.36; }}
.bp-metric {{ font-size: 23px; font-weight: 900; color: #FFE17D; line-height: 1.24; }}
{EXTRA_CSS}
{DIAGRAM_CSS}
{COMPOSITE_CSS}
{EDITORIAL_CSS}
{EDITORIAL_EXT_CSS}

/* ========== Editorial 杂志/咨询风轻量无框模式（meta.style = "editorial"） ========== */
.slide.style-editorial {{
  background: #FAF9F6;
}}
.slide.style-editorial .header {{
  height: 80px;
  background: transparent;
  padding: 20px 56px 10px 56px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  position: relative;
}}
.slide.style-editorial .ed-hdr-rule {{
  position: absolute;
  left: 56px;
  right: 56px;
  bottom: 0;
  height: 2px;
  border-top: 2px solid var(--border-strong);
}}
.slide.style-editorial .ed-hdr-kicker {{
  font-size: 13.5px;
  font-weight: 800;
  letter-spacing: 2px;
  color: var(--a2);
  text-transform: uppercase;
  margin-bottom: 2px;
}}
.slide.style-editorial .header-title {{
  color: var(--ink);
  font-size: 35px;
  font-weight: 900;
  letter-spacing: -0.4px;
  line-height: 1.22;
}}
.slide.style-editorial .header-right {{
  display: flex;
  align-items: center;
  padding-bottom: 4px;
}}
.slide.style-editorial .header-sub {{
  color: var(--muted);
  font-size: 15.5px;
  font-weight: 700;
  letter-spacing: 0.4px;
}}
.slide.style-editorial .lead-bar {{
  margin: 14px 56px 0 56px;
  padding: 2px 0;
  background: transparent;
  border: none;
  border-radius: 0;
  box-shadow: none;
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: 14px;
  position: relative;
}}
.slide.style-editorial .ed-lead-bar-mark {{
  width: 4px;
  height: 24px;
  background: var(--a2);
  border-radius: 2px;
  flex-shrink: 0;
}}
.slide.style-editorial .lead-text {{
  font-size: 18.5px;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.4;
  text-align: left;
  flex: 1;
}}
.slide.style-editorial .body {{
  padding: 18px 56px 14px 56px;
}}
.slide.style-editorial .footer {{
  margin: 0 56px;
  border-top: 1px solid var(--border);
}}
.slide.style-editorial .clean-panel,
.slide.style-editorial .arch-top-band,
.slide.style-editorial .tag-rows-panel,
.slide.style-editorial .reform-hub {{
  background: #FFFFFF;
  border: 1px solid rgba(var(--g2-rgb), 0.14);
  box-shadow: 0 8px 28px rgba(15, 23, 42, 0.045);
}}
"""


def render_header(slide: dict[str, Any], is_editorial: bool = False) -> str:
    sub = slide.get("header_sub") or slide.get("section_tag", "")
    sub_html = f'<div class="header-right"><div class="header-sub" data-qa="leaf" data-pptx="text">{e(sub)}</div></div>' if sub else ""
    if is_editorial:
        return f"""
    <header class="header">
      <h1 class="header-title" data-qa="leaf" data-pptx="text">{e(slide.get('title', ''))}</h1>
      {sub_html}
      <div class="ed-hdr-rule" data-pptx="line-top"></div>
    </header>"""
    return f"""
    <header class="header" data-pptx="grad-rect">
      <div class="header-beam"></div>
      <div class="header-cut" data-pptx="header-cut"></div>
      <h1 class="header-title" data-qa="leaf" data-pptx="text">{e(slide.get('title', ''))}</h1>
      {sub_html}
    </header>"""


def render_lead(slide: dict[str, Any], is_editorial: bool = False) -> str:
    lead = slide.get("lead", "")
    if not lead:
        return ""
    if is_editorial:
        return f"""
    <div class="lead-bar">
      <div class="ed-lead-bar-mark" data-pptx="rect"></div>
      <div class="lead-text" data-qa="leaf" data-pptx="rich-text">{render_inline_emphasis(lead)}</div>
    </div>"""
    return f"""
    <div class="lead-bar" data-pptx="roundrect">
      <div class="lead-spacer" data-pptx="diamond"></div>
      <div class="lead-text" data-qa="leaf" data-pptx="rich-text">{render_inline_emphasis(lead)}</div>
      <div class="lead-diamond" data-pptx="diamond"></div>
    </div>"""


def render_footer(slide: dict[str, Any], idx: int, total: int, deck_meta: dict[str, Any]) -> str:
    src = slide.get("source") if "source" in slide else deck_meta.get("source", "")
    src_html = f'<div class="footer-source" data-qa="leaf" data-pptx="text">{e(src)}</div>' if src else '<div class="footer-source"></div>'
    return f"""
    <footer class="footer" data-pptx="line-top">
      {src_html}
      <div class="footer-page" data-qa="leaf" data-pptx="text">{idx:02d} / {total:02d}</div>
    </footer>"""


def render_glow_kpi_row(kpis: list[dict[str, Any]]) -> str:
    if not kpis:
        return ""
    cards = []
    for i, k in enumerate(kpis):
        unit_html = f'<span class="glow-kpi-unit" data-qa="leaf" data-pptx="text">{e(k["unit"])}</span>' if k.get("unit") else ""
        cards.append(f"""
        <div class="glow-kpi t{(i % 4) + 1}" data-pptx="roundrect">
          <div class="glow-circle" data-pptx="grad-circle"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(k.get('icon', 'trend'), 34)}</span></div>
          <div>
            <div class="glow-kpi-val-line">
              <span class="glow-kpi-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</span>
              {unit_html}
            </div>
            <div class="glow-kpi-label" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
          </div>
        </div>""")
    return f'<section class="glow-kpi-row" style="grid-template-columns: repeat({len(kpis)}, 1fr);">{"".join(cards)}</section>'


def render_kpi_ribbon(kpis: list[dict[str, Any]]) -> str:
    if not kpis:
        return ""
    cells = []
    for k in kpis:
        vcls = "ribbon-val red" if k.get("red") else "ribbon-val"
        uhtml = f'<span class="ribbon-unit" data-qa="leaf" data-pptx="text">{e(k["unit"])}</span>' if k.get("unit") else ""
        cells.append(f"""
        <div class="ribbon-cell">
          <div class="ribbon-val-wrap">
            <span class="{vcls}" data-qa="leaf" data-pptx="text">{e(k['value'])}</span>
            {uhtml}
          </div>
          <div class="ribbon-label" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
        </div>""")
    return f'<section class="kpi-ribbon" style="grid-template-columns: repeat({len(kpis)}, 1fr);" data-pptx="roundrect">{"".join(cells)}</section>'


def render_dashboard_split(slide: dict[str, Any], theme: dict[str, str]) -> str:
    parts = [render_glow_kpi_row(slide.get("kpis", []))]
    left = slide.get("left_panel", {})
    right = slide.get("right_panel", {})

    # 左栏：斑马纹饱满数据表 + 勾选注 + 双蓝渐变块
    t_headers = left.get("table_headers", ["指标", "完成水平", "说明"])
    th_html = "".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in t_headers)
    tr_html = "".join(f"""
        <tr data-pptx="table-row">
          <td class="td-name" data-qa="leaf" data-pptx="text">{e(r['name'])}</td>
          <td class="td-val" data-qa="leaf" data-pptx="text">{e(r['value'])}</td>
          <td class="td-note" data-qa="leaf" data-pptx="text">{e(r.get('note', ''))}</td>
        </tr>""" for r in left.get("table_rows", []))
    chk_html = f'<div class="check-note"><span data-pptx="svg-icon" style="display:inline-flex;color:var(--g2);">{icon_svg("check", 22)}</span><span data-qa="leaf" data-pptx="text">{e(left["check_note"])}</span></div>' if left.get("check_note") else ""
    dbar = left.get("dual_grad_bar", [])
    dbar_html = ""
    if dbar:
        cells = "".join(
            f'<div class="dual-grad-cell"><div class="dual-grad-val" data-qa="leaf" data-pptx="text">{e(c["value"])}</div><div class="dual-grad-lab" data-qa="leaf" data-pptx="text">{e(c["label"])}</div></div>'
            for c in dbar[:2]
        )
        dbar_html = f'<div class="dual-grad-bar" data-pptx="grad-roundrect">{cells}</div>'

    left_html = f"""
    <div class="clean-panel" data-pptx="roundrect">
      <div class="panel-top">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(left.get('title', ''))}</div>
        </div>
        {f'<div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left["pill"])}</div>' if left.get("pill") else ''}
      </div>
      <table class="clean-table">
        <thead><tr data-pptx="table-head">{th_html}</tr></thead>
        <tbody>{tr_html}</tbody>
      </table>
      {chk_html}
      {dbar_html}
    </div>"""

    # 右栏：真实 SVG 渐变环形仪表盘 + 胶囊 + 渐变推进箭头 + 红底大徽章
    r_blocks = []
    gauges = right.get("gauges", [])
    if gauges:
        ring_pal = [
            (theme["g1"], theme["g3"]),
            (theme["g2"], theme["g4"]),
            (theme["red_start"], theme["red_end"]),
            (theme["g3"], theme["bright"]),
        ]
        g_items = []
        for idx, g in enumerate(gauges):
            c1, c2 = ring_pal[idx % len(ring_pal)]
            num_cls = "ring-num red" if g.get("red") else "ring-num"
            u_html = f'<div class="ring-unit" data-qa="leaf" data-pptx="text">{e(g["unit"])}</div>' if g.get("unit") else ""
            sub_html = f'<div class="gauge-sub" data-qa="leaf" data-pptx="text">{e(g["sub"])}</div>' if g.get("sub") else ""
            g_items.append(f"""
            <div class="gauge-card" data-pptx="roundrect">
              <div class="ring-wrap" data-pptx="svg-gauge">
                {ring_gauge_svg(g.get('pct', 75), f'rg_{idx}', c1, c2, track=theme['ice_deep'])}
                <div class="ring-center">
                  <div class="{num_cls}" data-qa="leaf" data-pptx="text">{e(g['value'])}</div>
                  {u_html}
                </div>
              </div>
              <div class="gauge-title" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
              {sub_html}
            </div>""")
        r_blocks.append(f'<div class="gauge-grid" style="grid-template-columns: repeat({len(gauges)}, 1fr);">{"".join(g_items)}</div>')

    if right.get("chevrons"):
        cg = right["chevrons"]
        c_items = "".join(
            f'<div class="chevron-box c{idx % 3}" data-pptx="{"pentagon" if idx == 0 else "chevron"}"><div class="chev-title" data-qa="leaf" data-pptx="text">{e(ch["title"])}</div><div class="chev-sub" data-qa="leaf" data-pptx="text">{e(ch.get("sub", ""))}</div></div>'
            for idx, ch in enumerate(cg.get("items", []))
        )
        r_blocks.append(f"""
        <div>
          <div class="sub-heading"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(cg['title'])}</span></div>
          <div class="chevron-row" style="grid-template-columns: repeat({max(1, len(cg.get('items', [])))}, 1fr);">{c_items}</div>
        </div>""")

    if right.get("hero_badge"):
        hb = right["hero_badge"]
        mtags = "".join(f'<span class="mini-tag" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for t in hb.get("tags", []))
        r_blocks.append(f"""
        <div class="hero-badge-card" data-pptx="roundrect">
          <div class="red-square-badge" data-qa="leaf" data-pptx="roundrect-text">{e(hb['badge'])}</div>
          <div class="badge-card-right">
            <div class="badge-card-title" data-qa="leaf" data-pptx="text">{e(hb['title'])}</div>
            <div class="mini-tags">{mtags}</div>
          </div>
        </div>""")

    right_html = f"""
    <div class="clean-panel" data-pptx="roundrect">
      <div class="panel-top">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(right.get('title', ''))}</div>
        </div>
        {f'<div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right["pill"])}</div>' if right.get("pill") else ''}
      </div>
      {"".join(r_blocks)}
    </div>"""

    parts.append(f'<section class="split-2 asym">{left_html}{right_html}</section>')
    return "\n".join(parts)


def render_projects_dashboard(slide: dict[str, Any], theme: dict[str, str]) -> str:
    parts = [render_kpi_ribbon(slide.get("kpis", []))]
    left = slide.get("left_chart", {})
    right = slide.get("right_panel", {})

    bar_grads = [
        f"linear-gradient(90deg, {theme['g1']}, {theme['g2']})",
        f"linear-gradient(90deg, {theme['g2']}, {theme['g3']})",
        f"linear-gradient(90deg, {theme['g2']}, {theme['g4']})",
        f"linear-gradient(90deg, {theme['g3']}, {theme['g4']})",
        f"linear-gradient(90deg, {theme['g3']}, {theme['g5']})",
        f"linear-gradient(90deg, {theme['g4']}, {theme['g5']})",
        f"linear-gradient(90deg, {theme['g4']}, {theme['g5']})",
    ]
    series = left.get("series", [])
    mx = max((abs(safe_float(x.get("value"))) for x in series), default=1.0) or 1.0
    unit = left.get("unit", "")
    rows_html = []
    for idx, it in enumerate(series):
        v = safe_float(it.get("value"))
        pct = max(6.0, min(100.0, abs(v) / mx * 100.0))
        grad = bar_grads[min(idx, len(bar_grads) - 1)]
        vcls = "hbar-val top1" if idx == 0 else "hbar-val"
        vstr = it.get("display") or f"{v:g}{unit}"
        rows_html.append(f"""
        <div class="hbar-row">
          <div class="hbar-cat" data-qa="leaf" data-pptx="text">{e(it['label'])}</div>
          <div class="hbar-track" data-pptx="roundrect">
            <div class="hbar-fill" style="width:{pct:.1f}%; background:{grad};" data-pptx="grad-roundrect"></div>
          </div>
          <div class="{vcls}" data-qa="leaf" data-pptx="text">{e(vstr)}</div>
        </div>""")

    left_html = f"""
    <div class="clean-panel" data-pptx="roundrect">
      <div class="panel-top">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(left.get('title', ''))}</div>
        </div>
        <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left.get('unit_label', ''))}</div>
      </div>
      <div class="hbar-list">{"".join(rows_html)}</div>
    </div>"""

    r_blocks = []
    if right.get("top_chevrons"):
        cg = right["top_chevrons"]
        c_items = "".join(
            f'<div class="chevron-box c{idx % 3}" data-pptx="{"pentagon" if idx == 0 else "chevron"}"><div class="chev-title" data-qa="leaf" data-pptx="text">{e(ch["title"])}</div><div class="chev-sub" data-qa="leaf" data-pptx="text">{e(ch["sub"])}</div></div>'
            for idx, ch in enumerate(cg.get("items", []))
        )
        r_blocks.append(f"""
        <div>
          <div class="sub-heading"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(cg['title'])}</span></div>
          <div class="chevron-row" style="grid-template-columns: repeat({max(1, len(cg.get('items', [])))}, 1fr);">{c_items}</div>
        </div>""")

    if right.get("other_tiles"):
        og = right["other_tiles"]
        t_items = "".join(
            f'<div class="mini-metric-tile t{idx % 4}" data-pptx="roundrect"><div class="mm-val" data-qa="leaf" data-pptx="text">{e(o["value"])}</div><div class="mm-name" data-qa="leaf" data-pptx="text">{e(o["name"])}</div></div>'
            for idx, o in enumerate(og.get("items", []))
        )
        r_blocks.append(f"""
        <div>
          <div class="sub-heading"><span class="sub-diamond"></span><span data-qa="leaf" data-pptx="text">{e(og['title'])}</span></div>
          <div class="mini-metric-grid" style="grid-template-columns: repeat({len(og.get('items', []))}, 1fr);">{t_items}</div>
        </div>""")

    if right.get("hero_badge"):
        hb = right["hero_badge"]
        mtags = "".join(f'<span class="mini-tag" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for t in hb.get("tags", []))
        r_blocks.append(f"""
        <div class="hero-badge-card" data-pptx="roundrect">
          <div class="red-square-badge" data-qa="leaf" data-pptx="roundrect-text">{e(hb['badge'])}</div>
          <div class="badge-card-right">
            <div class="badge-card-title" data-qa="leaf" data-pptx="text">{e(hb['title'])}</div>
            <div class="mini-tags">{mtags}</div>
          </div>
        </div>""")

    right_html = f"""
    <div class="clean-panel" data-pptx="roundrect">
      <div class="panel-top">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(right.get('title', ''))}</div>
        </div>
        {f'<div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right["pill"])}</div>' if right.get("pill") else ''}
      </div>
      {"".join(r_blocks)}
    </div>"""

    parts.append(f'<section class="split-2">{left_html}{right_html}</section>')
    if slide.get("bottom_banner"):
        b = slide["bottom_banner"]
        parts.append(f"""
        <section class="bottom-strip" data-pptx="roundrect">
          <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b['label'])}</div>
          <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b['text'])}</div>
        </section>""")
    return "\n".join(parts)


def render_strategic_house(slide: dict[str, Any]) -> str:
    """战略架构三层异构骨架（P14 九方面重点工作：上三引擎箭头 -> 中左右异构双翼 -> 下三底线渐变托盘）。"""
    top = slide.get("top_engines", {})
    mid_l = slide.get("mid_left", {})
    mid_r = slide.get("mid_right", {})
    base = slide.get("base_pillars", [])

    # 顶层：3 个梯度斜切引擎块
    eng_items = []
    for idx, eng in enumerate(top.get("items", [])[:3]):
        eng_items.append(f"""
        <div class="engine-chevron e{idx}" data-pptx="{"pentagon" if idx == 0 else "chevron"}">
          <div class="eng-top">
            <div class="eng-title" data-qa="leaf" data-pptx="text">{e(eng['title'])}</div>
            <div class="eng-num" data-qa="leaf" data-pptx="text">{e(eng['num'])}</div>
          </div>
          <div class="eng-desc" data-qa="leaf" data-pptx="text">{e(eng['desc'])}</div>
          <div class="eng-kpi" data-qa="leaf" data-pptx="roundrect-text">{e(eng['metric'])}</div>
        </div>""")

    top_html = f"""
    <section class="arch-top-band" data-pptx="roundrect">
      <div class="arch-band-head">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(top.get('title', ''))}</div>
        </div>
        <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(top.get('pill', ''))}</div>
      </div>
      <div class="engine-row">{"".join(eng_items)}</div>
    </section>"""

    # 中层左翼：红/蓝实心大标签条（对齐标杆图一“四包/五图/五清单”视觉力量感）
    rows_l = []
    for idx, r in enumerate(mid_l.get("rows", [])):
        pcls = "solid-tag-pill red" if r.get("red") else "solid-tag-pill blue"
        rows_l.append(f"""
        <div class="solid-tag-row" data-pptx="roundrect">
          <div class="{pcls}" data-pptx="grad-roundrect">
            <div class="stp-code" data-qa="leaf" data-pptx="text">{e(r['num'])}</div>
            <div class="stp-title" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
          </div>
          <div class="stp-body">
            <div class="stp-desc" data-qa="leaf" data-pptx="text">{e(r['desc'])}</div>
            <div class="stp-metric" data-qa="leaf" data-pptx="text">{e(r['metric'])}</div>
          </div>
        </div>""")
    mid_l_html = f"""
    <div class="tag-rows-panel" data-pptx="roundrect">
      <div class="arch-band-head">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(mid_l.get('title', ''))}</div>
        </div>
        <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(mid_l.get('pill', ''))}</div>
      </div>
      {"".join(rows_l)}
    </div>"""

    # 中层右翼：改革攻坚双指标大卡 + 三维度胶囊（视觉节奏停顿）
    rkpis = "".join(
        f'<div class="reform-kpi-box" data-pptx="roundrect"><div class="{"rk-val" if k.get("red") else "rk-val blue"}" data-qa="leaf" data-pptx="text">{e(k["value"])}</div><div class="rk-lab" data-qa="leaf" data-pptx="text">{e(k["label"])}</div></div>'
        for k in mid_r.get("kpis", [])[:2]
    )
    rpills = "".join(
        f'<span class="{"pill-hero" if idx == 0 else "pill-soft"}" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>'
        for idx, t in enumerate(mid_r.get("tags", []))
    )
    mid_r_html = f"""
    <div class="reform-hub" data-pptx="roundrect">
      <div class="arch-band-head">
        <div class="panel-title-wrap">
          <div class="red-bar" data-pptx="rect"></div>
          <div class="panel-title" data-qa="leaf" data-pptx="text">{e(mid_r.get('title', ''))}</div>
        </div>
        <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(mid_r.get('pill', ''))}</div>
      </div>
      <div class="reform-kpis">{rkpis}</div>
      <div class="reform-desc-box" data-qa="leaf" data-pptx="roundrect-text">{e(mid_r.get('desc', ''))}</div>
      <div class="reform-pills-grid" style="grid-template-columns: repeat({max(1, len(mid_r.get('tags', [])))}, 1fr);">{rpills}</div>
    </div>"""

    # 底层：三大底线深蓝渐变厚实托盘
    base_items = "".join(f"""
        <div class="base-pillar" data-pptx="roundrect">
          <div class="bp-top">
            <div class="bp-title" data-qa="leaf" data-pptx="text">{e(b['num'])} · {e(b['title'])}</div>
            <div class="bp-tag" data-qa="leaf" data-pptx="roundrect-text">{e(b['tag'])}</div>
          </div>
          <div class="bp-desc" data-qa="leaf" data-pptx="text">{e(b['desc'])}</div>
          <div class="bp-metric" data-qa="leaf" data-pptx="text">{e(b['metric'])}</div>
        </div>""" for b in base[:3])

    return f"""
    <div class="arch-wrap">
      {top_html}
      <section class="arch-mid">{mid_l_html}{mid_r_html}</section>
      <section class="arch-base" data-pptx="grad-roundrect">{base_items}</section>
    </div>"""


SUPPORTED_LAYOUTS: list[str] = [
    # 封面与封底
    "cover", "ending",
    # v7.0 编辑风 & 实景渐变遮罩主力骨架
    "review-editorial", "highlights-infographic", "culture-city-gallery",
    "invest-dataviz", "livelihood-triad", "problems-matrix",
    "outlook-matrix", "blueprint-arch", "targets-dataviz", "waterfall-split",
    # 核心高密度骨架
    "dashboard-split", "projects-dashboard", "strategic-house",
    # 复合图式骨架
    "radial-monolith", "ascending-stairs", "funnel-split", "multi-chart-wall",
    "center-pyramid", "arrow-notched-rows", "signpost-compare", "fan-arch", "left-monolith-grid",
    # 多板块混排骨架
    "review-composite", "highlights-bento", "targets-composite",
    # 经典扩展骨架
    "mech-hub", "five-highlights", "collab-industry", "three-col-photo",
    "invest-reform", "three-bands", "diagnostic-rows", "quadrant-focus",
    "hierarchy-blueprint", "targets-split",
]


def build_slide_html(slide: dict[str, Any], idx: int, total: int, deck_meta: dict[str, Any]) -> str:
    theme = get_theme(deck_meta.get("theme", "sky_gov_red"), deck_meta.get("theme_overrides"))
    layout = slide.get("layout", "dashboard-split")

    helpers = {
        "e": e,
        "safe_float": safe_float,
        "icon_svg": icon_svg,
        "render_inline": render_inline_emphasis,
        "render_glow_kpi_row": render_glow_kpi_row,
        "render_kpi_ribbon": render_kpi_ribbon,
        "ring_gauge_svg": ring_gauge_svg,
    }

    if layout in ("cover", "ending"):
        inner = render_extra_layout(layout, slide, theme, helpers)
    else:
        if layout == "dashboard-split":
            body_html = render_dashboard_split(slide, theme)
        elif layout == "projects-dashboard":
            body_html = render_projects_dashboard(slide, theme)
        elif layout == "strategic-house":
            body_html = render_strategic_house(slide)
        else:
            body_html = render_editorial_layout(layout, slide, theme, helpers)
            if body_html is None:
                body_html = render_editorial_ext_layout(layout, slide, theme, helpers)
            if body_html is None:
                body_html = render_composite_layout(layout, slide, theme, helpers)
            if body_html is None:
                body_html = render_diagram_layout(layout, slide, theme, helpers)
            if body_html is None:
                body_html = render_extra_layout(layout, slide, theme, helpers)
            if body_html is None:
                raise ValueError(
                    f"Unsupported layout: '{layout}'. 可用骨架（共 {len(SUPPORTED_LAYOUTS)} 个）："
                    f"{', '.join(SUPPORTED_LAYOUTS)}"
                )

        is_editorial = str(deck_meta.get("style", "")).strip().lower() == "editorial"
        slide_cls = "slide style-editorial" if is_editorial else "slide"
        inner = f"""
        <div class="{slide_cls}" data-pptx="rect">
          {render_header(slide, is_editorial=is_editorial)}
          {render_lead(slide, is_editorial=is_editorial)}
          <main class="body">{body_html}</main>
          {render_footer(slide, idx, total, deck_meta)}
        </div>"""

    custom_font = str(deck_meta.get("font") or "").strip()
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>{e(slide.get('title', f'Slide {idx}'))}</title>
<style>{base_css(theme, custom_font=custom_font)}</style>
</head>
<body>
{inner}
</body>
</html>"""
