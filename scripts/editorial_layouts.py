# -*- coding: utf-8 -*-
"""高密度 PPT v4.0 编辑风/信息图视觉突破引擎（去套娃 + 图标图表化 + 0 横向空洞 + 材质对比）。

核心突破（直接解决“像后台卡片堆砌、缺少图形语言、横条中间有空白”三大痛点）：
1. 彻底去套娃：拆掉重复的“白框+红竖条+浅蓝胶囊”嵌套外壳，按页切换开放全景带 / 无框编辑区 / 深蓝纵脊 / 摄影材质带；
2. 真正图形化：内建四扇区环形闭环图 SVG、带标尺水平对比柱图、2026→2027 双轨对比进度条、语义矢量图标徽章、实景摄影条；
3. 零横向空白：消灭“左字—大段空白—右数字”的拉长空心条，改用双轨对比条或三列竖向图标阵；
4. 蓝主红点纪律：大面积色块 100% 蓝系梯度渐变，红仅用于语义高光（关键数字、国家级荣誉、重大节点、底线警戒环）。
"""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from shape_svgs import chamfer_box_svg, hexagon_svg, semi_gauge_svg

EDITORIAL_CSS = """
/* ========== v4.0 通用编辑风组件（去套娃、轻分割、图标化） ========== */
.ed-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.ed-sec-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
  flex-shrink: 0;
}
.ed-sec-left { display: flex; align-items: center; gap: 10px; }
.ed-num-tag {
  padding: 3px 10px;
  border-radius: 6px;
  background: linear-gradient(120deg, var(--g1), var(--g3));
  color: #FFFFFF;
  font-size: 16px;
  font-weight: 800;
  letter-spacing: 0.4px;
}
.ed-sec-title { font-size: 23px; font-weight: 800; color: var(--g1); line-height: 1.2; }
.ed-sec-note { font-size: 16px; font-weight: 700; color: var(--muted); }

/* ========== P02：review-editorial（全景图标带 + 四扇区闭环图 + 无框表 + 4 实景摄影带） ========== */
.p2e-ribbon {
  background: #FFFFFF;
  border-radius: 14px;
  border-bottom: 2.5px solid var(--border);
  padding: 13px 20px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  box-shadow: 0 5px 18px rgba(var(--g2-rgb), 0.06);
  flex-shrink: 0;
}
.p2e-kpi {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 0 18px;
  border-right: 1.5px solid var(--border);
}
.p2e-kpi:first-child { padding-left: 4px; }
.p2e-kpi:last-child { border-right: none; padding-right: 4px; }
.p2e-ico {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #FFFFFF;
  flex-shrink: 0;
  box-shadow: 0 6px 14px rgba(var(--shadow-rgb), 0.22);
}
.p2e-ico.c0 { background: linear-gradient(135deg, var(--g1), var(--g2)); }
.p2e-ico.c1 { background: linear-gradient(135deg, var(--g2), var(--main)); }
.p2e-ico.c2 { background: linear-gradient(135deg, var(--g3), var(--g4)); }
.p2e-ico.c3 { background: linear-gradient(135deg, var(--deep), var(--g3)); }
.p2e-k-val { font-size: 40px; font-weight: 800; color: var(--g1); line-height: 1.24; letter-spacing: -0.4px; }
.p2e-k-lab { font-size: 17px; font-weight: 800; color: var(--ink); line-height: 1.25; }
.p2e-k-sub { font-size: 13.5px; font-weight: 600; color: var(--muted); margin-top: 1px; }

.p2e-mid {
  flex: 1;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 24px;
  min-height: 0;
}
.p2e-left-open {
  background: linear-gradient(145deg, rgba(255,255,255,0.96) 0%, var(--tint) 100%);
  border-radius: 16px;
  padding: 14px 22px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  min-height: 0;
}
.p2e-cycle-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 420px 1fr;
  gap: 16px;
  align-items: center;
  min-height: 0;
}
.p2e-cycle-box {
  position: relative;
  width: 410px;
  height: 410px;
  margin: 0 auto;
}
.p2e-cycle-svg { width: 410px; height: 410px; display: block; }
.p2e-cycle-center {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  width: 144px;
  height: 144px;
  border-radius: 50%;
  background: #FFFFFF;
  box-shadow: 0 8px 22px rgba(var(--shadow-rgb), 0.16);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 6px;
}
.p2e-cc-v { font-size: 24px; font-weight: 800; color: var(--g1); line-height: 1.22; }
.p2e-cc-l { font-size: 15px; font-weight: 700; color: var(--muted); margin-top: 2px; }
.ed-cycle-label {
  position: absolute;
  width: 118px;
  text-align: center;
  color: #FFFFFF;
  pointer-events: none;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
}
.ed-cl-t { font-size: 20px; font-weight: 800; color: #FFFFFF; line-height: 1.2; }
.ed-cl-s { font-size: 13.5px; font-weight: 600; color: rgba(255,255,255,0.92); line-height: 1.2; }

.p2e-mech-col {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  height: 100%;
  padding: 8px 0;
}
.p2e-mech-row {
  flex: 1;
  background: linear-gradient(95deg, var(--soft) 0%, var(--tint) 100%);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 16px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.p2e-mech-row.m0 {}
.p2e-mech-row.m1 {}
.p2e-mech-row.m2 {}
.p2e-mr-tag {
  width: 114px;
  flex-shrink: 0;
  text-align: center;
  padding: 8px 6px;
  border-radius: 8px;
  background: linear-gradient(135deg, var(--deep), var(--g3));
  color: #FFFFFF;
  font-size: 18px;
  font-weight: 800;
}
.p2e-mr-t { font-size: 18px; font-weight: 800; color: var(--ink); line-height: 1.32; }
.p2e-mr-s { font-size: 15.5px; font-weight: 700; color: var(--a2); margin-top: 3px; line-height: 1.28; }

.p2e-right-open {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  min-height: 0;
}
.ed-open-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  background: #FFFFFF;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 5px 16px rgba(var(--g2-rgb), 0.06);
}
.ed-open-table thead th {
  background: linear-gradient(95deg, var(--g1), var(--head));
  color: #FFFFFF;
  font-size: 18px;
  font-weight: 800;
  padding: 11px 16px;
  text-align: left;
}
.ed-open-table tbody tr:nth-child(odd) td { background: #FFFFFF; }
.ed-open-table tbody tr:nth-child(even) td { background: var(--soft); }
.ed-open-table tbody td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--ice-deep);
  vertical-align: middle;
}
.ed-open-table tbody tr:last-child td { border-bottom: none; }

.p2e-dual-grad {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.p2e-dg-box {
  border-radius: 12px;
  padding: 14px 18px;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 6px 16px rgba(var(--shadow-rgb), 0.16);
}
.p2e-dg-box.b0 { background: linear-gradient(125deg, var(--g1), var(--g2)); }
.p2e-dg-box.b1 { background: linear-gradient(125deg, var(--g2), var(--main)); }
.p2e-dg-t { font-size: 20px; font-weight: 800; color: #FFFFFF; line-height: 1.25; }
.p2e-dg-s { font-size: 15px; font-weight: 600; color: rgba(255,255,255,0.92); margin-top: 2px; line-height: 1.3; }

.p2e-note-bar {
  background: linear-gradient(95deg, var(--accent-soft) 0%, #FFFFFF 100%);
  border: 1px solid var(--accent-border);
  border-radius: 10px;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 4px 12px rgba(var(--g2-rgb), 0.05);
}

.p2e-photos {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  height: 186px;
  flex-shrink: 0;
}
.p2e-photo-card {
  border-radius: 12px;
  overflow: hidden;
  background: #FFFFFF;
  display: flex;
  flex-direction: column;
  box-shadow: 0 6px 18px rgba(var(--shadow-rgb), 0.12);
}
.ed-photo-cap {
  background: linear-gradient(95deg, var(--g1), var(--g3));
  padding: 7px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}
.p2e-pc-t { font-size: 18px; font-weight: 800; color: #FFFFFF; }
.p2e-pc-s { font-size: 14.5px; font-weight: 600; color: rgba(255,255,255,0.9); }
.p2e-photo-img {
  width: 100%;
  flex: 1;
  min-height: 0;
  object-fit: cover;
  display: block;
}

/* ========== P04：highlights-infographic（顶部横向对比柱图 + 去套娃四象限图文阵，0 横向空洞） ========== */
.p4e-top {
  display: grid;
  grid-template-columns: 390px 1fr;
  gap: 18px;
  height: 224px;
  flex-shrink: 0;
}
.p4e-hero {
  background: linear-gradient(135deg, var(--g1) 0%, var(--g2) 62%, var(--main) 100%);
  border-radius: 14px;
  padding: 20px 24px;
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 8px 20px rgba(var(--shadow-rgb), 0.22);
}
.p4e-hero-top { display: flex; align-items: center; gap: 10px; }
.p4e-hero-tag { font-size: 17px; font-weight: 800; color: #FFE07A; }
.p4e-hero-title { font-size: 28px; font-weight: 800; color: #FFFFFF; line-height: 1.25; }
.p4e-hero-sub { font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.93); line-height: 1.38; }

.p4e-chart-zone {
  background: #FFFFFF;
  border-radius: 14px;
  padding: 14px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 5px 16px rgba(var(--g2-rgb), 0.06);
}
.p4e-chart-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}
.p4e-bar-row {
  display: grid;
  grid-template-columns: 185px 1fr 255px;
  align-items: center;
  gap: 16px;
}
.p4e-br-name { font-size: 20px; font-weight: 800; color: var(--ink); text-align: right; }
.p4e-br-track {
  height: 34px;
  background: linear-gradient(90deg, var(--soft) 0%, var(--tint) 100%);
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  align-items: center;
}
.p4e-br-fill {
  height: 100%;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding-right: 12px;
  color: #FFFFFF;
  font-size: 20px;
  font-weight: 800;
}
.p4e-br-fill.b0 { background: linear-gradient(90deg, var(--g1), var(--g3)); }
.p4e-br-fill.b1 { background: linear-gradient(90deg, var(--g2), var(--main)); }
.p4e-br-fill.b2 { background: linear-gradient(90deg, var(--head), var(--g3)); }
.p4e-br-note { font-size: 16.5px; font-weight: 700; color: var(--muted); }
.p4e-br-note.em { color: var(--a2); }

.p4e-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 1.04fr 0.96fr;
  grid-template-rows: 1fr 1fr;
  gap: 16px 20px;
  min-height: 0;
}
.ed-zone {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 14px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.ed-zone.z2 {}
.ed-zone.z3 {}
.ed-zone.z4 {}
.ed-zone.z5 {}

.p4e-z2-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  flex: 1;
  align-items: center;
}
.p4e-ico-stat {
  background: linear-gradient(135deg, var(--tint) 0%, var(--ice) 100%);
  border-radius: 12px;
  padding: 14px 18px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.p4e-is-val { font-size: 42px; font-weight: 800; color: var(--g1); line-height: 1.38; letter-spacing: -0.4px; }
.p4e-is-lab { font-size: 15px; font-weight: 700; color: var(--muted); margin-top: 2px; }
.p4e-rail {
  display: flex;
  align-items: center;
  gap: 12px;
  padding-top: 8px;
  border-top: 1.5px dashed var(--border);
}

.p4e-z3-body {
  flex: 1;
  display: grid;
  grid-template-columns: 245px 1fr;
  gap: 16px;
  align-items: stretch;
  min-height: 0;
}
.p4e-shield {
  position: relative;
  width: 245px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.p4e-hex-overlay {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 12px 24px;
  gap: 2px;
}
.p4e-trio-cols {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  align-items: center;
  background: var(--tint);
  border-radius: 12px;
  padding: 10px 8px;
}
.p4e-tc {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 4px 10px;
  gap: 6px;
  border-right: 1.5px solid var(--border);
}
.p4e-tc:last-child { border-right: none; }
.p4e-hex-ico {
  position: relative;
  width: 52px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.p4e-tc-val { font-size: 42px; font-weight: 800; color: var(--g1); line-height: 1.38; letter-spacing: -0.4px; }
.p4e-tc-val.red { color: var(--a2); }
.p4e-tc-lab { font-size: 15px; font-weight: 700; color: var(--muted); line-height: 1.28; }

.p4e-honor-list {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.p4e-h-item {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 14px;
  border-bottom: 1.5px solid var(--ice);
  padding: 6px 2px;
}
.p4e-h-item:last-child { border-bottom: none; }
.p4e-h-pill {
  padding: 6px 13px;
  border-radius: 7px;
  font-size: 17px;
  font-weight: 800;
  color: #FFFFFF;
  white-space: nowrap;
  flex-shrink: 0;
}
.p4e-h-pill.nat { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.p4e-h-pill.city { background: linear-gradient(95deg, var(--deep), var(--g3)); }
.p4e-h-txt { font-size: 19.5px; font-weight: 700; color: var(--ink); line-height: 1.3; }

.p4e-z5-trio {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 1fr 1.08fr;
  gap: 14px;
  align-items: stretch;
}
.p4e-z5-col {
  position: relative;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  gap: 4px;
}
.p4e-semi-wrap {
  position: relative;
  width: 176px;
  height: 108px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
}
.p4e-semi-txt {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 10px;
  text-align: center;
}
.p4e-z5-val { font-size: 44px; font-weight: 800; color: var(--a2); line-height: 1.38; letter-spacing: -0.4px; }
.p4e-z5-lab { font-size: 16px; font-weight: 800; color: var(--ink); line-height: 1.28; }
.p4e-z5-sub { font-size: 13.5px; font-weight: 600; color: var(--muted); }

/* ========== P12：targets-dataviz（左深蓝纵脊 + 右上双环与 2026→2027 真对比条 + 右下无框蓝头表） ========== */
.p12e-right {
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.p12e-top-zone {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1.06;
  box-shadow: 0 7px 20px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.p12e-inno-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 344px 1fr;
  gap: 18px;
  align-items: stretch;
  min-height: 0;
}
.p12e-ring-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.p12e-ring-pedestal {
  background: var(--tint);
  border-radius: 12px;
  padding: 10px 8px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 6px;
}
.p12e-cmp-list {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  min-height: 0;
}
.p12e-cmp-row {
  flex: 1;
  background: var(--tint);
  border-radius: 10px;
  padding: 8px 14px;
  display: grid;
  grid-template-columns: 242px 1fr 152px;
  align-items: center;
  gap: 14px;
}
.p12e-cr-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
.p12e-cr-ico {
  width: 36px;
  height: 36px;
  border-radius: 9px;
  background: linear-gradient(135deg, var(--deep), var(--g3));
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.p12e-cr-name { font-size: 18.5px; font-weight: 800; color: var(--ink); line-height: 1.24; }
.p12e-cr-mid { display: flex; flex-direction: column; gap: 5px; }
.p12e-bar-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 13.5px;
  font-weight: 700;
  color: var(--muted);
}
.p12e-delta { font-weight: 800; color: var(--a2); }
.p12e-delta.blue { color: var(--g2); }
.p12e-track-stack { display: flex; flex-direction: column; gap: 4px; }
.p12e-tr-bg {
  height: 9px;
  background: var(--ice-deep);
  border-radius: 999px;
  overflow: hidden;
}
.p12e-tr-base { height: 100%; background: var(--g5); border-radius: 999px; }
.p12e-tr-tgt { height: 100%; background: linear-gradient(90deg, var(--deep), var(--main)); border-radius: 999px; }
.p12e-tr-tgt.red { background: linear-gradient(90deg, var(--deep), var(--g3)); }
.p12e-cr-val { font-size: 31px; font-weight: 800; color: var(--g1); text-align: right; white-space: nowrap; }
.p12e-cr-val.red { color: var(--a2); }

.p12e-bot-wrap {
  flex: 0.94;
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  box-shadow: 0 7px 20px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.p12e-bot-wrap .ed-open-table {
  flex: 1;
  height: 100%;
}
.p12e-bot-wrap .ed-open-table tbody td {
  vertical-align: middle;
}
"""


def _sector_path(cx: float, cy: float, r_outer: float, r_inner: float, a0_deg: float, a1_deg: float) -> str:
    a0, a1 = math.radians(a0_deg), math.radians(a1_deg)
    x0o, y0o = cx + r_outer * math.cos(a0), cy + r_outer * math.sin(a0)
    x1o, y1o = cx + r_outer * math.cos(a1), cy + r_outer * math.sin(a1)
    x1i, y1i = cx + r_inner * math.cos(a1), cy + r_inner * math.sin(a1)
    x0i, y0i = cx + r_inner * math.cos(a0), cy + r_inner * math.sin(a0)
    large = 1 if (a1_deg - a0_deg) > 180 else 0
    return (
        f"M {x0o:.1f} {y0o:.1f} "
        f"A {r_outer:.1f} {r_outer:.1f} 0 {large} 1 {x1o:.1f} {y1o:.1f} "
        f"L {x1i:.1f} {y1i:.1f} "
        f"A {r_inner:.1f} {r_inner:.1f} 0 {large} 0 {x0i:.1f} {y0i:.1f} Z"
    )


def _four_sector_cycle_svg(theme: dict[str, str]) -> str:
    """四扇区同色系渐变环形闭环图 SVG（自动跟随当前主题 4 级主色梯度）。"""
    cx, cy = 205, 205
    r_out, r_in = 180, 82
    sectors = [
        (-177, -93, "sc0", theme["g1"], theme["g2"]),
        (-87, -3, "sc1", theme["g2"], theme["g3"]),
        (3, 87, "sc2", theme["head"], theme["main"]),
        (93, 177, "sc3", theme["deep"], theme["head"]),
    ]
    defs = "".join(
        f'<linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>'
        for _, _, gid, c1, c2 in sectors
    )
    paths = "".join(
        f'<path d="{_sector_path(cx, cy, r_out, r_in, a0, a1)}" fill="url(#{gid})"/>'
        for a0, a1, gid, _, _ in sectors
    )
    # 外圈精致顺时针轨道细弧
    orbit = (
        f'<circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="{theme["g5"]}" stroke-width="2.2" stroke-dasharray="18 10"/>'
        f'<polygon points="205,3 216,10 205,17" fill="{theme["g2"]}"/>'
        f'<polygon points="407,205 400,216 393,205" fill="{theme["g3"]}"/>'
        f'<polygon points="205,407 194,400 205,393" fill="{theme["head"]}"/>'
        f'<polygon points="3,205 10,194 17,205" fill="{theme["deep"]}"/>'
    )
    return (
        f'<svg class="p2e-cycle-svg" width="410" height="410" viewBox="0 0 410 410" aria-hidden="true">'
        f'<defs>{defs}</defs>{orbit}{paths}</svg>'
    )


def _img_uri(src: str) -> str:
    if not src:
        return ""
    p = Path(src)
    return p.resolve().as_uri() if p.exists() else ""


def render_editorial_layout(layout: str, slide: dict[str, Any], theme: dict[str, str], helpers: dict[str, Any]) -> str | None:
    e = helpers["e"]
    icon_svg = helpers["icon_svg"]
    ring_gauge_svg = helpers["ring_gauge_svg"]

    # ========== P02：review-editorial ==========
    if layout == "review-editorial":
        kpis = "".join(f"""
            <div class="p2e-kpi">
              <div class="p2e-ico c{i % 4}" data-pptx="grad-circle">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(k.get('icon', 'layers'), 28)}</span>
              </div>
              <div style="min-width:0;">
                <div class="p2e-k-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
                <div class="p2e-k-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
                <div class="p2e-k-sub" data-qa="leaf" data-pptx="text">{e(k['sub'])}</div>
              </div>
            </div>""" for i, k in enumerate(slide.get("top_kpis", [])[:4]))

        left = slide.get("left_panel", {})
        # 4 个象限文字与图标定位（精准落在 4 个扇区几何重心上）
        quad_pos = [
            (46, 74),    # 左上：稳进提质
            (246, 74),   # 右上：改革创新
            (246, 250),  # 右下：除险固安
            (46, 250),   # 左下：强企富民
        ]
        q_icons = ["trend", "spark", "shield", "heart"]
        sector_labels = []
        for idx, c in enumerate(left.get("chevrons", [])[:4]):
            lx, ly = quad_pos[idx]
            sector_labels.append(f"""
            <div class="ed-cycle-label" style="left:{lx}px;top:{ly}px;">
              <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE07A;">{icon_svg(c.get('icon', q_icons[idx]), 24)}</span>
              <div class="ed-cl-t" data-qa="leaf" data-pptx="text">{e(c['title'])}</div>
              <div class="ed-cl-s" data-qa="leaf" data-pptx="text">{e(c['sub'])}</div>
            </div>""")

        mech_rows = "".join(f"""
            <div class="p2e-mech-row m{i}" data-pptx="roundrect">
              <div class="p2e-mr-tag" data-qa="leaf" data-pptx="roundrect-text">{e(m['tag'])}</div>
              <div style="min-width:0;">
                <div class="p2e-mr-t" data-qa="leaf" data-pptx="text">{e(m['desc'])}</div>
                <div class="p2e-mr-s" data-qa="leaf" data-pptx="text">{e(m['metric'])}</div>
              </div>
            </div>""" for i, m in enumerate(left.get("mechanisms", [])[:3]))

        left_html = f"""
        <div class="p2e-left-open" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="red-bar" data-pptx="rect"></div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(left.get('note', ''))}</div>
          </div>
          <div class="p2e-cycle-grid">
            <div class="p2e-cycle-box">
              <div data-pptx="svg-gauge" style="width:410px;height:410px;">{_four_sector_cycle_svg(theme)}</div>
              <div class="p2e-cycle-center" data-pptx="grad-circle">
                <div class="p2e-cc-v" data-qa="leaf" data-pptx="text">{e(left.get('hub_value', ''))}</div>
                <div class="p2e-cc-l" data-qa="leaf" data-pptx="text">{e(left.get('hub_label', '核心闭环'))}</div>
              </div>
              {"".join(sector_labels)}
            </div>
            <div class="p2e-mech-col">{mech_rows}</div>
          </div>
        </div>"""

        right = slide.get("right_panel", {})
        tr_r = "".join(f"""
            <tr data-pptx="table-row">
              <td class="td-name" style="font-size:20px;" data-qa="leaf" data-pptx="text">{e(r['level'])}</td>
              <td class="td-val" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(r['val'])}</td>
              <td class="td-note" style="font-size:18px;" data-qa="leaf" data-pptx="text">{e(r['note'])}</td>
            </tr>""" for r in right.get("rows", []))
        d_icons = ["shield", "coin"]
        dbar = "".join(f"""
            <div class="p2e-dg-box b{i}" data-pptx="grad-roundrect">
              <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE07A;flex-shrink:0;">{icon_svg(c.get('icon', d_icons[i % 2]), 30)}</span>
              <div>
                <div class="p2e-dg-t" data-qa="leaf" data-pptx="text">{e(c['value'])}</div>
                <div class="p2e-dg-s" data-qa="leaf" data-pptx="text">{e(c['label'])}</div>
              </div>
            </div>""" for i, c in enumerate(right.get("dual_bar", [])[:2]))
        b = slide.get("bottom_banner", {})
        right_html = f"""
        <div class="p2e-right-open">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="red-bar" data-pptx="rect"></div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(right.get('note', ''))}</div>
          </div>
          <table class="ed-open-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (right.get("table_headers") or ["维度层级", "核心成果", "推进价值"])[:3])}</tr></thead>
            <tbody>{tr_r}</tbody>
          </table>
          <div class="p2e-dual-grad">{dbar}</div>
          <div class="p2e-note-bar" data-pptx="roundrect">
            <div class="bottom-strip-badge" style="font-size:16px;" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '总体成效'))}</div>
            <div class="bottom-strip-text" style="font-size:18.5px;" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
          </div>
        </div>"""

        def _p2e_photo(src: str, alt: str) -> str:
            u = _img_uri(src)
            if u:
                return f'<img class="p2e-photo-img" src="{e(u)}" data-src="{e(src)}" data-pptx="image" alt="{e(alt)}"/>'
            return f'<div class="p2e-photo-img" style="background:linear-gradient(135deg,{theme["g1"]},{theme["g3"]});" data-pptx="grad-rect"></div>'

        photos = "".join(f"""
            <div class="p2e-photo-card" data-pptx="roundrect">
              <div class="ed-photo-cap" data-pptx="grad-rect">
                <div class="p2e-pc-t" data-qa="leaf" data-pptx="text">{e(p['title'])}</div>
                <div class="p2e-pc-s" data-qa="leaf" data-pptx="text">{e(p['sub'])}</div>
              </div>
              {_p2e_photo(p.get('src', ''), p.get('title', ''))}
            </div>""" for p in slide.get("photo_strip", [])[:4])

        return f"""
        <div class="ed-wrap">
          <section class="p2e-ribbon" data-pptx="roundrect">{kpis}</section>
          <section class="p2e-mid">{left_html}{right_html}</section>
          <section class="p2e-photos">{photos}</section>
        </div>"""

    # ========== P04：highlights-infographic ==========
    if layout == "highlights-infographic":
        h1 = slide.get("feat1", {})
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        max_v = max((abs(sf(b.get("num", b.get("value")))) for b in h1.get("bars", [])), default=10.0)
        bars_html = []
        for idx, b in enumerate(h1.get("bars", [])[:3]):
            pct = max(28, min(96, round(abs(sf(b.get("num", b.get("value")))) / max(max_v, 1.0) * 90)))
            bars_html.append(f"""
            <div class="p4e-bar-row">
              <div class="p4e-br-name" data-qa="leaf" data-pptx="text">{e(b['label'])}</div>
              <div class="p4e-br-track" data-pptx="roundrect">
                <div class="p4e-br-fill b{idx % 3}" style="width:{pct}%;" data-pptx="grad-roundrect">
                  <span data-qa="leaf" data-pptx="text">{e(b['value'])}</span>
                </div>
              </div>
              <div class="p4e-br-note {"em" if b.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(b['sub'])}</div>
            </div>""")

        top_html = f"""
        <section class="p4e-top">
          <div class="p4e-hero" data-pptx="grad-roundrect">
            <div class="p4e-hero-top">
              <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE07A;">{icon_svg('trend', 28)}</span>
              <div class="p4e-hero-tag" data-qa="leaf" data-pptx="text">{e(h1['num'])}</div>
            </div>
            <div class="p4e-hero-title" data-qa="leaf" data-pptx="text">{e(h1['title'])}</div>
            <div class="p4e-hero-sub" data-qa="leaf" data-pptx="text">{e(h1['sub'])}</div>
          </div>
          <div class="p4e-chart-zone" data-pptx="roundrect">
            <div class="p4e-chart-head">
              <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(h1.get('chart_title', '核心经济指标同比增速对比'))}</div></div>
              <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(h1.get('chart_note', ''))}</div>
            </div>
            {"".join(bars_html)}
          </div>
        </section>"""

        f2 = slide.get("feat2", {})
        f2_icons = ["globe", "coin"]
        f2_pair = "".join(f"""
            <div class="p4e-ico-stat" data-pptx="roundrect">
              <div class="p2e-ico c{i}" data-pptx="grad-circle">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(x.get('icon', f2_icons[i % 2]), 26)}</span>
              </div>
              <div>
                <div class="p4e-is-val" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
                <div class="p4e-is-lab" data-qa="leaf" data-pptx="text">{e(x['label'])}</div>
              </div>
            </div>""" for i, x in enumerate(f2.get("stats", [])[:2]))
        z2 = f"""
        <div class="ed-zone z2" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(f2['num'])}</div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(f2['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(f2.get('note', ''))}</div>
          </div>
          <div class="p4e-z2-pair">{f2_pair}</div>
          <div class="p4e-rail">
            <div class="bottom-strip-badge" style="font-size:16.5px;" data-qa="leaf" data-pptx="roundrect-text">{e(f2['highlight_badge'])}</div>
            <div class="bottom-strip-text" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(f2['highlight_text'])}</div>
          </div>
        </div>"""

        f4 = slide.get("feat4", {})
        f4_items = "".join(f"""
            <div class="p4e-h-item">
              <span data-pptx="svg-icon" style="display:inline-flex;color:{theme["a2"] if (r.get("highlight") or r.get("red")) else theme["g2"]};flex-shrink:0;">{icon_svg('award', 24)}</span>
              <div class="p4e-h-pill {"nat" if (r.get("highlight") or r.get("red")) else "city"}" data-qa="leaf" data-pptx="roundrect-text">{e(r['badge'])}</div>
              <div class="p4e-h-txt" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
            </div>""" for r in f4.get("items", [])[:3])
        z4 = f"""
        <div class="ed-zone z4" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(f4['num'])}</div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(f4['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(f4.get('note', ''))}</div>
          </div>
          <div class="p4e-honor-list">{f4_items}</div>
        </div>"""

        f3 = slide.get("feat3", {})
        f3_icons = ["spark", "layers", "gear"]
        f3_cols = "".join(f"""
            <div class="p4e-tc">
              <div class="p4e-hex-ico">
                <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{hexagon_svg(52, 48, f'hx_p4f3_{i}', theme['deep'], theme['main'])}</div>
                <span style="position:relative;z-index:2;display:inline-flex;color:#FFFFFF;" data-pptx="svg-icon">{icon_svg(x.get('icon', f3_icons[i % 3]), 21)}</span>
              </div>
              <div class="p4e-tc-val {"red" if x.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
              <div class="p4e-tc-lab" data-qa="leaf" data-pptx="text">{e(x['label'])}</div>
            </div>""" for i, x in enumerate(f3.get("rows", [])[:3]))
        z3 = f"""
        <div class="ed-zone z3" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(f3['num'])}</div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(f3['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(f3.get('note', ''))}</div>
          </div>
          <div class="p4e-z3-body">
            <div class="p4e-shield">
              <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;" data-pptx="svg-gauge">{hexagon_svg(242, 204, 'hx_p4hero', theme['g1'], theme['g3'], stroke=theme['g5'], stroke_w=2)}</div>
              <div class="p4e-hex-overlay geo-svg-overlay">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE48A;">{icon_svg('factory', 26)}</span>
                <div class="p4-br-val" style="font-size:38px;line-height:1.36;" data-qa="leaf" data-pptx="text">{e(f3['hero_val'])}</div>
                <div class="p4-br-lab" style="font-size:14px;line-height:1.28;" data-qa="leaf" data-pptx="text">{e(f3['hero_lab'])}</div>
              </div>
            </div>
            <div class="p4e-trio-cols" data-pptx="roundrect">{f3_cols}</div>
          </div>
        </div>"""

        f5 = slide.get("feat5", {})
        g = f5.get("gauge", {})
        f5_icons = ["check", "user"]
        f5_cols = "".join(f"""
            <div class="p4e-z5-col" style="background:var(--tint);border-radius:12px;" data-pptx="roundrect">
              <div style="display:flex;flex-direction:column;align-items:center;gap:4px;">
                <div class="p4e-hex-ico">
                  <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{hexagon_svg(48, 44, f'hx_p4f5_{i}', theme['deep'], theme['main'])}</div>
                  <span style="position:relative;z-index:2;display:inline-flex;color:#FFFFFF;" data-pptx="svg-icon">{icon_svg(x.get('icon', f5_icons[i % 2]), 20)}</span>
                </div>
                <div class="p4e-z5-val" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
                <div class="p4e-z5-lab" data-qa="leaf" data-pptx="text">{e(x['label'])}</div>
                <div class="p4e-z5-sub" data-qa="leaf" data-pptx="text">{e(x.get('sub', ''))}</div>
              </div>
            </div>""" for i, x in enumerate(f5.get("items", [])[:2]))
        z5 = f"""
        <div class="ed-zone z5" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left">
              <div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(f5['num'])}</div>
              <div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(f5['title'])}</div>
            </div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(f5.get('note', ''))}</div>
          </div>
          <div class="p4e-z5-trio">
            {f5_cols}
            <div class="p4e-z5-col" style="background:var(--tint);border-radius:12px;" data-pptx="roundrect">
              <div style="display:flex;flex-direction:column;align-items:center;gap:6px;">
                <div class="p4e-semi-wrap">
                  <div data-pptx="svg-gauge" style="width:176px;height:108px;">{semi_gauge_svg(g.get('pct', 82), 'sg_p4f5', theme['red_start'], theme['red_end'], track=theme['ice_deep'], w=176, h=108, tick_color=theme['g5'])}</div>
                  <div class="p4e-semi-txt">
                    <div style="font-size:27px;font-weight:800;color:var(--a2);line-height:1.25;" data-qa="leaf" data-pptx="text">{e(g['value'])}</div>
                    <div style="font-size:13.5px;font-weight:700;color:var(--muted);" data-qa="leaf" data-pptx="text">{e(g.get('unit', ''))}</div>
                  </div>
                </div>
                <div class="p4e-z5-lab" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
              </div>
            </div>
          </div>
        </div>"""

        return f"""
        <div class="ed-wrap">
          {top_html}
          <section class="p4e-grid">{z2}{z4}{z3}{z5}</section>
        </div>"""

    # ========== P12：targets-dataviz（0 横向空洞：双轨 2026→2027 对比进度条 + 无框蓝头表） ==========
    if layout == "targets-dataviz":
        l_icons = ["coin", "city", "heart"]
        lk = []
        for idx, k in enumerate(slide.get("left_kpis", [])[:3]):
            bar_html = f'<div class="p12-mini-track" data-pptx="roundrect"><div class="p12-mini-fill" style="width:{k["pct"]}%;" data-pptx="roundrect"></div></div>' if k.get("pct") else ""
            lk.append(f"""
            <div class="p12-lk-card" data-pptx="roundrect">
              <div style="display:flex;align-items:center;gap:10px;">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE07A;">{icon_svg(k.get('icon', l_icons[idx % 3]), 24)}</span>
                <div class="p12-lk-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
              </div>
              <div class="p12-lk-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
              <div class="p12-lk-sub" data-qa="leaf" data-pptx="text">{e(k['sub'])}</div>
              {bar_html}
            </div>""")
        left_col = f"""
        <div class="p12-left" data-pptx="grad-roundrect">
          <div class="lmg-l-head" data-qa="leaf" data-pptx="text">{e(slide.get('left_title', '核心综合目标'))}</div>
          {"".join(lk)}
        </div>"""

        rt = slide.get("right_top", {})
        g_cards = []
        for idx, g in enumerate(rt.get("gauges", [])[:2]):
            c1, c2 = (theme["red_start"], theme["red_end"]) if idx == 0 else (theme["g1"], theme["g3"])
            g_cards.append(f"""
            <div class="p12e-ring-pedestal" data-pptx="roundrect">
              <div class="ring-wrap" data-pptx="svg-gauge">
                {ring_gauge_svg(g.get('pct', 75), f'rg_p12e_{idx}', c1, c2, track=theme['ice_deep'])}
                <div class="ring-center"><div class="ring-num {"red" if idx==0 else ""}" style="font-size:{16.5 if len(str(g['value'])) >= 6 else (19.5 if len(str(g['value'])) >= 5 else 23)}px;" data-qa="leaf" data-pptx="text">{e(g['value'])}</div></div>
              </div>
              <div class="gauge-title" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
              <div class="gauge-sub" data-qa="leaf" data-pptx="text">{e(g['sub'])}</div>
            </div>""")

        cmp_icons = ["patent", "spark", "trend"]
        cmp_rows = []
        for idx, x in enumerate(rt.get("bars", [])[:3]):
            base_pct = x.get("base_pct")
            tgt_pct = x.get("tgt_pct", 84)
            if base_pct:
                bars_mid = f"""
                <div class="p12e-track-stack">
                  <div class="p12e-tr-bg" data-pptx="roundrect"><div class="p12e-tr-base" style="width:{base_pct}%;" data-pptx="roundrect"></div></div>
                  <div class="p12e-tr-bg" data-pptx="roundrect"><div class="p12e-tr-tgt" style="width:{tgt_pct}%;" data-pptx="grad-roundrect"></div></div>
                </div>"""
            else:
                bars_mid = f"""
                <div class="p12e-track-stack">
                  <div class="p12e-tr-bg" style="height:12px;" data-pptx="roundrect"><div class="p12e-tr-tgt" style="width:{tgt_pct}%;" data-pptx="grad-roundrect"></div></div>
                </div>"""
            cmp_rows.append(f"""
            <div class="p12e-cmp-row" data-pptx="roundrect">
              <div class="p12e-cr-left">
                <div class="p12e-cr-ico" data-pptx="grad-roundrect"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(x.get('icon', cmp_icons[idx % 3]), 20)}</span></div>
                <div class="p12e-cr-name" data-qa="leaf" data-pptx="text">{e(x['name'])}</div>
              </div>
              <div class="p12e-cr-mid">
                <div class="p12e-bar-meta">
                  <span data-qa="leaf" data-pptx="text">{e(x.get('base_label', x.get('sub', '')))}</span>
                  <span class="p12e-delta {"" if x.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(x.get('delta', ''))}</span>
                </div>
                {bars_mid}
              </div>
              <div class="p12e-cr-val {"red" if x.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
            </div>""")

        rt_html = f"""
        <div class="p12e-top-zone" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(rt['title'])}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(rt.get('note', ''))}</div>
          </div>
          <div class="p12e-inno-grid">
            <div class="p12e-ring-pair">{"".join(g_cards)}</div>
            <div class="p12e-cmp-list">{"".join(cmp_rows)}</div>
          </div>
        </div>"""

        rb = slide.get("right_bottom", {})
        rb_icons = ["heart", "user", "coin", "shield", "leaf"]
        rb_tr = "".join(f"""
            <tr data-pptx="table-row">
              <td style="padding:12px 16px;">
                <div style="display:flex;align-items:center;gap:10px;">
                  <span data-pptx="svg-icon" style="display:inline-flex;color:var(--g2);flex-shrink:0;">{icon_svg(r.get('icon', rb_icons[i % 5]), 22)}</span>
                  <span class="td-name" style="font-size:21px;" data-qa="leaf" data-pptx="text">{e(r['name'])}</span>
                </div>
              </td>
              <td class="td-val" style="font-size:28px;padding:12px 16px;" data-qa="leaf" data-pptx="text">{e(r['value'])}</td>
              <td class="td-note" style="font-size:18.5px;padding:12px 16px;" data-qa="leaf" data-pptx="text">{e(r['note'])}</td>
            </tr>""" for i, r in enumerate(rb.get("rows", [])))

        rb_html = f"""
        <div class="p12e-bot-wrap" data-pptx="roundrect">
          <div class="ed-sec-head" style="padding-bottom:6px;">
            <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(rb['title'])}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(rb.get('note', ''))}</div>
          </div>
          <table class="ed-open-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th style="font-size:18px;padding:10px 16px;" data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (rb.get("table_headers") or ["核心指标", "预期目标", "推进导向"])[:3])}</tr></thead>
            <tbody>{rb_tr}</tbody>
          </table>
        </div>"""

        b = slide.get("bottom_banner")
        b_html = (
            f'<section class="bottom-strip" data-pptx="roundrect">'
            f'<div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get("label", "口径说明"))}</div>'
            f'<div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get("text", ""))}</div>'
            f'</section>'
        ) if (isinstance(b, dict) and b.get("text")) else ""
        return f"""
        <section class="lmg-shell" style="grid-template-columns:415px 1fr;">
          {left_col}
          <div class="p12e-right">
            {rt_html}
            {rb_html}
            {b_html}
          </div>
        </section>"""

    return None
