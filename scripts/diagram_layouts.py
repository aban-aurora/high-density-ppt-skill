# -*- coding: utf-8 -*-
"""高密度 PPT 标志性图式骨架库（v3.0 打破同质化 · 9 大非卡片视觉图式）。

将原豆包 PIL 引擎画不了的经典咨询/政务复合图式全部以 1920x1080 矢量 SVG + CSS 落地，
且所有复杂几何图形通过 data-pptx="svg-graphic" 3x 无损嵌入 PPTX，全部文字与数字保持 100% 原生可编辑：

  1. radial-monolith    左大圆辐射分支 + 右侧全高深蓝总览纵柱（P2 · 借鉴 09_预览左上）
  2. ascending-stairs   五级斜向上升大阶梯图（P4 · 复合图式 B5 阶梯上升）
  3. funnel-split       左侧四级梯度倒梯形漏斗 + 两侧图标 + 右侧红蓝实心标签与增速柱图（P5 · 借鉴标杆图一）
  4. multi-chart-wall   顶部三色大数字 + 竖向渐变柱状图 + 多色环形占比 Donut + 绩效明细表（P7 · 借鉴 16_预览右上）
  5. center-pyramid     中心三层红蓝金字塔 + 左右对称展开翼（P8 · 借鉴 09_预览右上）
  6. arrow-notched-rows 左侧尖头缺口厚实色块 + 右侧剖析与告警指标（P9 · 借鉴 16_预览左下）
  7. signpost-compare   中轴立柱 + 左右交替大型指向路标对比图（P10 · 借鉴 16_预览左上）
  8. fan-arch           底部半圆枢纽 180° 扇形辐射大拱图（P11 · 借鉴 09_预览左下）
  9. left-monolith-grid 左侧全高渐变深蓝主柱 + 右侧双轨指标网格（P12 · 非对称主次结构）
"""
from __future__ import annotations

import math
from typing import Any

DIAGRAM_CSS = """
/* ========== 1. 左大圆辐射分支 + 右侧深蓝总览纵柱（radial-monolith） ========== */
.rm-stage {
  position: relative;
  flex: 1;
  display: grid;
  grid-template-columns: 280px 1fr 480px;
  gap: 24px;
  align-items: stretch;
  min-height: 0;
}
.rm-svg-bg {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
}
.rm-left {
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2;
}
.rm-hub {
  width: 244px;
  height: 244px;
  border-radius: 50%;
  background: linear-gradient(140deg, var(--red-start) 0%, var(--red-end) 100%);
  border: 8px solid var(--white);
  box-shadow: 0 14px 32px rgba(212, 38, 30, 0.28);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 20px;
  gap: 8px;
}
.rm-hub-sub { font-size: 19px; font-weight: 700; color: rgba(255,255,255,0.92); }
.rm-hub-title { font-size: 32px; font-weight: 800; color: var(--white); line-height: 1.25; }

.rm-mid {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  z-index: 2;
}
.rm-branch {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 16px;
}
.rm-node {
  width: 112px;
  height: 112px;
  border-radius: 50%;
  color: var(--white);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  flex-shrink: 0;
  border: 4px solid var(--white);
  box-shadow: 0 8px 18px rgba(17, 94, 196, 0.22);
}
.rm-node.n0 { background: linear-gradient(145deg, var(--g1), var(--g2)); }
.rm-node.n1 { background: linear-gradient(145deg, var(--g2), var(--g3)); }
.rm-node.n2 { background: linear-gradient(145deg, var(--g3), var(--main)); }
.rm-node.n3 { background: linear-gradient(145deg, var(--red-start), var(--red-end)); }
.rm-node-t { font-size: 20px; font-weight: 800; color: var(--white); }

.rm-bubble {
  flex: 1;
  height: 100%;
  background: linear-gradient(95deg, #FFFFFF 0%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-radius: 18px;
  padding: 14px 22px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 5px 14px rgba(18, 95, 195, 0.06);
}
.rm-b-desc { font-size: 19px; font-weight: 700; color: var(--ink); line-height: 1.42; }
.rm-b-tags { display: flex; flex-wrap: wrap; gap: 8px; }

.rm-right {
  background: linear-gradient(160deg, var(--g1) 0%, var(--deep) 55%, var(--head) 100%);
  border-radius: 20px;
  padding: 28px 28px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 18px;
  box-shadow: 0 12px 28px rgba(12, 70, 162, 0.28);
  z-index: 2;
}
.rm-r-title { font-size: 32px; font-weight: 800; color: #FFE07A; }
.rm-r-desc { font-size: 20px; font-weight: 500; color: rgba(255,255,255,0.94); line-height: 1.55; }
.rm-r-stat {
  background: rgba(255,255,255,0.14);
  border: 1.5px solid rgba(255,255,255,0.28);
  border-left: 5px solid #FFE07A;
  border-radius: 12px;
  padding: 14px 18px;
}
.rm-r-stat-v { font-size: 26px; font-weight: 800; color: var(--white); }
.rm-r-stat-l { font-size: 17px; color: rgba(255,255,255,0.88); margin-top: 4px; }
.rm-r-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}
.rm-r-chip {
  background: var(--white);
  border-radius: 10px;
  padding: 12px 10px;
  text-align: center;
  font-size: 19px;
  font-weight: 800;
  color: var(--g1);
}

/* ========== 2. 五级斜向上升阶梯图（ascending-stairs · 顶部演进趋势曲线带 + 底部 5 列紧凑咬合阶梯，零空洞零孤立框！） ========== */
.stairs-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.stairs-curve-band {
  height: 304px;
  display: grid;
  grid-template-columns: 356px 1fr;
  gap: 16px;
  flex-shrink: 0;
}
.st-hero-card {
  background: linear-gradient(148deg, var(--scrim-dark) 0%, var(--g1) 56%, var(--deep) 100%);
  border-radius: 16px;
  padding: 20px 24px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 10px 24px rgba(var(--shadow-rgb), 0.24);
}
.st-hc-kicker {
  align-self: flex-start;
  padding: 4px 13px;
  border-radius: 7px;
  background: #FFE48A;
  color: var(--g1);
  font-size: 15.5px;
  font-weight: 900;
}
.st-hc-span {
  font-size: 32px;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.24;
  letter-spacing: -0.3px;
}
.st-hc-chips {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}
.st-hc-ratio {
  padding: 4px 12px;
  border-radius: 999px;
  background: rgba(255, 228, 138, 0.22);
  border: 1px solid rgba(255, 228, 138, 0.54);
  color: #FFE48A;
  font-size: 16px;
  font-weight: 800;
  white-space: nowrap;
}
.st-hc-subchip {
  padding: 4px 11px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.26);
  color: rgba(255, 255, 255, 0.94);
  font-size: 15px;
  font-weight: 700;
  white-space: nowrap;
}
.st-hc-trail {
  padding: 9px 13px;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.11);
  border: 1px solid rgba(255, 255, 255, 0.18);
  font-size: 15.5px;
  font-weight: 700;
  color: rgba(255, 255, 255, 0.94);
  line-height: 1.35;
}
.st-chart-card {
  background: linear-gradient(180deg, #FFFFFF 0%, var(--tint) 100%);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 14px 22px 10px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  box-shadow: 0 6px 18px rgba(var(--g2-rgb), 0.07);
  min-width: 0;
}
.st-ch-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-shrink: 0;
}
.st-ch-title {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 19px;
  font-weight: 800;
  color: var(--g1);
}
.st-ch-title::before {
  content: "";
  width: 5px;
  height: 18px;
  border-radius: 3px;
  background: linear-gradient(180deg, var(--red-start), var(--g1));
}
.st-ch-legend {
  font-size: 14.5px;
  font-weight: 700;
  color: var(--muted);
}
.st-ch-plot {
  position: relative;
  flex: 1;
  min-height: 0;
}
.st-pt-val {
  position: absolute;
  transform: translateX(-50%);
  font-size: 20px;
  font-weight: 900;
  color: var(--g1);
  white-space: nowrap;
  line-height: 1.2;
}
.st-pt-val.em { color: var(--a2); font-size: 22px; }
.st-pt-delta {
  position: absolute;
  transform: translateX(-50%);
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--ice);
  border: 1px solid var(--border);
  color: var(--g1);
  font-size: 13.5px;
  font-weight: 800;
  white-space: nowrap;
}
.st-pt-axis {
  position: absolute;
  bottom: 0;
  transform: translateX(-50%);
  font-size: 14.5px;
  font-weight: 800;
  color: var(--muted);
  white-space: nowrap;
}
.stairs-stage {
  position: relative;
  flex: 1;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 15px;
  align-items: stretch;
  min-height: 0;
}
.stair-col {
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
  min-height: 0;
}
.stair-callout {
  flex: 1;
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 12px 15px;
  display: flex;
  flex-direction: column;
  gap: 9px;
  box-shadow: 0 5px 15px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.stair-callout.em {
  background: linear-gradient(180deg, #FFFFFF 0%, var(--accent-soft) 100%);
  border-color: var(--accent-border);
}
.sc-head-grp {
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex-shrink: 0;
}
.sc-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.sc-step-tag {
  padding: 2px 10px;
  border-radius: 6px;
  background: var(--ice);
  color: var(--g1);
  font-size: 14px;
  font-weight: 800;
}
.stair-callout.em .sc-step-tag { background: var(--accent-soft-2); color: var(--a2); }
.sc-pct-tag {
  font-size: 14px;
  font-weight: 800;
  color: var(--muted);
}
.stair-callout.em .sc-pct-tag { color: var(--a2); }
.stair-hero { font-size: 31px; font-weight: 900; color: var(--a2); line-height: 1.2; }
.stair-hero.blue { color: var(--g1); }
.sc-bar-track {
  height: 8px;
  border-radius: 999px;
  background: var(--ice-deep);
  overflow: hidden;
}
.sc-bar-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, var(--g3), var(--g1));
}
.stair-callout.em .sc-bar-fill {
  background: linear-gradient(90deg, var(--red-start), var(--red-end));
}
.stair-desc-box {
  flex: 1;
  background: var(--tint);
  border-left: 3.5px solid var(--g2);
  border-radius: 8px;
  padding: 8px 11px;
  display: flex;
  align-items: center;
  min-height: 0;
}
.stair-callout.em .stair-desc-box {
  background: rgba(255, 255, 255, 0.72);
  border-left-color: var(--a2);
}
.stair-desc { font-size: 18px; font-weight: 600; color: var(--ink); line-height: 1.42; }
.stair-pills { display: flex; flex-wrap: wrap; gap: 6px; flex-shrink: 0; }
.stair-pill {
  padding: 3px 10px;
  border-radius: 6px;
  background: var(--ice);
  color: var(--g1);
  font-size: 14px;
  font-weight: 800;
}
.stair-callout.em .stair-pill {
  background: var(--accent-soft-2);
  color: var(--a2);
}
.stair-block {
  border-radius: 14px;
  padding: 14px 18px 15px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  flex-shrink: 0;
  box-shadow: 0 8px 18px rgba(var(--shadow-rgb), 0.22);
}
.stair-block.s0 { height: 150px; background: linear-gradient(180deg, var(--g4), var(--g3)); }
.stair-block.s1 { height: 168px; background: linear-gradient(180deg, var(--main), var(--g2)); }
.stair-block.s2 { height: 186px; background: linear-gradient(180deg, var(--head), var(--deep)); }
.stair-block.s3 { height: 204px; background: linear-gradient(180deg, var(--g2), var(--g1)); }
.stair-block.s4 { height: 222px; background: linear-gradient(180deg, var(--red-start), var(--red-end)); }
.sb-top-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.sb-num { font-size: 38px; font-weight: 900; color: rgba(255,255,255,0.52); line-height: 1.15; }
.sb-pips { display: flex; align-items: center; gap: 4px; }
.sb-pip {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.28);
}
.sb-pip.on { background: #FFE48A; }
.sb-foot {
  border-top: 1px solid rgba(255, 255, 255, 0.24);
  padding-top: 8px;
}
.sb-title { font-size: 25px; font-weight: 800; color: var(--white); line-height: 1.24; }
.sb-sub { font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.92); margin-top: 4px; line-height: 1.34; }

/* ========== 3. 四级梯度倒梯形漏斗 + 右侧标签与柱图（funnel-split · 标杆图一风格） ========== */
.funnel-wrap {
  position: relative;
  flex: 1;
  display: grid;
  grid-template-columns: 184px 1fr 184px;
  gap: 10px;
  align-items: center;
  min-height: 0;
}
.funnel-side {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
  gap: 12px;
  padding: 6px 0;
}
.f-side-item {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 8px 11px;
}
.f-side-item.right { flex-direction: row-reverse; text-align: right; }
.f-sq-icon {
  width: 44px;
  height: 44px;
  border-radius: 10px;
  color: var(--white);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.f-sq-icon.i0 { background: linear-gradient(135deg, var(--g1), var(--g2)); }
.f-sq-icon.i1 { background: linear-gradient(135deg, var(--g2), var(--g3)); }
.f-sq-icon.i2 { background: linear-gradient(135deg, var(--g3), var(--g4)); }
.f-sq-icon.ir { background: linear-gradient(135deg, var(--red-start), var(--red-end)); }
.f-side-txt { font-size: 16px; font-weight: 800; color: var(--ink); line-height: 1.28; }
.f-side-val { font-size: 17.5px; font-weight: 900; color: var(--a2); line-height: 1.25; white-space: nowrap; }
.funnel-center {
  position: relative;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}
.funnel-layers {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-around;
  align-items: center;
  z-index: 2;
}
.funnel-tier-txt {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  padding: 0 6px;
}
.ft-main { font-size: 20px; font-weight: 800; color: var(--white); line-height: 1.24; white-space: nowrap; }
.ft-sub { font-size: 14.5px; font-weight: 600; color: rgba(255,255,255,0.93); white-space: nowrap; }
.funnel-tier-txt.t2 .ft-main { font-size: 18px; }
.funnel-tier-txt.t2 .ft-sub { font-size: 13.5px; }
.funnel-tier-txt.t3 .ft-main { font-size: 17px; }
.funnel-tier-txt.t3 .ft-sub { font-size: 12.5px; }
.ft-main.dark { color: var(--g1); }
.ft-sub.dark { color: var(--muted); }

/* ========== 4. 真正多图表数据墙（multi-chart-wall · 16_预览右上风格） ========== */
.mcw-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 20px;
  min-height: 0;
}
.mcw-left {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}
.mcw-top3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  flex-shrink: 0;
}
.mcw-banner-card {
  border-radius: 14px;
  padding: 16px 20px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  gap: 4px;
  box-shadow: 0 6px 16px rgba(17, 94, 196, 0.2);
}
.mcw-banner-card.c0 { background: linear-gradient(120deg, var(--red-start), var(--red-end)); }
.mcw-banner-card.c1 { background: linear-gradient(120deg, var(--g2), var(--g3)); }
.mcw-banner-card.c2 { background: linear-gradient(120deg, var(--g1), var(--g2)); }
.mbc-lab { font-size: 18px; font-weight: 700; color: rgba(255,255,255,0.92); }
.mbc-val { font-size: 38px; font-weight: 800; color: var(--white); line-height: 1.3; }

.mcw-charts-2 {
  flex: 1;
  display: grid;
  grid-template-columns: 1.02fr 0.98fr;
  gap: 16px;
  min-height: 0;
}
.vbar-stage {
  flex: 1;
  display: flex;
  align-items: flex-end;
  justify-content: space-around;
  padding: 14px 8px 0 8px;
  gap: 12px;
  border-bottom: 2px solid var(--border-strong);
  background: repeating-linear-gradient(
    to top,
    transparent 0px,
    transparent 64px,
    rgba(var(--g2-rgb), 0.08) 64px,
    rgba(var(--g2-rgb), 0.08) 65.5px
  );
}
.vbar-col {
  flex: 1;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-end;
  gap: 6px;
}
.vbar-num { font-size: 21px; font-weight: 900; color: var(--g1); white-space: nowrap; }
.vbar-num.top { color: var(--a2); font-size: 24px; }
.vbar-bar {
  width: 76%;
  border-radius: 10px 10px 3px 3px;
  min-height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #FFFFFF;
  font-size: 16.5px;
  font-weight: 800;
}
.vbar-labels {
  display: flex;
  justify-content: space-around;
  padding-top: 6px;
  gap: 8px;
  flex-shrink: 0;
}
.vbar-lab { flex: 1; text-align: center; font-size: 16.5px; font-weight: 800; color: var(--ink); line-height: 1.24; }
.vbar-foot {
  background: linear-gradient(95deg, var(--tint), var(--ice));
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 9px 14px;
  font-size: 15.5px;
  font-weight: 800;
  color: var(--g1);
  line-height: 1.3;
  flex-shrink: 0;
}

.donut-box {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  min-height: 0;
}
.donut-wrap {
  position: relative;
  width: 244px;
  height: 244px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.donut-center {
  position: relative;
  z-index: 2;
  text-align: center;
}
.donut-val { font-size: 31px; font-weight: 900; color: var(--a2); line-height: 1.24; }
.donut-lab { font-size: 16px; font-weight: 800; color: var(--muted); }
.donut-legend {
  width: 100%;
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  min-height: 0;
}
.dl-card {
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px 13px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.dl-card.top {
  background: var(--accent-soft);
  border-color: var(--accent-border);
}
.dl-ctop { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
.dl-dot { width: 12px; height: 12px; border-radius: 4px; flex-shrink: 0; }
.dl-pct { font-size: 24px; font-weight: 900; color: var(--g1); line-height: 1.22; }
.dl-card.top .dl-pct { color: var(--a2); }
.dl-name { font-size: 15px; font-weight: 800; color: var(--ink); line-height: 1.26; }

/* ========== 5. 中心三层金字塔 + 左右对称展开（center-pyramid · 09_预览右上风格） ========== */
.pyr-stage {
  position: relative;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
  min-height: 0;
}
.pyr-svg-bg {
  position: absolute;
  left: 50%;
  top: 0;
  transform: translateX(-50%);
  width: 560px;
  height: 100%;
  pointer-events: none;
  z-index: 2;
}
.pyr-tier {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 480px 1fr;
  gap: 18px;
  align-items: stretch;
  min-height: 0;
}
.pyr-wing {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  box-shadow: 0 5px 16px rgba(18, 95, 195, 0.06);
}
.pyr-wing.left { border-left: 6px solid var(--g2); }
.pyr-wing.right { border-right: 6px solid var(--g3); text-align: right; }
.pyr-tier.t0 .pyr-wing.left { border-left-color: var(--red-start); }
.pyr-tier.t0 .pyr-wing.right { border-right-color: var(--red-start); }
.pw-head { font-size: 23px; font-weight: 800; color: var(--g1); }
.pw-num { font-size: 32px; font-weight: 800; color: var(--a2); line-height: 1.25; }
.pw-desc { font-size: 18px; font-weight: 600; color: var(--muted); line-height: 1.4; }
.pyr-center-label {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  z-index: 3;
  padding: 10px 40px;
  gap: 4px;
}
.pcl-title { font-size: 26px; font-weight: 800; color: var(--white); text-shadow: 0 2px 6px rgba(0,0,0,0.2); }
.pcl-sub { font-size: 16px; font-weight: 700; color: rgba(255,255,255,0.94); }

/* ========== 6. 左侧尖头缺口厚实色块 + 右侧剖析行（arrow-notched-rows · 16_预览左下风格） ========== */
.anr-list {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.anr-row {
  flex: 1;
  display: grid;
  grid-template-columns: 440px 1fr;
  align-items: stretch;
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 5px 16px rgba(18, 95, 195, 0.06);
  min-height: 0;
}
.anr-left {
  position: relative;
  padding: 14px 40px 14px 24px;
  color: var(--white);
  display: flex;
  align-items: center;
  gap: 16px;
  clip-path: polygon(0 0, calc(100% - 24px) 0, 100% 50%, calc(100% - 24px) 100%, 0 100%);
}
.anr-row.r0 .anr-left { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.anr-row.r1 .anr-left { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.anr-row.r2 .anr-left { background: linear-gradient(95deg, var(--g1), var(--g2)); }
.anr-row.r3 .anr-left { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.anr-row.r4 .anr-left { background: linear-gradient(95deg, var(--g3), var(--main)); }
.anr-num { font-size: 34px; font-weight: 800; color: rgba(255,255,255,0.5); flex-shrink: 0; }
.anr-title { font-size: 24px; font-weight: 800; color: var(--white); line-height: 1.2; }
.anr-sub { font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.9); margin-top: 3px; }
.anr-right {
  padding: 12px 24px;
  display: grid;
  gap: 14px;
  align-items: center;
}

/* ========== 7. 中轴双向路标对比图（signpost-compare · 16_预览左上风格） ========== */
.sp-stage {
  position: relative;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  min-height: 0;
}
.sp-pole {
  position: absolute;
  left: 50%;
  top: 0;
  bottom: 0;
  width: 14px;
  transform: translateX(-50%);
  border-radius: 7px;
  background: linear-gradient(180deg, var(--g1), var(--g3), var(--red-start));
  z-index: 1;
}
.sp-row {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 44px 1fr;
  align-items: center;
  z-index: 2;
  min-height: 0;
}
.sp-dot {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--white);
  border: 6px solid var(--red-start);
  margin: 0 auto;
}
.sp-dot.blue { border-color: var(--g2); }
.sp-sign {
  padding: 16px 34px 16px 26px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
  height: 100%;
  box-shadow: 0 6px 18px rgba(17, 94, 196, 0.2);
}
.sp-sign.left-arrow {
  clip-path: polygon(28px 0, 100% 0, 100% 100%, 28px 100%, 0 50%);
  padding-left: 44px;
  border-radius: 0 12px 12px 0;
}
.sp-sign.right-arrow {
  clip-path: polygon(0 0, calc(100% - 28px) 0, 100% 50%, calc(100% - 28px) 100%, 0 100%);
  padding-right: 44px;
  border-radius: 12px 0 0 12px;
}
.sp-sign.c0 { background: linear-gradient(95deg, var(--g1), var(--g2)); }
.sp-sign.c1 { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.sp-sign.c2 { background: linear-gradient(95deg, var(--g3), var(--main)); }
.sp-sign.c3 { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.sp-s-title { font-size: 24px; font-weight: 800; color: var(--white); }
.sp-s-desc { font-size: 18px; font-weight: 600; color: rgba(255,255,255,0.94); line-height: 1.38; }

.sp-note {
  padding: 12px 26px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
}
.sp-note.right-align { align-items: flex-end; text-align: right; }
.sp-n-head { font-size: 22px; font-weight: 800; color: var(--g1); }
.sp-n-text { font-size: 19px; font-weight: 600; color: var(--ink); line-height: 1.4; }
.sp-n-tags { display: flex; gap: 8px; flex-wrap: wrap; }

/* ========== 8. 底部半圆 180° 扇形辐射大拱图（fan-arch · 09_预览左下风格） ========== */
.fan-stage {
  position: relative;
  flex: 1;
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(18, 95, 195, 0.07);
  min-height: 0;
}
.fan-svg-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 1;
}
.fan-overlay {
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
}
.fan-pos {
  position: absolute;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

/* ========== 9. 左深蓝全高纵列 + 右双轨指标（left-monolith-grid） ========== */
.lmg-shell {
  flex: 1;
  display: grid;
  grid-template-columns: 420px 1fr;
  gap: 22px;
  min-height: 0;
}
.lmg-left {
  background: linear-gradient(165deg, var(--g1) 0%, var(--deep) 52%, var(--head) 100%);
  border-radius: 18px;
  padding: 26px 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
  color: var(--white);
  box-shadow: 0 10px 26px rgba(12, 70, 162, 0.25);
}
.lmg-l-head { font-size: 26px; font-weight: 800; color: #FFE07A; }
.lmg-kpi-card {
  background: rgba(255,255,255,0.14);
  border: 1.5px solid rgba(255,255,255,0.28);
  border-left: 6px solid #FFE07A;
  border-radius: 14px;
  padding: 18px 22px;
}
.lmg-k-val { font-size: 46px; font-weight: 800; color: var(--white); line-height: 1.3; }
.lmg-k-lab { font-size: 20px; font-weight: 700; color: rgba(255,255,255,0.92); margin-top: 4px; }
.lmg-right {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}
"""


def _build_funnel_svg(theme: dict[str, str]) -> str:
    """四级渐变倒梯形漏斗 SVG（标杆图一核心视觉）。"""
    return f"""
    <svg width="100%" height="100%" viewBox="0 0 420 440" preserveAspectRatio="none" style="position:absolute;inset:0;z-index:1;">
      <defs>
        <linearGradient id="fn0" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{theme['g1']}"/><stop offset="100%" stop-color="{theme['g2']}"/></linearGradient>
        <linearGradient id="fn1" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{theme['g2']}"/><stop offset="100%" stop-color="{theme['g3']}"/></linearGradient>
        <linearGradient id="fn2" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{theme['g3']}"/><stop offset="100%" stop-color="{theme['g4']}"/></linearGradient>
        <linearGradient id="fn3" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{theme['ice_deep']}"/><stop offset="100%" stop-color="{theme['g5']}"/></linearGradient>
      </defs>
      <polygon points="4,10 416,10 394,108 26,108" fill="url(#fn0)"/>
      <polygon points="30,118 390,118 368,216 52,216" fill="url(#fn1)"/>
      <polygon points="56,226 364,226 344,324 76,324" fill="url(#fn2)"/>
      <polygon points="80,334 340,334 320,430 100,430" fill="url(#fn3)"/>
    </svg>"""


def _build_donut_svg(segments: list[dict[str, Any]], theme: dict[str, str]) -> str:
    """多色渐变分段环形占比图（Donut Chart）。"""
    cols = [theme["red_start"], theme["g1"], theme["g3"], theme["g4"], theme["g5"]]
    total = sum(float(s["value"]) for s in segments) or 1.0
    r = 92
    circ = 2 * math.pi * r
    offset = 0.0
    arcs = []
    for i, s in enumerate(segments):
        frac = float(s["value"]) / total
        seg_len = max(6.0, circ * frac - 4.0)
        arcs.append(
            f'<circle cx="122" cy="122" r="{r}" fill="none" stroke="{cols[i % len(cols)]}" '
            f'stroke-width="28" stroke-dasharray="{seg_len:.1f} {circ - seg_len:.1f}" '
            f'stroke-dashoffset="{-offset:.1f}" transform="rotate(-90 122 122)"/>'
        )
        offset += circ * frac
    return f'<svg width="244" height="244" viewBox="0 0 244 244" style="position:absolute;inset:0;">{"".join(arcs)}</svg>'


def _build_pyramid_svg(theme: dict[str, str]) -> str:
    """正中三层红蓝立体金字塔 SVG（09_预览右上风格）。"""
    return f"""
    <svg width="560" height="100%" viewBox="0 0 560 720" preserveAspectRatio="none">
      <defs>
        <linearGradient id="py0" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['red_start']}"/><stop offset="100%" stop-color="{theme['red_end']}"/></linearGradient>
        <linearGradient id="py1" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['g2']}"/><stop offset="100%" stop-color="{theme['g3']}"/></linearGradient>
        <linearGradient id="py2" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['g1']}"/><stop offset="100%" stop-color="{theme['g2']}"/></linearGradient>
      </defs>
      <polygon points="196,14 364,14 424,226 136,226" fill="url(#py0)"/>
      <polygon points="128,244 432,244 494,464 66,464" fill="url(#py1)"/>
      <polygon points="58,482 502,482 554,706 6,706" fill="url(#py2)"/>
    </svg>"""


def _build_fan_arch_svg(theme: dict[str, str]) -> str:
    """底部半圆 180° 三扇区辐射大拱 SVG（09_预览左下风格）。"""
    # viewBox 1832 x 740, 圆心在 (916, 740)
    cx, cy = 916, 740
    def wedge(r_in: float, r_out: float, a1_deg: float, a2_deg: float, fill: str) -> str:
        a1, a2 = math.radians(a1_deg), math.radians(a2_deg)
        x1, y1 = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
        x2, y2 = cx + r_out * math.cos(a2), cy + r_out * math.sin(a2)
        x3, y3 = cx + r_in * math.cos(a2), cy + r_in * math.sin(a2)
        x4, y4 = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        return f'<path d="M {x1:.1f} {y1:.1f} A {r_out} {r_out} 0 0 1 {x2:.1f} {y2:.1f} L {x3:.1f} {y3:.1f} A {r_in} {r_in} 0 0 0 {x4:.1f} {y4:.1f} Z" fill="{fill}" stroke="#FFFFFF" stroke-width="5"/>'

    return f"""
    <svg width="100%" height="100%" viewBox="0 0 1832 740" preserveAspectRatio="none">
      <defs>
        <linearGradient id="fa_hub" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['red_start']}"/><stop offset="100%" stop-color="{theme['red_end']}"/></linearGradient>
        <linearGradient id="fa_s0" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['g1']}"/><stop offset="100%" stop-color="{theme['g2']}"/></linearGradient>
        <linearGradient id="fa_s1" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['g2']}"/><stop offset="100%" stop-color="{theme['g3']}"/></linearGradient>
        <linearGradient id="fa_s2" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{theme['g3']}"/><stop offset="100%" stop-color="{theme['g4']}"/></linearGradient>
      </defs>
      <!-- 外圈浅冰蓝承载大拱 -->
      {wedge(405, 705, 180, 240, theme['ice'])}
      {wedge(405, 705, 240, 300, theme['tint'])}
      {wedge(405, 705, 300, 360, theme['ice'])}
      <!-- 中圈三色梯度扇区 -->
      {wedge(235, 405, 180, 240, 'url(#fa_s0)')}
      {wedge(235, 405, 240, 300, 'url(#fa_s1)')}
      {wedge(235, 405, 300, 360, 'url(#fa_s2)')}
      <!-- 中心红色枢纽半圆 -->
      <path d="M {cx-235} {cy} A 235 235 0 0 1 {cx+235} {cy} Z" fill="url(#fa_hub)" stroke="#FFFFFF" stroke-width="6"/>
    </svg>"""


def render_diagram_layout(layout: str, slide: dict[str, Any], theme: dict[str, str], helpers: dict[str, Any]) -> str | None:
    e = helpers["e"]
    icon_svg = helpers["icon_svg"]
    render_kpi_ribbon = helpers["render_kpi_ribbon"]

    # 1. 左大圆辐射分支 + 右深蓝全高总览块（P2）
    if layout == "radial-monolith":
        hub = slide.get("hub", {})
        branches = slide.get("branches", [])[:4]
        right = slide.get("right_monolith", {})
        # 虚线辐射连线 SVG
        conn_svg = f"""
        <svg class="rm-svg-bg" width="100%" height="100%" viewBox="0 0 1832 760" preserveAspectRatio="none">
          <g stroke="{theme['g3']}" stroke-width="2.5" stroke-dasharray="7 6" fill="none" opacity="0.65">
            <path d="M 240 380 C 280 260, 270 95, 330 95"/>
            <path d="M 240 380 C 280 340, 290 285, 330 285"/>
            <path d="M 240 380 C 280 420, 290 475, 330 475"/>
            <path d="M 240 380 C 280 500, 270 665, 330 665"/>
          </g>
        </svg>"""
        b_html = []
        for idx, b in enumerate(branches):
            tags = "".join(f'<span class="mini-tag" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for t in b.get("tags", []))
            b_html.append(f"""
            <div class="rm-branch">
              <div class="rm-node n{idx % 4}" data-pptx="grad-circle">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(b.get('icon', 'flag'), 28)}</span>
                <div class="rm-node-t" data-qa="leaf" data-pptx="text">{e(b['title'])}</div>
              </div>
              <div class="rm-bubble" data-pptx="roundrect">
                <div class="rm-b-desc" data-qa="leaf" data-pptx="text">{e(b['desc'])}</div>
                <div class="rm-b-tags">{tags}</div>
              </div>
            </div>""")
        stats = "".join(
            f'<div class="rm-r-stat" data-pptx="roundrect"><div class="rm-r-stat-v" data-qa="leaf" data-pptx="text">{e(s["value"])}</div><div class="rm-r-stat-l" data-qa="leaf" data-pptx="text">{e(s["label"])}</div></div>'
            for s in right.get("stats", [])
        )
        chips = "".join(f'<div class="rm-r-chip" data-qa="leaf" data-pptx="roundrect-text">{e(c)}</div>' for c in right.get("chips", []))
        return f"""
        <section class="rm-stage">
          <div class="rm-svg-bg" data-pptx="svg-gauge">{conn_svg}</div>
          <div class="rm-left">
            <div class="rm-hub" data-pptx="grad-circle">
              <div class="rm-hub-sub" data-qa="leaf" data-pptx="text">{e(hub.get('sub', '年度复盘'))}</div>
              <div class="rm-hub-title" data-qa="leaf" data-pptx="text">{e(hub.get('title', '总体回顾'))}</div>
            </div>
          </div>
          <div class="rm-mid">{"".join(b_html)}</div>
          <div class="rm-right" data-pptx="grad-roundrect">
            <div class="rm-r-title" data-qa="leaf" data-pptx="text">{e(right.get('title', ''))}</div>
            <div class="rm-r-desc" data-qa="leaf" data-pptx="text">{e(right.get('desc', ''))}</div>
            {stats}
            <div class="rm-r-grid">{chips}</div>
          </div>
        </section>"""

    # 2. 五级斜向上升阶梯图（顶部演进趋势曲线带 + 底部 5 列紧凑咬合阶梯，零空洞零孤立框！）
    if layout == "ascending-stairs":
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        steps = slide.get("steps", [])[:5]
        n = len(steps)
        nums = [sf(s.get("hero", 0), 0.0) for s in steps]
        has_numeric = n >= 2 and all(v > 0 for v in nums) and max(nums) > min(nums)
        peak_val = max(nums) if has_numeric else float(max(n, 1))

        # 顶部演进趋势曲线带（左侧深色总览卡 + 右侧 5 节点同步趋势面积折线图）
        curve_band_html = ""
        if n >= 2:
            ov = slide.get("overview") or {}
            first_s, mid_s, last_s = steps[0], steps[n // 2], steps[-1]
            v0, v1 = nums[0], nums[-1]
            kicker = ov.get("kicker") or f"{first_s.get('num', '')} → {last_s.get('num', '')} 演进总览"
            span_txt = ov.get("span") or f"{first_s.get('hero', '')} → {last_s.get('hero', '')}"
            if ov.get("badge"):
                ratio_txt = ov["badge"]
            elif has_numeric and v0 > 0 and v1 > v0:
                ratio = v1 / v0
                ratio_txt = f"▲ {ratio:.1f}× 跨越跃升" if ratio >= 1.5 else f"▲ +{(ratio - 1) * 100:.1f}% 稳步攀升"
            else:
                ratio_txt = f"▲ {n} 阶持续进阶"
            subchip = f"较起点 +{(v1 / v0 - 1) * 100:.0f}%" if (has_numeric and v0 > 0 and v1 > v0) else f"共 {n} 级阶梯"
            trail_txt = ov.get("trail") or f"{first_s.get('title', '')} → {mid_s.get('title', '')} → {last_s.get('title', '')}"

            # 精确计算 5 节点 SVG 坐标（viewBox 1400 x 236，节点 X 轴均匀分布于 10%, 30%, 50%, 70%, 90%）
            vb_w, vb_h = 1400.0, 236.0
            y_top, y_bot, y_base = 54.0, 166.0, 200.0
            pts: list[tuple[float, float, float]] = []
            for i in range(n):
                x_pct = (i + 0.5) / n
                x_svg = x_pct * vb_w
                if has_numeric:
                    norm = (nums[i] - min(nums)) / max(max(nums) - min(nums), 1e-6)
                else:
                    norm = i / max(n - 1, 1)
                y_svg = y_bot - norm * (y_bot - y_top)
                pts.append((x_pct * 100.0, x_svg, y_svg))

            line_d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (_, px, py) in enumerate(pts))
            area_d = f"{line_d} L {pts[-1][1]:.1f} {y_base:.1f} L {pts[0][1]:.1f} {y_base:.1f} Z"
            grid_svg = "".join(
                f'<line x1="28" y1="{gy}" x2="1372" y2="{gy}" stroke="{theme["border"]}" stroke-width="1.2" stroke-dasharray="6 6"/>'
                for gy in (54, 110, 166)
            )
            guides_svg = "".join(
                f'<line x1="{px:.1f}" y1="{py + 10:.1f}" x2="{px:.1f}" y2="{y_base:.1f}" stroke="{theme["border"]}" stroke-width="1.5" stroke-dasharray="4 4"/>'
                for (_, px, py) in pts
            )
            dots_svg = []
            val_labels = []
            axis_labels = []
            for i, (xp, px, py) in enumerate(pts):
                is_em = bool(steps[i].get("red")) or i == n - 1
                dot_col = theme["red_start"] if is_em else theme["g1"]
                r_out = 10 if is_em else 8
                dots_svg.append(
                    f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r_out + 5}" fill="{dot_col}" opacity="0.18"/>'
                    f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r_out}" fill="{dot_col}" stroke="#FFFFFF" stroke-width="3.5"/>'
                )
                val_top = max(4.0, py - 38.0)
                val_labels.append(
                    f'<div class="st-pt-val {"em" if is_em else ""}" style="left:{xp:.1f}%;top:{val_top:.0f}px;" data-qa="leaf" data-pptx="text">{e(steps[i]["hero"])}</div>'
                )
                axis_labels.append(
                    f'<div class="st-pt-axis" style="left:{xp:.1f}%;" data-qa="leaf" data-pptx="text">{e(steps[i]["num"])}</div>'
                )

            delta_labels = []
            for i in range(n - 1):
                mx_pct = (pts[i][0] + pts[i + 1][0]) * 0.5
                my = min(164.0, (pts[i][2] + pts[i + 1][2]) * 0.5 + 14.0)
                if has_numeric and nums[i] > 0:
                    chg = (nums[i + 1] - nums[i]) / nums[i] * 100.0
                    d_txt = f"+{chg:.1f}%" if chg >= 0 else f"{chg:.1f}%"
                else:
                    d_txt = f"阶段 {i + 2}"
                delta_labels.append(
                    f'<div class="st-pt-delta" style="left:{mx_pct:.1f}%;top:{my:.0f}px;" data-qa="leaf" data-pptx="roundrect-text">{e(d_txt)}</div>'
                )

            curve_svg = f"""
            <svg width="100%" height="100%" viewBox="0 0 1400 236" preserveAspectRatio="none" style="position:absolute;inset:0;">
              <defs>
                <linearGradient id="stAreaG" x1="0%" y1="0%" x2="0%" y2="100%">
                  <stop offset="0%" stop-color="{theme['g2']}" stop-opacity="0.28"/>
                  <stop offset="100%" stop-color="{theme['g4']}" stop-opacity="0.03"/>
                </linearGradient>
                <linearGradient id="stLineG" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stop-color="{theme['g3']}"/>
                  <stop offset="72%" stop-color="{theme['g1']}"/>
                  <stop offset="100%" stop-color="{theme['red_start']}"/>
                </linearGradient>
              </defs>
              {grid_svg}
              <line x1="28" y1="{y_base:.0f}" x2="1372" y2="{y_base:.0f}" stroke="{theme['border']}" stroke-width="1.6"/>
              <path d="{area_d}" fill="url(#stAreaG)"/>
              {guides_svg}
              <path d="{line_d}" fill="none" stroke="url(#stLineG)" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
              {"".join(dots_svg)}
            </svg>"""

            curve_band_html = f"""
            <div class="stairs-curve-band">
              <div class="st-hero-card" data-pptx="grad-roundrect">
                <div class="st-hc-kicker" data-qa="leaf" data-pptx="roundrect-text">{e(kicker)}</div>
                <div class="st-hc-span" data-qa="leaf" data-pptx="text">{e(span_txt)}</div>
                <div class="st-hc-chips">
                  <div class="st-hc-ratio" data-qa="leaf" data-pptx="roundrect-text">{e(ratio_txt)}</div>
                  <div class="st-hc-subchip" data-qa="leaf" data-pptx="roundrect-text">{e(subchip)}</div>
                </div>
                <div class="st-hc-trail" data-qa="leaf" data-pptx="roundrect-text">{e(trail_txt)}</div>
              </div>
              <div class="st-chart-card" data-pptx="roundrect">
                <div class="st-ch-head">
                  <div class="st-ch-title" data-qa="leaf" data-pptx="text">{e(ov.get('chart_title', '五阶演进增长轨迹与环比跃升幅度'))}</div>
                  <div class="st-ch-legend" data-qa="leaf" data-pptx="text">节点值 · 阶段环比跃升</div>
                </div>
                <div class="st-ch-plot">
                  <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{curve_svg}</div>
                  {"".join(val_labels)}
                  {"".join(delta_labels)}
                  {"".join(axis_labels)}
                </div>
              </div>
            </div>"""

        cols = []
        stage_tags = ["阶段 01", "阶段 02", "阶段 03", "阶段 04", "阶段 05"]
        for idx, s in enumerate(steps):
            is_em = bool(s.get("red")) or idx == n - 1
            pills = "".join(f'<span class="stair-pill" data-qa="leaf" data-pptx="roundrect-text">{e(p)}</span>' for p in s.get("tags", []))
            hcls = "stair-hero" if is_em else "stair-hero blue"
            pct = int(round((nums[idx] / peak_val) * 100)) if has_numeric else int(round(((idx + 1) / max(n, 1)) * 100))
            pct = max(14, min(100, pct))
            pct_label = f"峰值 {pct}%" if (has_numeric and idx < n - 1) else ("峰值 100%" if idx == n - 1 else f"Lv.{idx + 1}")
            pips_html = "".join(f'<span class="sb-pip {"on" if p <= idx else ""}"></span>' for p in range(n))
            cols.append(f"""
            <div class="stair-col">
              <div class="stair-callout {"em" if is_em else ""}" data-pptx="roundrect">
                <div class="sc-head-grp">
                  <div class="sc-top">
                    <span class="sc-step-tag" data-qa="leaf" data-pptx="roundrect-text">{stage_tags[idx % 5]}</span>
                    <span class="sc-pct-tag" data-qa="leaf" data-pptx="text">{e(pct_label)}</span>
                  </div>
                  <div class="{hcls}" data-qa="leaf" data-pptx="text">{e(s['hero'])}</div>
                  <div class="sc-bar-track" data-pptx="roundrect"><div class="sc-bar-fill" style="width:{pct}%;" data-pptx="grad-roundrect"></div></div>
                </div>
                <div class="stair-desc-box" data-pptx="roundrect">
                  <div class="stair-desc" data-qa="leaf" data-pptx="text">{e(s['desc'])}</div>
                </div>
                <div class="stair-pills">{pills}</div>
              </div>
              <div class="stair-block s{idx}" data-pptx="grad-roundrect">
                <div class="sb-top-row">
                  <div class="sb-num" data-qa="leaf" data-pptx="text">{e(s['num'])}</div>
                  <div class="sb-pips">{pips_html}</div>
                </div>
                <div class="sb-foot">
                  <div class="sb-title" data-qa="leaf" data-pptx="text">{e(s['title'])}</div>
                  <div class="sb-sub" data-qa="leaf" data-pptx="text">{e(s.get('sub', ''))}</div>
                </div>
              </div>
            </div>""")

        return f"""
        <div class="stairs-wrap">
          {curve_band_html}
          <section class="stairs-stage">{"".join(cols)}</section>
        </div>"""

    # 3. 四级梯度倒梯形漏斗 + 右侧标签与正负柱图（P5 · 标杆图一风格）
    if layout == "funnel-split":
        parts = [render_kpi_ribbon(slide.get("kpis", []))]
        left = slide.get("left_funnel", {})
        fl_items = "".join(f"""
            <div class="f-side-item" data-pptx="roundrect">
              <div class="f-sq-icon i{i % 3}" data-pptx="grad-roundrect"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(x.get('icon', 'gear'), 24)}</span></div>
              <div><div class="f-side-txt" data-qa="leaf" data-pptx="text">{e(x['label'])}</div><div class="f-side-val" data-qa="leaf" data-pptx="text">{e(x['val'])}</div></div>
            </div>""" for i, x in enumerate(left.get("left_items", [])[:3]))
        fr_items = "".join(f"""
            <div class="f-side-item right" data-pptx="roundrect">
              <div class="f-sq-icon i{i % 3}" data-pptx="grad-roundrect"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(x.get('icon', 'trend'), 24)}</span></div>
              <div><div class="f-side-txt" data-qa="leaf" data-pptx="text">{e(x['label'])}</div><div class="f-side-val" data-qa="leaf" data-pptx="text">{e(x['val'])}</div></div>
            </div>""" for i, x in enumerate(left.get("right_items", [])[:3]))
        tiers = "".join(f"""
            <div class="funnel-tier-txt t{i}">
              <div class="ft-main {"dark" if i == 3 else ""}" data-qa="leaf" data-pptx="text">{e(t['main'])}</div>
              <div class="ft-sub {"dark" if i == 3 else ""}" data-qa="leaf" data-pptx="text">{e(t['sub'])}</div>
            </div>""" for i, t in enumerate(left.get("tiers", [])[:4]))
        has_sides = bool(left.get("left_items") or left.get("right_items"))
        if has_sides:
            funnel_body = f"""
          <div class="funnel-wrap">
            <div class="funnel-side">{fl_items}</div>
            <div class="funnel-center">
              <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{_build_funnel_svg(theme)}</div>
              <div class="funnel-layers">{tiers}</div>
            </div>
            <div class="funnel-side">{fr_items}</div>
          </div>"""
        else:
            funnel_body = f"""
          <div class="funnel-wrap" style="grid-template-columns:1fr;padding:0 36px;">
            <div class="funnel-center">
              <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{_build_funnel_svg(theme)}</div>
              <div class="funnel-layers">{tiers}</div>
            </div>
          </div>"""
        left_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div></div>
            {f'<div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left["pill"])}</div>' if left.get("pill") else ''}
          </div>
          {funnel_body}
        </div>"""

        right = slide.get("right_panel", {})
        r_tags = "".join(f"""
            <div class="solid-tag-row" style="padding:10px 14px;" data-pptx="roundrect">
              <div class="solid-tag-pill blue" style="width:148px;padding:8px 12px;{"background:linear-gradient(135deg,var(--head),var(--g4));" if i == 1 else ""}" data-pptx="grad-roundrect">
                <div class="stp-title" style="font-size:20px;text-align:center;" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
              </div>
              <div class="stp-body" style="gap:4px;">
                <div class="stp-desc" style="font-size:18px;" data-qa="leaf" data-pptx="text">{e(r['desc'])}</div>
                <div class="stp-metric" style="font-size:19.5px;" data-qa="leaf" data-pptx="text">{e(r['metric'])}</div>
              </div>
            </div>""" for i, r in enumerate(right.get("rows", [])[:2]))
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        series = right.get("series", [])
        mx = max((abs(sf(x.get("value"))) for x in series), default=1.0) or 1.0
        n_ser = len(series)
        row_pad = "10px 16px" if n_ser <= 4 else "5px 14px"
        bar_h = 30 if n_ser <= 4 else 20
        row_gap = 10 if n_ser <= 4 else 5
        cat_fs = 21 if n_ser <= 4 else 18.5
        val_fs = 23 if n_ser <= 4 else 19.5
        bars = []
        for i, it in enumerate(series):
            v = sf(it.get("value"))
            pct = max(8.0, min(100.0, abs(v) / mx * 100.0))
            is_neg = v < 0
            bg = "" if is_neg else f"background:linear-gradient(90deg,{theme['g1'] if i<2 else theme['g3']},{theme['g3'] if i<2 else theme['g4']});"
            disp_v = it.get("display") or f"{v:+.1f}%"
            bars.append(f"""
            <div class="hbar-row" style="grid-template-columns:138px 1fr 98px;background:var(--tint);border:1px solid var(--border);border-radius:10px;padding:{row_pad};" data-pptx="roundrect">
              <div class="hbar-cat" style="font-size:{cat_fs}px;" data-qa="leaf" data-pptx="text">{e(it['label'])}</div>
              <div class="hbar-track" style="height:{bar_h}px;" data-pptx="roundrect"><div class="{"hbar-fill neg" if is_neg else "hbar-fill"}" style="width:{pct:.1f}%;{bg}" data-pptx="grad-roundrect"></div></div>
              <div class="{"hbar-val neg" if is_neg else "hbar-val"}" style="font-size:{val_fs}px;" data-qa="leaf" data-pptx="text">{e(disp_v)}</div>
            </div>""")
        right_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right.get('pill', ''))}</div>
          </div>
          <div style="display:flex;flex-direction:column;gap:{10 if n_ser <= 4 else 8}px;">{r_tags}</div>
          <div class="sub-heading" style="font-size:{21 if n_ser <= 4 else 19}px;"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(right.get('chart_title', ''))}</span></div>
          <div class="hbar-list" style="gap:{row_gap}px;">{"".join(bars)}</div>
        </div>"""
        parts.append(f'<section class="split-2">{left_html}{right_html}</section>')
        return "\n".join(parts)

    # 4. 多图表数据墙：顶部三彩块 + 竖向柱图 + 多色环形 Donut + 绩效表（P7 · 16_预览右上风格）
    if layout == "multi-chart-wall":
        top3 = "".join(f"""
            <div class="mcw-banner-card c{i % 3}" data-pptx="grad-roundrect">
              <div class="mbc-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
              <div class="mbc-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
            </div>""" for i, k in enumerate(slide.get("top3", [])[:3]))

        vc = slide.get("vbar_chart", {})
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        vseries = vc.get("series", [])
        vvals = [max(0.0, sf(x.get("value", 0), 0.0)) for x in vseries]
        vsum = sum(vvals) or 1.0
        vmx = max(vvals, default=1.0) or 1.0
        vgrads = [
            f"linear-gradient(180deg, {theme['red_start']}, {theme['red_end']})",
            f"linear-gradient(180deg, {theme['g1']}, {theme['deep']})",
            f"linear-gradient(180deg, {theme['g2']}, {theme['g3']})",
            f"linear-gradient(180deg, {theme['g3']}, {theme['g4']})",
        ]
        v_unit = vc.get("unit", "")
        vcols = "".join(f"""
            <div class="vbar-col">
              <div class="{"vbar-num top" if i == 0 else "vbar-num"}" data-qa="leaf" data-pptx="text">{e(x.get('display') or f"{x['value']}{v_unit}")}</div>
              <div class="vbar-bar" style="height:{max(18.0, vvals[i]/vmx*86):.1f}%;background:{vgrads[i % 4]};" data-pptx="grad-roundrect"><span data-qa="leaf" data-pptx="text">{vvals[i]/vsum*100:.1f}%</span></div>
            </div>""" for i, x in enumerate(vseries))
        vlabs = "".join(f'<div class="vbar-lab" data-qa="leaf" data-pptx="text">{e(x["label"])}</div>' for x in vseries)
        vfoot_txt = vc.get("footnote") or (
            f"核心引擎：{vseries[0]['label']}占 {vvals[0]/vsum*100:.1f}%"
            + (f"，前二合计 {(vvals[0]+vvals[1])/vsum*100:.1f}%" if len(vseries) >= 2 else "")
            if vseries else ""
        )
        vbar_panel = f"""
        <div class="clean-panel" style="padding:16px 20px;gap:10px;" data-pptx="roundrect">
          <div class="panel-top" style="padding-bottom:8px;">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:23px;" data-qa="leaf" data-pptx="text">{e(vc['title'])}</div></div>
            {f'<div class="panel-pill" style="font-size:16px;" data-qa="leaf" data-pptx="roundrect-text">{e(vc["pill"])}</div>' if vc.get("pill") else ''}
          </div>
          <div class="vbar-stage">{vcols}</div>
          <div class="vbar-labels">{vlabs}</div>
          {f'<div class="vbar-foot" data-qa="leaf" data-pptx="roundrect-text">▶ {e(vfoot_txt)}</div>' if vfoot_txt else ''}
        </div>"""

        dn = slide.get("donut_chart", {})
        dsegs = dn.get("segments", [])
        dcols = [theme["red_start"], theme["g1"], theme["g3"], theme["g4"], theme["g5"]]
        dleg = "".join(f"""
            <div class="dl-card {"top" if i == 0 else ""}" data-pptx="roundrect">
              <div class="dl-ctop">
                <span class="dl-pct" data-qa="leaf" data-pptx="text">{e(s['display'])}</span>
                <span class="dl-dot" style="background:{dcols[i % len(dcols)]};" data-pptx="rect"></span>
              </div>
              <div class="dl-name" data-qa="leaf" data-pptx="text">{e(s['label'])}</div>
            </div>""" for i, s in enumerate(dsegs[:4]))
        donut_panel = f"""
        <div class="clean-panel" style="padding:16px 20px;gap:10px;" data-pptx="roundrect">
          <div class="panel-top" style="padding-bottom:8px;">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:23px;" data-qa="leaf" data-pptx="text">{e(dn['title'])}</div></div>
          </div>
          <div class="donut-box">
            <div class="donut-wrap" data-pptx="svg-gauge">
              {_build_donut_svg(dsegs, theme)}
              <div class="donut-center">
                <div class="donut-val" data-qa="leaf" data-pptx="text">{e(dn['center_val'])}</div>
                <div class="donut-lab" data-qa="leaf" data-pptx="text">{e(dn['center_lab'])}</div>
              </div>
            </div>
            <div class="donut-legend">{dleg}</div>
          </div>
        </div>"""

        rt = slide.get("right_table", {})
        tr_html = "".join(f"""
            <tr data-pptx="table-row">
              <td class="td-name" style="font-size:20px;" data-qa="leaf" data-pptx="text">{e(r['area'])}</td>
              <td class="td-val" style="font-size:26px;" data-qa="leaf" data-pptx="text">{e(r['kpi'])}</td>
              <td class="td-note" style="font-size:17px;" data-qa="leaf" data-pptx="text">{e(r['detail'])}</td>
            </tr>""" for r in rt.get("rows", []))
        right_panel = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(rt['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(rt.get('pill', ''))}</div>
          </div>
          <table class="clean-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (rt.get("table_headers") or ["板块", "核心指标", "主要成效"])[:3])}</tr></thead>
            <tbody>{tr_html}</tbody>
          </table>
          <div class="prog-box" data-pptx="roundrect">
            <div class="prog-head">
              <div class="prog-lab" data-qa="leaf" data-pptx="text">{e(rt['progress']['label'])}</div>
              <div class="prog-val" data-qa="leaf" data-pptx="text">{e(rt['progress']['display'])}</div>
            </div>
            <div class="prog-track" data-pptx="roundrect"><div class="prog-fill" style="width:{rt['progress']['pct']}%;" data-pptx="grad-roundrect"></div></div>
          </div>
        </div>"""

        return f"""
        <section class="mcw-grid">
          <div class="mcw-left">
            <div class="mcw-top3">{top3}</div>
            <div class="mcw-charts-2">{vbar_panel}{donut_panel}</div>
          </div>
          {right_panel}
        </section>"""

    # 5. 中心三层金字塔 + 左右对称展开（P8 · 09_预览右上风格）
    if layout == "center-pyramid":
        tiers = []
        for idx, t in enumerate(slide.get("tiers", [])[:3]):
            tiers.append(f"""
            <div class="pyr-tier t{idx}">
              <div class="pyr-wing left" data-pptx="roundrect">
                <div class="pw-head" data-qa="leaf" data-pptx="text">{e(t['left_title'])}</div>
                <div class="pw-num" data-qa="leaf" data-pptx="text">{e(t['left_val'])}</div>
                <div class="pw-desc" data-qa="leaf" data-pptx="text">{e(t['left_desc'])}</div>
              </div>
              <div class="pyr-center-label">
                <div class="pcl-title" data-qa="leaf" data-pptx="text">{e(t['center_title'])}</div>
                <div class="pcl-sub" data-qa="leaf" data-pptx="text">{e(t['center_sub'])}</div>
              </div>
              <div class="pyr-wing right" data-pptx="roundrect">
                <div class="pw-head" data-qa="leaf" data-pptx="text">{e(t['right_title'])}</div>
                <div class="pw-num" data-qa="leaf" data-pptx="text">{e(t['right_val'])}</div>
                <div class="pw-desc" data-qa="leaf" data-pptx="text">{e(t['right_desc'])}</div>
              </div>
            </div>""")
        return f"""
        <section class="pyr-stage">
          <div class="pyr-svg-bg" data-pptx="svg-gauge">{_build_pyramid_svg(theme)}</div>
          {"".join(tiers)}
        </section>"""

    # 6. 左侧尖头缺口色块 + 右侧剖析行（P9 · 16_预览左下风格）
    if layout == "arrow-notched-rows":
        rows = []
        for idx, r in enumerate(slide.get("rows", [])[:5]):
            chips = "".join(
                f'<div class="diag-chip {"warn" if m.get("warn") else ""}" data-pptx="roundrect"><div class="dc-val" data-qa="leaf" data-pptx="text">{e(m["value"])}</div><div class="dc-lab" data-qa="leaf" data-pptx="text">{e(m["label"])}</div></div>'
                for m in r.get("metrics", [])
            )
            rows.append(f"""
            <div class="anr-row r{idx}" data-pptx="roundrect">
              <div class="anr-left" data-pptx="pentagon">
                <div class="anr-num" data-qa="leaf" data-pptx="text">{e(r['num'])}</div>
                <div>
                  <div class="anr-title" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
                  <div class="anr-sub" data-qa="leaf" data-pptx="text">{e(r['sub'])}</div>
                </div>
              </div>
              <div class="anr-right" style="grid-template-columns:repeat({len(r.get('metrics', []))}, 1fr);">{chips}</div>
            </div>""")
        return f'<section class="anr-list">{"".join(rows)}</section>'

    # 7. 中轴立柱 + 左右交替大型指向路标对比图（P10 · 16_预览左上风格）
    if layout == "signpost-compare":
        rows = []
        for idx, it in enumerate(slide.get("items", [])[:4]):
            is_left_sign = (idx % 2 == 0)
            tags = "".join(f'<span class="{"pill-hero" if ti == 0 and idx == 3 else "pill-soft"}" style="padding:6px 14px;font-size:17px;" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for ti, t in enumerate(it.get("tags", [])))
            sign_html = f"""
            <div class="sp-sign {"left-arrow" if is_left_sign else "right-arrow"} c{idx}" data-pptx="grad-rect">
              <div class="sp-s-title" data-qa="leaf" data-pptx="text">{e(it['title'])}</div>
              <div class="sp-s-desc" data-qa="leaf" data-pptx="text">{e(it['sign_text'])}</div>
            </div>"""
            note_html = f"""
            <div class="sp-note {"right-align" if not is_left_sign else ""}">
              <div class="sp-n-head" data-qa="leaf" data-pptx="text">{e(it['note_title'])}</div>
              <div class="sp-n-text" data-qa="leaf" data-pptx="text">{e(it['note_text'])}</div>
              <div class="sp-n-tags">{tags}</div>
            </div>"""
            dot_cls = "sp-dot" if idx == 3 else "sp-dot blue"
            left_cell = sign_html if is_left_sign else note_html
            right_cell = note_html if is_left_sign else sign_html
            rows.append(f'<div class="sp-row">{left_cell}<div class="{dot_cls}" data-pptx="grad-circle"></div>{right_cell}</div>')
        b = slide.get("bottom_banner", {})
        return f"""
        <section class="sp-stage">
          <div class="sp-pole" data-pptx="grad-rect"></div>
          {"".join(rows)}
        </section>
        <section class="bottom-strip" data-pptx="roundrect">
          <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '总体判断'))}</div>
          <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
        </section>"""

    # 8. 底部半圆 180° 三扇区辐射大拱图（P11 · 09_预览左下风格）
    if layout == "fan-arch":
        hub = slide.get("hub", {})
        secs = slide.get("sectors", [])[:3]
        # 精确预排的扇区标题与外圈卡片绝对坐标（基于 1832x740 画布，零碰撞！）
        sec_coords = [
            (552, 520, 178),   # 左扇区质心（完全落入深蓝扇区）
            (796, 368, 240),   # 中扇区质心
            (1102, 520, 178),  # 右扇区质心（完全落入亮蓝扇区）
        ]
        outer_coords = [
            (105, 250, 365),   # 左外圈卡片组
            (686, 60, 460),    # 顶中卡片组
            (1362, 250, 365),  # 右外圈卡片组
        ]
        sec_labels = []
        outer_cards = []
        for idx, s in enumerate(secs):
            sx, sy, sw = sec_coords[idx]
            sec_labels.append(f"""
            <div class="fan-pos" style="left:{sx}px;top:{sy}px;width:{sw}px;">
              <div style="font-size:25px;font-weight:800;color:#FFFFFF;" data-qa="leaf" data-pptx="text">{e(s['title'])}</div>
              <div style="font-size:16px;font-weight:600;color:rgba(255,255,255,0.92);margin-top:4px;" data-qa="leaf" data-pptx="text">{e(s['sub'])}</div>
            </div>""")
            ox, oy, ow = outer_coords[idx]
            items_html = "".join(f"""
                <div style="background:#FFFFFF;border:1.5px solid var(--border);border-radius:10px;padding:10px 16px;text-align:left;box-shadow:0 4px 12px rgba(var(--shadow-rgb),0.08);" data-pptx="roundrect">
                  <div style="font-size:21px;font-weight:800;color:{theme['g1']};" data-qa="leaf" data-pptx="text">{e(it['title'])}</div>
                  <div style="font-size:16px;font-weight:600;color:{theme['muted']};margin-top:2px;" data-qa="leaf" data-pptx="text">{e(it['sub'])}</div>
                </div>""" for i, it in enumerate(s.get("items", [])))
            outer_cards.append(f'<div class="fan-pos" style="left:{ox}px;top:{oy}px;width:{ow}px;gap:12px;align-items:stretch;">{items_html}</div>')

        b = slide.get("bottom_banner", {})
        return f"""
        <section class="fan-stage" data-pptx="roundrect">
          <div class="fan-svg-bg" data-pptx="svg-gauge">{_build_fan_arch_svg(theme)}</div>
          <div class="fan-overlay">
            {"".join(sec_labels)}
            {"".join(outer_cards)}
            <div class="fan-pos" style="left:726px;top:565px;width:380px;">
              <div style="font-size:20px;font-weight:700;color:#FFE07A;" data-qa="leaf" data-pptx="text">{e(hub.get('sub', '核心主线'))}</div>
              <div style="font-size:34px;font-weight:800;color:#FFFFFF;margin-top:4px;" data-qa="leaf" data-pptx="text">{e(hub.get('title', '总体统揽'))}</div>
            </div>
          </div>
        </section>
        <section class="bottom-strip" data-pptx="roundrect">
          <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '最终落点'))}</div>
          <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
        </section>"""

    # 9. 左深蓝全高纵列 + 右双轨指标（P12）
    if layout == "left-monolith-grid":
        left_kpis = "".join(
            f'<div class="lmg-kpi-card" data-pptx="roundrect"><div class="lmg-k-val" data-qa="leaf" data-pptx="text">{e(k["value"])}</div><div class="lmg-k-lab" data-qa="leaf" data-pptx="text">{e(k["label"])}</div></div>'
            for k in slide.get("left_kpis", [])[:3]
        )
        rt = slide.get("right_top", {})
        rt_tiles = "".join(
            f'<div class="mini-metric-tile t{i % 4}" data-pptx="roundrect"><div class="mm-val" data-qa="leaf" data-pptx="text">{e(x["value"])}</div><div class="mm-name" style="font-size:17px;text-align:center;" data-qa="leaf" data-pptx="text">{e(x["name"])}</div></div>'
            for i, x in enumerate(rt.get("items", []))
        )
        rb = slide.get("right_bottom", {})
        rb_rows = "".join(
            f'<div class="col-row" data-pptx="roundrect"><div class="col-row-k" data-qa="leaf" data-pptx="text">{e(x["name"])}</div><div class="col-row-v {"" if x.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(x["value"])}</div></div>'
            for x in rb.get("items", [])
        )
        b = slide.get("bottom_banner", {})
        return f"""
        <section class="lmg-shell">
          <div class="lmg-left" data-pptx="grad-roundrect">
            <div class="lmg-l-head" data-qa="leaf" data-pptx="text">{e(slide.get('left_title', '核心综合目标'))}</div>
            {left_kpis}
          </div>
          <div class="lmg-right">
            <div class="clean-panel" style="flex:0.95;justify-content:flex-start;gap:18px;" data-pptx="roundrect">
              <div class="panel-top">
                <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(rt['title'])}</div></div>
                <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(rt.get('pill', ''))}</div>
              </div>
              <div class="mini-metric-grid" style="margin-top:0;flex:1;grid-template-columns:repeat({len(rt.get('items', []))}, 1fr);">{rt_tiles}</div>
            </div>
            <div class="clean-panel" style="flex:1.05;justify-content:flex-start;gap:18px;" data-pptx="roundrect">
              <div class="panel-top">
                <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(rb['title'])}</div></div>
                <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(rb.get('pill', ''))}</div>
              </div>
              <div class="col-bullets" style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:12px;">{rb_rows}</div>
            </div>
            <section class="bottom-strip" data-pptx="roundrect">
              <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '口径说明'))}</div>
              <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
            </section>
          </div>
        </section>"""

    return None
