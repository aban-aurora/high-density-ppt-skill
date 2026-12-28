# -*- coding: utf-8 -*-
"""高密度 PPT v5.0 矢量异形几何图形库（100% SVG 渲染 + 3x 透明直出 PPTX，文字保持原生可编辑）。

打破“圆形/柱状/倒三角/方块/胶囊”单调局限，提供 6 类高质感几何载体：
1. semi_gauge_svg      ：180° 半圆弧形速度仪表盘（替代单一全圆环）
2. hexagon_svg         ：渐变六边形蜂窝盾/徽章（支持实心与描边）
3. shield_crest_svg    ：政务荣誉/安全底线大盾牌徽章
4. radar_web_svg       ：五维量化对标雷达蛛网图（真实比例绘制多边形与警报顶点）
5. diamond_compass_svg ：双层立体菱形罗盘枢纽（带四向导引尖角）
6. chamfer_card_svg    ：斜切八角科技卡片 / 倾斜平行四边形玻璃带 / 梯形对拼翼
"""
from __future__ import annotations

import math
from typing import Sequence


def semi_gauge_svg(
    pct: float,
    gid: str,
    c1: str,
    c2: str,
    track: str = "#DCEBFB",
    w: int = 160,
    h: int = 96,
    tick_color: str = "#9EC3EA",
) -> str:
    """180° 半圆弧形仪表盘（视觉轻盈有动势，打破全圆环重复感）。"""
    cx, cy, r = w / 2, h - 12, min(w / 2 - 14, h - 22)
    semi_circ = math.pi * r
    ratio = max(0.06, min(1.0, float(pct) / 100.0))
    dash = semi_circ * ratio
    gap = semi_circ - dash + 8
    d = f"M {cx - r:.1f} {cy:.1f} A {r:.1f} {r:.1f} 0 0 1 {cx + r:.1f} {cy:.1f}"
    # 刻度小点
    ticks = []
    for deg in (180, 135, 90, 45, 0):
        rad = math.radians(deg)
        tx = cx + (r + 9) * math.cos(rad)
        ty = cy - (r + 9) * math.sin(rad)
        ticks.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.2" fill="{tick_color}"/>')
    return (
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'{"".join(ticks)}'
        f'<path d="{d}" fill="none" stroke="{track}" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="{d}" fill="none" stroke="url(#{gid})" stroke-width="12" stroke-linecap="round" '
        f'stroke-dasharray="{dash:.1f} {gap:.1f}"/>'
        f'</svg>'
    )


def hexagon_svg(
    w: int,
    h: int,
    gid: str,
    c1: str,
    c2: str,
    stroke: str = "none",
    stroke_w: float = 0,
    pointy: bool = False,
) -> str:
    """标准正六边形渐变矢量图（平顶或尖顶，适合蜂窝阵/产业盾/生态勋章）。"""
    pad = max(2.0, stroke_w)
    cx, cy = w / 2.0, h / 2.0
    rx, ry = w / 2.0 - pad, h / 2.0 - pad
    pts = []
    start = -90.0 if pointy else 0.0
    for i in range(6):
        ang = math.radians(start + i * 60.0)
        pts.append(f"{cx + rx * math.cos(ang):.1f},{cy + ry * math.sin(ang):.1f}")
    poly = " ".join(pts)
    st_attr = f'stroke="{stroke}" stroke-width="{stroke_w}"' if stroke != "none" and stroke_w > 0 else ""
    return (
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<polygon points="{poly}" fill="url(#{gid})" {st_attr} stroke-linejoin="round"/>'
        f'</svg>'
    )


def shield_crest_svg(w: int, h: int, gid: str, c1: str = "#0A3E96", c2: str = "#1C7FE0", rim: str = "#FFE48A") -> str:
    """盾形徽章（适合安全底线、重大防线、核心领军大数字载体）。"""
    d = (
        f"M {w*0.5:.1f} {h*0.04:.1f} "
        f"L {w*0.92:.1f} {h*0.18:.1f} "
        f"L {w*0.88:.1f} {h*0.56:.1f} "
        f"Q {w*0.82:.1f} {h*0.84:.1f} {w*0.5:.1f} {h*0.96:.1f} "
        f"Q {w*0.18:.1f} {h*0.84:.1f} {w*0.12:.1f} {h*0.56:.1f} "
        f"L {w*0.08:.1f} {h*0.18:.1f} Z"
    )
    inner = (
        f"M {w*0.5:.1f} {h*0.10:.1f} "
        f"L {w*0.85:.1f} {h*0.22:.1f} "
        f"L {w*0.82:.1f} {h*0.55:.1f} "
        f"Q {w*0.77:.1f} {h*0.78:.1f} {w*0.5:.1f} {h*0.89:.1f} "
        f"Q {w*0.23:.1f} {h*0.78:.1f} {w*0.18:.1f} {h*0.55:.1f} "
        f"L {w*0.15:.1f} {h*0.22:.1f} Z"
    )
    return (
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<path d="{d}" fill="url(#{gid})" stroke="{rim}" stroke-width="2.5" stroke-linejoin="round"/>'
        f'<path d="{inner}" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="1.5" stroke-linejoin="round"/>'
        f'</svg>'
    )


def radar_web_svg(
    ratios: Sequence[float],
    gid: str,
    w: int = 230,
    h: int = 220,
    fill_color: str = "rgba(223, 45, 36, 0.24)",
    stroke_color: str = "#DF2D24",
    ref_color: str = "#1874D5",
    grid_fill: str = "#F4F9FF",
    grid_stroke: str = "#C5DCF6",
) -> str:
    """多维量化对标雷达蛛网图（对标 02_预览 韧性供应链雷达，真实数值比例可视化）。"""
    n = max(3, len(ratios))
    cx, cy = w / 2.0, h / 2.0 + 4
    r_max = min(w, h) * 0.40

    def pt(idx: int, frac: float) -> tuple[float, float]:
        ang = math.radians(-90.0 + idx * 360.0 / n)
        return cx + r_max * frac * math.cos(ang), cy + r_max * frac * math.sin(ang)

    rings = []
    for lvl in (1.0, 0.72, 0.44, 0.20):
        pts = " ".join(f"{pt(i, lvl)[0]:.1f},{pt(i, lvl)[1]:.1f}" for i in range(n))
        fill = grid_fill if lvl == 1.0 else "none"
        rings.append(f'<polygon points="{pts}" fill="{fill}" stroke="{grid_stroke}" stroke-width="1.4"/>')

    axes = []
    for i in range(n):
        x2, y2 = pt(i, 1.0)
        axes.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{grid_stroke}" stroke-width="1.2"/>')

    # 对标基准虚线（全市/标杆参考圈 0.85）
    ref_pts = " ".join(f"{pt(i, 0.86)[0]:.1f},{pt(i, 0.86)[1]:.1f}" for i in range(n))
    ref_poly = f'<polygon points="{ref_pts}" fill="none" stroke="{ref_color}" stroke-width="1.8" stroke-dasharray="5 4"/>'

    # 实际值多边形（最小保留 0.14 视觉可见度，同时用真实相对比例区分高低）
    data_coords = [pt(i, max(0.14, min(0.95, float(ratios[i])))) for i in range(n)]
    data_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in data_coords)
    data_poly = f'<polygon points="{data_pts}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="2.6" stroke-linejoin="round"/>'
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{stroke_color}" stroke="#FFFFFF" stroke-width="1.8"/>' for x, y in data_coords)

    return (
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
        f'{"".join(rings)}{"".join(axes)}{ref_poly}{data_poly}{dots}</svg>'
    )


def diamond_compass_svg(size: int = 236, gid: str = "dc_p10", theme: dict[str, str] | None = None) -> str:
    """双层立体菱形罗盘枢纽（45° 旋转几何尖角 + 四向导航箭头，彻底取代圆球）。"""
    c = size / 2.0
    r_out = size * 0.47
    r_in = size * 0.39
    outer = f"{c:.1f},{c - r_out:.1f} {c + r_out:.1f},{c:.1f} {c:.1f},{c + r_out:.1f} {c - r_out:.1f},{c:.1f}"
    inner = f"{c:.1f},{c - r_in:.1f} {c + r_in:.1f},{c:.1f} {c:.1f},{c + r_in:.1f} {c - r_in:.1f},{c:.1f}"
    # 四向小导引三角（指入四个象限）
    d = r_out * 0.56
    c1, c2, c3, c4 = "#1C7FE0", "#166CD1", "#0E50AD", "#093B8E"
    bdr = "#BBD6F5"
    if theme:
        c1 = theme.get("main", c1)
        c2 = theme.get("head", c2)
        c3 = theme.get("g2", c3)
        c4 = theme.get("g1", c4)
        bdr = theme.get("border", bdr)
    pointers = (
        f'<polygon points="{c-d-6:.1f},{c-d-6:.1f} {c-d+8:.1f},{c-d-2:.1f} {c-d-2:.1f},{c-d+8:.1f}" fill="{c1}"/>'
        f'<polygon points="{c+d+6:.1f},{c-d-6:.1f} {c+d-8:.1f},{c-d-2:.1f} {c+d+2:.1f},{c-d+8:.1f}" fill="{c2}"/>'
        f'<polygon points="{c-d-6:.1f},{c+d+6:.1f} {c-d+8:.1f},{c+d+2:.1f} {c-d-2:.1f},{c+d-8:.1f}" fill="{c3}"/>'
        f'<polygon points="{c+d+6:.1f},{c+d+6:.1f} {c+d-8:.1f},{c+d+2:.1f} {c+d+2:.1f},{c+d-8:.1f}" fill="{c4}"/>'
    )
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c4}"/><stop offset="55%" stop-color="{c3}"/><stop offset="100%" stop-color="{c1}"/>'
        f'</linearGradient></defs>'
        f'{pointers}'
        f'<polygon points="{outer}" fill="#FFFFFF" stroke="{bdr}" stroke-width="2" stroke-linejoin="round"/>'
        f'<polygon points="{inner}" fill="url(#{gid})" stroke="#FFE48A" stroke-width="2.2" stroke-linejoin="round"/>'
        f'</svg>'
    )


def parallelogram_svg(w: int, h: int, gid: str, c1: str, c2: str, skew: int = 20, stroke: str = "rgba(255,255,255,0.32)") -> str:
    """斜切平行四边形玻璃/渐变带（带来向前推进的动态几何张力）。"""
    pts = f"{skew},2 {w-2},2 {w-skew},{h-2} 2,{h-2}"
    return (
        f'<svg width="100%" height="100%" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<polygon points="{pts}" fill="url(#{gid})" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round"/>'
        f'</svg>'
    )


def chamfer_box_svg(w: int, h: int, gid: str, c1: str, c2: str, cut: int = 18, stroke: str = "#CBE0F7", stroke_w: float = 1.6) -> str:
    """斜切八角科技卡背景（左上/右下或右上/左下 45° 切角，摆脱圆角方块千篇一律）。"""
    pts = f"{cut},1 {w-1},1 {w-1},{h-cut} {w-cut},{h-1} 1,{h-1} 1,{cut}"
    return (
        f'<svg width="100%" height="100%" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<polygon points="{pts}" fill="url(#{gid})" stroke="{stroke}" stroke-width="{stroke_w}" stroke-linejoin="round"/>'
        f'</svg>'
    )


def trapezoid_wing_svg(w: int, h: int, gid: str, c1: str, c2: str, slant_right: bool = True, cut: int = 34) -> str:
    """斜拼梯形战略翼（左右两块斜边相向咬合，富有建筑力量感）。"""
    if slant_right:
        pts = f"2,2 {w-2},2 {w-cut},{h-2} 2,{h-2}"
    else:
        pts = f"{cut},2 {w-2},2 {w-2},{h-2} 2,{h-2}"
    return (
        f'<svg width="100%" height="100%" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<polygon points="{pts}" fill="url(#{gid})" stroke="none"/>'
        f'</svg>'
    )
