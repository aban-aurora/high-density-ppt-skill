# -*- coding: utf-8 -*-
"""high-density-deck-v2 扩展异构版式库（v2.3 全 15 页完整骨架集）。

涵盖：
  - cover               全屏亮蓝渐变封面（右上白斜切 + 玻璃态 KPI）
  - mech-hub            2x2 机制卡片 + 底部双蓝渐变基调横条（P2）
  - five-highlights     上 3 突出数据卡 + 下 2 异构（红蓝标签卡 + 仪表盘卡）（P4）
  - collab-industry     通栏大数字带 + 左红蓝实心标签条 + 右瓷砖与正负双色增速条形图（P5）
  - three-col-photo     三列渐变标题头 + 异构内容 + 底部三联实景图位（支持真图）（P6）
  - invest-reform       顶部发光圆标 KPI + 左资金梯度条与进度条 + 右四成效高亮条（P7）
  - three-bands         顶部 3 发光圆标 KPI + 三条横向梯度主题带（P8）
  - diagnostic-rows     五条全宽横向问题诊断警示带（P9）
  - quadrant-focus      2x2 宏观形势四象限 + 中心红蓝大徽章 + 底部总判断条（P10）
  - hierarchy-blueprint 左侧竖轴 + 右侧五层建筑感战略蓝图（P11）
  - targets-split       顶部 3 发光圆标 KPI + 左红字数据表 + 右渐变指标条 + 底部待定稿条（P12）
  - ending              全屏亮蓝渐变收口页（呼应封面）（P15）
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

EXTRA_CSS = """
/* ========== 封面页（cover：极简大气全幅光影斜切舞台背景 + 巨幅标题，绝不堆砌数据卡片） ========== */
.slide.full-hero {
  background: linear-gradient(125deg, var(--scrim-dark) 0%, var(--g1) 48%, var(--deep) 78%, var(--g2) 100%);
  color: #FFFFFF;
  padding: 0;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
}
.hero-bg-art {
  position: absolute;
  inset: 0;
  width: 1920px;
  height: 1080px;
  pointer-events: none;
  z-index: 1;
}
.hero-minimal-inner {
  position: relative;
  z-index: 2;
  flex: 1;
  padding: 92px 124px 82px 124px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.hero-eyebrow {
  display: inline-flex;
  align-self: flex-start;
  align-items: center;
  padding: 9px 24px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 228, 138, 0.45);
  font-size: 19px;
  font-weight: 800;
  color: #FFE48A;
  letter-spacing: 2.8px;
  text-transform: uppercase;
}
.hero-main-block {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 30px;
  max-width: 1380px;
}
.hero-rule {
  width: 112px;
  height: 7px;
  border-radius: 4px;
  background: linear-gradient(90deg, #FFE48A, var(--a1));
}
.hero-title {
  font-size: 86px;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.34;
  letter-spacing: -0.4px;
}
.hero-title .em-red {
  color: #FFE48A;
}
.hero-sub {
  font-size: 32px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.90);
  line-height: 1.48;
  max-width: 1220px;
}
.hero-foot-meta {
  padding-top: 24px;
  border-top: 1.5px solid rgba(255, 255, 255, 0.24);
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 960px;
}
.hero-meta {
  font-size: 25px;
  font-weight: 700;
  color: rgba(255, 255, 255, 0.90);
  letter-spacing: 0.8px;
}
.hero-mono-mark {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  gap: 18px;
}
.hero-mono-big {
  font-size: 148px;
  font-weight: 900;
  color: rgba(255, 255, 255, 0.14);
  line-height: 1.0;
  letter-spacing: -4px;
}
.hero-mono-line {
  width: 64px;
  height: 4px;
  background: #FFE48A;
  border-radius: 2px;
}
.hero-mono-cap {
  font-size: 22px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.82);
  line-height: 1.55;
}

/* ========== 极简全幅实景遮罩封面（cover photo mode：大图 + 自下而上透明渐变遮罩 + 极简标题与副标题） ========== */
.slide.photo-hero {
  background: var(--scrim-dark);
  padding: 0;
  position: relative;
  overflow: hidden;
}
.hero-photo-img {
  position: absolute;
  inset: 0;
  width: 1920px;
  height: 1080px;
  object-fit: cover;
  display: block;
  z-index: 1;
}
.hero-photo-scrim {
  position: absolute;
  inset: 0;
  width: 1920px;
  height: 1080px;
  z-index: 2;
  pointer-events: none;
}
.hero-photo-content {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 3;
  padding: 0 112px 92px 112px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
  gap: 20px;
}
.hero-photo-content.center {
  padding: 0 120px 88px 120px;
  align-items: center;
  text-align: center;
}
.hero-photo-rule {
  width: 64px;
  height: 4px;
  border-radius: 2px;
  background: linear-gradient(90deg, #FFE48A, var(--red-start));
}
.hero-photo-title {
  font-size: 70px;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.38;
  letter-spacing: 2px;
  white-space: nowrap;
  text-shadow: 0 8px 32px rgba(3, 18, 48, 0.42);
}
.hero-photo-title .em-red {
  color: #FFE48A;
  font-weight: 900;
}
.hero-photo-sub {
  font-size: 27px;
  font-weight: 500;
  color: rgba(255, 255, 255, 0.88);
  letter-spacing: 3.5px;
  line-height: 1.4;
}

.ending-center {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  gap: 26px;
}
.ending-title { font-size: 64px; font-weight: 800; color: var(--white); line-height: 1.4; }
.ending-sub { font-size: 34px; font-weight: 800; color: #FFE07A; }
.ending-desc { font-size: 24px; font-weight: 500; color: rgba(255,255,255,0.94); max-width: 1280px; line-height: 1.55; }
.ending-pills { display: flex; gap: 22px; margin-top: 10px; }
.ending-pill {
  padding: 12px 34px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.18);
  border: 1.5px solid rgba(255, 255, 255, 0.42);
  color: var(--white);
  font-size: 24px;
  font-weight: 800;
  white-space: nowrap;
}
.ending-org { font-size: 22px; font-weight: 600; color: rgba(255,255,255,0.88); margin-top: 16px; }

/* ========== P2：机制 2x2 + 底部双蓝基调 ========== */
.mech-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr;
  gap: 20px;
  flex: 1;
  min-height: 0;
}
.mech-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-top: 5px solid var(--g2);
  border-radius: 16px;
  padding: 22px 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  box-shadow: 0 6px 20px rgba(18, 95, 195, 0.07);
}
.mech-card.m0 { border-top-color: var(--g1); }
.mech-card.m1 { border-top-color: var(--red-start); }
.mech-card.m2 { border-top-color: var(--g3); }
.mech-card.m3 { border-top-color: var(--g4); }
.mech-head { display: flex; align-items: center; justify-content: space-between; gap: 14px; }
.mech-title-wrap { display: flex; align-items: center; gap: 14px; }
.mech-icon {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  color: var(--white);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.mech-card.m0 .mech-icon { background: linear-gradient(135deg, var(--g2), var(--g1)); }
.mech-card.m1 .mech-icon { background: linear-gradient(135deg, var(--red-start), var(--red-end)); }
.mech-card.m2 .mech-icon { background: linear-gradient(135deg, var(--g3), var(--g2)); }
.mech-card.m3 .mech-icon { background: linear-gradient(135deg, var(--g4), var(--g3)); }
.mech-title { font-size: 27px; font-weight: 800; color: var(--g1); }
.mech-desc { font-size: 21px; font-weight: 600; color: var(--ink); line-height: 1.5; }
.mech-tags { display: flex; flex-wrap: wrap; gap: 10px; }

/* ========== P4：五方面特点（上3大数字标杆卡 + 下2左右异构） ========== */
.five-top {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  flex: 1.05;
  min-height: 0;
}
.five-bot {
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: 20px;
  flex: 0.95;
  min-height: 0;
}
.feat-card {
  background: linear-gradient(155deg, #FFFFFF 0%, #FFFFFF 68%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-top: 5px solid var(--g2);
  border-radius: 16px;
  padding: 20px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  box-shadow: 0 6px 20px rgba(18, 95, 195, 0.07);
}
.feat-card.f1 { border-top-color: var(--red-start); }
.feat-card.f2 { border-top-color: var(--g3); }
.feat-hero-num { font-size: 40px; font-weight: 800; color: var(--a2); line-height: 1.3; }
.feat-hero-num.blue { color: var(--g1); }
.feat-desc { font-size: 19px; font-weight: 600; color: var(--ink); line-height: 1.45; }

/* ========== P6：三栏渐变标题 + 底部实景配图位 ========== */
.three-col {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  flex: 1;
  min-height: 0;
}
.col-panel {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 6px 20px rgba(18, 95, 195, 0.07);
  min-height: 0;
}
.col-head {
  padding: 16px 22px;
  color: var(--white);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}
.col-panel.c0 .col-head { background: linear-gradient(95deg, var(--g1), var(--g2)); }
.col-panel.c1 .col-head { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.col-panel.c2 .col-head { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.col-head-title { font-size: 25px; font-weight: 800; color: var(--white); }
.col-head-tag {
  padding: 4px 14px;
  border-radius: 999px;
  background: rgba(11, 56, 132, 0.34);
  color: var(--white);
  font-size: 17px;
  font-weight: 700;
}
.col-inner {
  flex: 1;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  min-height: 0;
}
.col-bullets { display: flex; flex-direction: column; gap: 11px; }
.col-row {
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 11px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.col-row-k { font-size: 19px; font-weight: 700; color: var(--ink); }
.col-row-v { font-size: 22px; font-weight: 800; color: var(--a2); white-space: nowrap; }
.col-row-v.blue { color: var(--g1); }
.photo-box {
  flex: 1;
  min-height: 220px;
  border-radius: 12px;
  border: 1.5px dashed var(--g5);
  background: linear-gradient(155deg, var(--ice) 0%, var(--ice-deep) 100%);
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  flex-shrink: 0;
}
.photo-box img { width: 100%; height: 100%; object-fit: cover; }
.photo-ph-text { font-size: 18px; font-weight: 700; color: var(--g2); }
.photo-cap {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 9px 14px;
  background: linear-gradient(90deg, var(--g1), var(--g3));
  color: var(--white);
  font-size: 18px;
  font-weight: 800;
  text-align: center;
}

/* ========== P7：进度条 + 成效亮点条 ========== */
.prog-box {
  background: var(--tint);
  border: 1.5px solid var(--border);
  border-radius: 12px;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.prog-head { display: flex; align-items: baseline; justify-content: space-between; }
.prog-lab { font-size: 20px; font-weight: 800; color: var(--ink); }
.prog-val { font-size: 28px; font-weight: 800; color: var(--a2); line-height: 1.3; }
.prog-track { height: 22px; background: var(--ice-deep); border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--g1), var(--g3), var(--bright)); }

.effect-list { flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; }
.effect-row {
  background: linear-gradient(90deg, #FFFFFF, var(--tint));
  border: 1.5px solid var(--border);
  border-left: 6px solid var(--g2);
  border-radius: 12px;
  padding: 14px 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex: 1;
}
.effect-row.red { border-left-color: var(--red-start); }
.ef-left { display: flex; flex-direction: column; gap: 5px; min-width: 0; }
.ef-title { font-size: 22px; font-weight: 800; color: var(--g1); }
.ef-desc { font-size: 18px; font-weight: 600; color: var(--muted); line-height: 1.35; }
.ef-kpi { font-size: 26px; font-weight: 800; color: var(--a2); white-space: nowrap; flex-shrink: 0; }
.ef-kpi.blue { color: var(--g1); }

/* ========== P8：三条横向梯度主题带 ========== */
.hband-list { flex: 1; display: flex; flex-direction: column; gap: 16px; min-height: 0; }
.hband {
  flex: 1;
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  align-items: stretch;
  box-shadow: 0 6px 18px rgba(18, 95, 195, 0.06);
  min-height: 0;
}
.hband-side {
  width: 248px;
  padding: 18px 24px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
  flex-shrink: 0;
}
.hband.b0 .hband-side { background: linear-gradient(145deg, var(--g1), var(--g2)); }
.hband.b1 .hband-side { background: linear-gradient(145deg, var(--g2), var(--g3)); }
.hband.b2 .hband-side { background: linear-gradient(145deg, var(--red-start), var(--red-end)); }
.hband-title { font-size: 26px; font-weight: 800; color: var(--white); }
.hband-sub { font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.9); }
.hband-body {
  flex: 1;
  padding: 14px 22px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 10px;
}
.hband-tiles { display: grid; gap: 14px; }
.hband-tile {
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px 16px;
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
}
.hband-val { font-size: 28px; font-weight: 800; color: var(--g1); white-space: nowrap; line-height: 1.3; }
.hband-val.red { color: var(--a2); }
.hband-lab { font-size: 18px; font-weight: 700; color: var(--muted); white-space: nowrap; }
.hband-note { font-size: 18px; font-weight: 600; color: var(--ink); }

/* ========== P9：五条横向诊断警示带 ========== */
.diag-list { flex: 1; display: flex; flex-direction: column; gap: 14px; min-height: 0; }
.diag-row {
  flex: 1;
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 14px 22px;
  display: flex;
  align-items: center;
  gap: 20px;
  box-shadow: 0 4px 14px rgba(18, 95, 195, 0.06);
  min-height: 0;
}
.diag-badge {
  width: 66px;
  height: 66px;
  border-radius: 14px;
  color: var(--white);
  font-size: 26px;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.diag-badge.red { background: linear-gradient(135deg, var(--red-start), var(--red-end)); }
.diag-badge.blue { background: linear-gradient(135deg, var(--g1), var(--g2)); }
.diag-head { width: 320px; flex-shrink: 0; display: flex; flex-direction: column; gap: 4px; }
.diag-title { font-size: 24px; font-weight: 800; color: var(--g1); }
.diag-sub { font-size: 18px; font-weight: 600; color: var(--muted); }
.diag-metrics { flex: 1; display: grid; gap: 12px; }
.diag-chip {
  background: linear-gradient(180deg, #FFFFFF, var(--tint));
  border: 1.5px solid var(--border);
  border-radius: 10px;
  padding: 10px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.diag-chip.warn { background: var(--accent-soft); border-color: var(--accent-border); }
.dc-val { font-size: 24px; font-weight: 800; color: var(--g1); line-height: 1.28; white-space: nowrap; }
.diag-chip.warn .dc-val { color: var(--a2); }
.dc-lab { font-size: 16px; font-weight: 700; color: var(--muted); line-height: 1.25; }

/* ========== P10：宏观形势四象限 + 中心徽章 ========== */
.quad-stage { position: relative; flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 36px 36px; min-height: 0; }
.quad-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 18px 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 6px 18px rgba(18, 95, 195, 0.06);
}
.quad-card.q0 { border-top: 5px solid var(--g1); padding-bottom: 24px; }
.quad-card.q1 { border-top: 5px solid var(--g2); padding-bottom: 24px; }
.quad-card.q2 { border-top: 5px solid var(--g3); padding-top: 24px; }
.quad-card.q3 { border-top: 5px solid var(--red-start); padding-top: 24px; }
.quad-center {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  padding: 12px 28px;
  border-radius: 999px;
  background: linear-gradient(95deg, var(--red-start), var(--red-end));
  border: 4px solid var(--white);
  color: var(--white);
  font-size: 24px;
  font-weight: 800;
  white-space: nowrap;
  box-shadow: 0 8px 24px rgba(190, 30, 23, 0.35);
  z-index: 5;
}
.quad-items { display: flex; flex-direction: column; gap: 10px; }
.quad-item {
  background: var(--tint);
  border-left: 4px solid var(--g3);
  border-radius: 8px;
  padding: 10px 14px;
  font-size: 19px;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.4;
}

/* ========== P11：2027 总体要求五层战略蓝图 ========== */
.bp-shell { flex: 1; display: flex; gap: 20px; min-height: 0; }
.bp-axis {
  width: 144px;
  border-radius: 16px;
  background: linear-gradient(180deg, var(--g1) 0%, var(--g2) 55%, var(--g3) 100%);
  padding: 24px 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  color: var(--white);
  flex-shrink: 0;
  box-shadow: 0 8px 22px rgba(14, 78, 178, 0.25);
}
.bp-year { font-size: 38px; font-weight: 800; color: #FFE07A; }
.bp-vtitle { font-size: 32px; font-weight: 800; color: var(--white); line-height: 1.55; text-align: center; }
.bp-dot { width: 16px; height: 16px; border-radius: 50%; background: #FFE07A; }
.bp-layers { flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 14px; min-width: 0; }
.bp-top-bar {
  border-radius: 14px;
  background: linear-gradient(95deg, var(--g1) 0%, var(--g2) 70%, var(--red-start) 100%);
  padding: 16px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.bp-top-l { font-size: 26px; font-weight: 800; color: var(--white); }
.bp-top-r { font-size: 26px; font-weight: 800; color: #FFE07A; }
.bp-row-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.bp-box {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  box-shadow: 0 4px 14px rgba(18, 95, 195, 0.05);
}
.bp-cards-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.bp-subcard {
  background: linear-gradient(180deg, #FFFFFF, var(--ice));
  border: 1.5px solid var(--border);
  border-top: 4px solid var(--g2);
  border-radius: 12px;
  padding: 14px 16px;
  text-align: center;
}
.bp-subcard.red { border-top-color: var(--red-start); }
.bp-sc-title { font-size: 25px; font-weight: 800; color: var(--g1); }
.bp-subcard.red .bp-sc-title { color: var(--a2); }
.bp-sc-sub { font-size: 17px; font-weight: 600; color: var(--muted); margin-top: 4px; }
.bp-cards-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.bp-namecard {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-left: 6px solid var(--g2);
  border-radius: 12px;
  padding: 14px 18px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.bp-namecard.n1 { border-left-color: var(--red-start); }
.bp-namecard.n2 { border-left-color: var(--g3); }

/* ========== 负值行业增速条形图 ========== */
.hbar-fill.neg { background: linear-gradient(90deg, var(--red-start), var(--red-end)) !important; }
.hbar-val.neg { color: var(--a2) !important; }
"""


def render_extra_layout(layout: str, slide: dict[str, Any], theme: dict[str, str], helpers: dict[str, Any]) -> str | None:
    e = helpers["e"]
    icon_svg = helpers["icon_svg"]
    render_inline = helpers["render_inline"]
    render_glow_kpi_row = helpers["render_glow_kpi_row"]
    render_kpi_ribbon = helpers["render_kpi_ribbon"]
    ring_gauge_svg = helpers["ring_gauge_svg"]

    if layout == "cover":
        if slide.get("photo") and Path(str(slide["photo"])).exists():
            p = Path(slide["photo"])
            img_uri = p.resolve().as_uri()
            align_cls = "center" if slide.get("align") == "center" else ""
            scrim_svg = (
                f'<svg width="100%" height="100%" viewBox="0 0 1920 1080" preserveAspectRatio="none" aria-hidden="true">'
                f'<defs><linearGradient id="covBotScrim" x1="0%" y1="0%" x2="0%" y2="100%">'
                f'<stop offset="0%" stop-color="{theme["g1"]}" stop-opacity="0.06"/>'
                f'<stop offset="44%" stop-color="{theme["g1"]}" stop-opacity="0.08"/>'
                f'<stop offset="63%" stop-color="{theme["g1"]}" stop-opacity="0.58"/>'
                f'<stop offset="78%" stop-color="{theme["scrim_dark"]}" stop-opacity="0.90"/>'
                f'<stop offset="100%" stop-color="{theme["scrim_dark"]}" stop-opacity="0.98"/>'
                f'</linearGradient></defs>'
                f'<rect x="0" y="0" width="1920" height="1080" fill="url(#covBotScrim)"/>'
                f'</svg>'
            )
            title_str = slide.get("title", "")
            title_rich = render_inline(title_str)
            sub_html = f'<div class="hero-photo-sub" data-qa="leaf" data-pptx="text">{e(slide["subtitle"])}</div>' if slide.get("subtitle") else ""
            return f"""
            <div class="slide photo-hero" data-pptx="rect">
              <img class="hero-photo-img" src="{e(img_uri)}" data-src="{e(slide['photo'])}" data-pptx="image" alt="{e(title_str)}"/>
              <div class="hero-photo-scrim" data-pptx="svg-gauge">{scrim_svg}</div>
              <div class="hero-photo-content geo-svg-overlay {align_cls}">
                <div class="hero-photo-rule" data-pptx="grad-roundrect"></div>
                <h1 class="hero-photo-title" data-qa="leaf" data-pptx="rich-text">{title_rich}</h1>
                {sub_html}
              </div>
            </div>"""

        eyebrow = slide.get("eyebrow", "")
        eyebrow_html = f'<div class="hero-eyebrow" data-qa="leaf" data-pptx="roundrect-text">{e(eyebrow)}</div>' if eyebrow else '<div></div>'
        title_str = slide.get("title", "")
        title_html = (render_inline(title_str) if "**" in title_str else e(title_str)).replace("\n", "<br/>")
        title_pptx = "rich-text" if "**" in title_str else "text"
        sub_str = slide.get("subtitle", "")
        sub_html = f'<div class="hero-sub" data-qa="leaf" data-pptx="text">{e(sub_str)}</div>' if sub_str else ""
        meta_str = slide.get("meta", "")
        meta_html = f'<div class="hero-foot-meta" data-pptx="line-top"><div class="hero-meta" data-qa="leaf" data-pptx="text">{e(meta_str)}</div></div>' if meta_str else '<div></div>'

        # 电影级建筑斜切柔光背景（纯矢量，绝无廉价圆环，绝不放杂乱数据卡片）
        bg_art_svg = f"""<svg viewBox="0 0 1920 1080" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
          <defs>
            <linearGradient id="cv_beam1" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
              <stop offset="100%" stop-color="{theme['g4']}" stop-opacity="0.02"/>
            </linearGradient>
            <linearGradient id="cv_beam2" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="{theme['g3']}" stop-opacity="0.34"/>
              <stop offset="100%" stop-color="{theme['scrim_dark']}" stop-opacity="0.06"/>
            </linearGradient>
            <linearGradient id="cv_gold" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FFE48A" stop-opacity="0.46"/>
              <stop offset="100%" stop-color="#FFE48A" stop-opacity="0.0"/>
            </linearGradient>
            <radialGradient id="cv_glow" cx="84%" cy="22%" r="48%">
              <stop offset="0%" stop-color="{theme['g4']}" stop-opacity="0.34"/>
              <stop offset="100%" stop-color="{theme['g1']}" stop-opacity="0.0"/>
            </radialGradient>
          </defs>
          <rect x="0" y="0" width="1920" height="1080" fill="url(#cv_glow)"/>
          <polygon points="1220,0 1920,0 1920,1080 960,1080" fill="url(#cv_beam2)"/>
          <polygon points="1460,0 1920,0 1920,1080 1240,1080" fill="url(#cv_beam1)"/>
          <polygon points="1680,0 1920,0 1920,760 1520,1080" fill="rgba(255,255,255,0.06)"/>
          <line x1="1220" y1="0" x2="960" y2="1080" stroke="url(#cv_gold)" stroke-width="3"/>
          <line x1="1460" y1="0" x2="1240" y2="1080" stroke="rgba(255,255,255,0.14)" stroke-width="1.5"/>
        </svg>"""

        return f"""
        <div class="slide full-hero" data-pptx="grad-rect">
          <div class="hero-bg-art" data-pptx="svg-gauge">{bg_art_svg}</div>
          <div class="hero-minimal-inner">
            {eyebrow_html}
            <div class="hero-main-block">
              <div class="hero-rule" data-pptx="grad-rect"></div>
              <h1 class="hero-title" data-qa="leaf" data-pptx="{title_pptx}">{title_html}</h1>
              {sub_html}
            </div>
            {meta_html}
          </div>
        </div>"""

    if layout == "ending":
        pills = "".join(
            f'<div class="ending-pill" data-qa="leaf" data-pptx="roundrect-text">{e(p)}</div>'
            for p in slide.get("pills", [])
        )
        return f"""
        <div class="slide full-hero" data-pptx="grad-rect">
          <div class="hero-cut-tr" data-pptx="header-cut"></div>
          <div class="ending-center">
            <h1 class="ending-title" data-qa="leaf" data-pptx="text">{e(slide['title'])}</h1>
            <div class="ending-sub" data-qa="leaf" data-pptx="text">{e(slide.get('subtitle', ''))}</div>
            <div class="hero-rule" style="margin:6px 0;" data-pptx="grad-rect"></div>
            <div class="ending-desc" data-qa="leaf" data-pptx="text">{e(slide.get('desc', ''))}</div>
            <div class="ending-pills">{pills}</div>
            <div class="ending-org" data-qa="leaf" data-pptx="text">{e(slide.get('meta', ''))}</div>
          </div>
        </div>"""

    if layout == "mech-hub":
        cards = []
        for idx, m in enumerate(slide.get("cards", [])[:4]):
            tags = "".join(
                f'<span class="{"pill-hero" if ti == 0 and m.get("highlight_first") else "pill-soft"}" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>'
                for ti, t in enumerate(m.get("tags", []))
            )
            cards.append(f"""
            <div class="mech-card m{idx}" data-pptx="roundrect">
              <div class="mech-head">
                <div class="mech-title-wrap">
                  <div class="mech-icon" data-pptx="grad-roundrect"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(m.get('icon', 'layers'), 26)}</span></div>
                  <div class="mech-title" data-qa="leaf" data-pptx="text">{e(m['title'])}</div>
                </div>
                <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(m.get('pill', ''))}</div>
              </div>
              <div class="mech-desc" data-qa="leaf" data-pptx="text">{e(m['desc'])}</div>
              <div class="mech-tags">{tags}</div>
            </div>""")
        dbar = slide.get("dual_grad_bar", [])
        cells = "".join(
            f'<div class="dual-grad-cell"><div class="dual-grad-val" data-qa="leaf" data-pptx="text">{e(c["value"])}</div><div class="dual-grad-lab" data-qa="leaf" data-pptx="text">{e(c["label"])}</div></div>'
            for c in dbar[:2]
        )
        return f"""
        <section class="mech-grid">{"".join(cards)}</section>
        <section class="dual-grad-bar" data-pptx="grad-roundrect">{cells}</section>"""

    if layout == "five-highlights":
        top_cards = []
        for idx, c in enumerate(slide.get("top_cards", [])[:3]):
            tags = "".join(f'<span class="mini-tag" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for t in c.get("tags", []))
            ncls = "feat-hero-num" if c.get("red") else "feat-hero-num blue"
            top_cards.append(f"""
            <div class="feat-card f{idx}" data-pptx="roundrect">
              <div class="panel-top" style="padding-bottom:10px;">
                <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:24px;" data-qa="leaf" data-pptx="text">{e(c['title'])}</div></div>
                <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(c['num'])}</div>
              </div>
              <div class="{ncls}" data-qa="leaf" data-pptx="text">{e(c['hero'])}</div>
              <div class="feat-desc" data-qa="leaf" data-pptx="text">{e(c['desc'])}</div>
              <div class="mini-tags">{tags}</div>
            </div>""")

        bl = slide.get("bottom_left", {})
        bl_rows = "".join(f"""
            <div class="col-row" data-pptx="roundrect">
              <div class="col-row-k" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
              <div class="col-row-v blue" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(r['badge'])}</div>
            </div>""" for r in bl.get("items", []))
        bl_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(bl['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(bl.get('num', '04'))}</div>
          </div>
          <div class="col-bullets">{bl_rows}</div>
        </div>"""

        br = slide.get("bottom_right", {})
        g = br.get("gauge", {})
        g_html = f"""
        <div class="gauge-card" style="min-width:190px;" data-pptx="roundrect">
          <div class="ring-wrap" data-pptx="svg-gauge">
            {ring_gauge_svg(g.get('pct', 85), 'rg_f5', theme['red_start'], theme['red_end'])}
            <div class="ring-center"><div class="ring-num red" style="font-size:21px;" data-qa="leaf" data-pptx="text">{e(g['value'])}</div></div>
          </div>
          <div class="gauge-title" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
        </div>"""
        br_tiles = "".join(
            f'<div class="col-row" data-pptx="roundrect"><div class="col-row-k" data-qa="leaf" data-pptx="text">{e(it["label"])}</div><div class="col-row-v" data-qa="leaf" data-pptx="text">{e(it["value"])}</div></div>'
            for it in br.get("items", [])
        )
        br_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(br['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(br.get('num', '05'))}</div>
          </div>
          <div style="display:flex;gap:18px;align-items:center;flex:1;">
            <div class="col-bullets" style="flex:1;">{br_tiles}</div>
            {g_html}
          </div>
        </div>"""
        return f'<section class="five-top">{"".join(top_cards)}</section><section class="five-bot">{bl_html}{br_html}</section>'

    if layout == "collab-industry":
        parts = [render_kpi_ribbon(slide.get("kpis", []))]
        left = slide.get("left_panel", {})
        l_rows = "".join(f"""
            <div class="solid-tag-row" data-pptx="roundrect">
              <div class="solid-tag-pill {"red" if r.get("red") else "blue"}" style="width:176px;" data-pptx="grad-roundrect">
                <div class="stp-code" data-qa="leaf" data-pptx="text">{e(r['code'])}</div>
                <div class="stp-title" style="font-size:22px;" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
              </div>
              <div class="stp-body">
                <div class="stp-desc" style="font-size:18px;" data-qa="leaf" data-pptx="text">{e(r['desc'])}</div>
                <div class="stp-metric" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(r['metric'])}</div>
              </div>
            </div>""" for r in left.get("rows", []))
        left_html = f"""
        <div class="tag-rows-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left.get('pill', ''))}</div>
          </div>
          {l_rows}
        </div>"""

        right = slide.get("right_panel", {})
        tiles = "".join(
            f'<div class="mini-metric-tile t{i % 4}" data-pptx="roundrect"><div class="mm-val" style="font-size:28px;" data-qa="leaf" data-pptx="text">{e(t["value"])}</div><div class="mm-name" style="font-size:17px;" data-qa="leaf" data-pptx="text">{e(t["name"])}</div></div>'
            for i, t in enumerate(right.get("tiles", []))
        )
        series = right.get("series", [])
        mx = max((abs(float(x["value"])) for x in series), default=1.0) or 1.0
        bgrads = [
            f"linear-gradient(90deg, {theme['g1']}, {theme['g2']})",
            f"linear-gradient(90deg, {theme['g2']}, {theme['g3']})",
            f"linear-gradient(90deg, {theme['g3']}, {theme['g4']})",
            f"linear-gradient(90deg, {theme['g3']}, {theme['g4']})",
            f"linear-gradient(90deg, {theme['g4']}, {theme['g5']})",
        ]
        bars = []
        for i, it in enumerate(series):
            v = float(it["value"])
            pct = max(8.0, min(100.0, abs(v) / mx * 100.0))
            is_neg = v < 0
            fcls = "hbar-fill neg" if is_neg else "hbar-fill"
            vcls = "hbar-val neg" if is_neg else ("hbar-val top1" if i == 0 else "hbar-val")
            style_bg = "" if is_neg else f"background:{bgrads[min(i, len(bgrads)-1)]};"
            disp = f"{v:+.1f}%"
            bars.append(f"""
            <div class="hbar-row" style="grid-template-columns:138px 1fr 94px;">
              <div class="hbar-cat" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(it['label'])}</div>
              <div class="hbar-track" style="height:22px;" data-pptx="roundrect">
                <div class="{fcls}" style="width:{pct:.1f}%;{style_bg}" data-pptx="grad-roundrect"></div>
              </div>
              <div class="{vcls}" style="font-size:20px;" data-qa="leaf" data-pptx="text">{e(disp)}</div>
            </div>""")
        right_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right.get('pill', ''))}</div>
          </div>
          <div class="mini-metric-grid" style="margin-top:0;grid-template-columns:repeat({len(right.get('tiles', []))},1fr);">{tiles}</div>
          <div class="sub-heading"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(right.get('chart_title', '重点行业增速（%）'))}</span></div>
          <div class="hbar-list" style="gap:8px;">{"".join(bars)}</div>
        </div>"""
        parts.append(f'<section class="split-2">{left_html}{right_html}</section>')
        return "\n".join(parts)

    if layout == "three-col-photo":
        cols = []
        for idx, c in enumerate(slide.get("columns", [])[:3]):
            rows = "".join(
                f'<div class="col-row" data-pptx="roundrect"><div class="col-row-k" data-qa="leaf" data-pptx="text">{e(it["k"])}</div><div class="col-row-v {"" if it.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(it["v"])}</div></div>'
                for it in c.get("rows", [])
            )
            p_path = c.get("photo_path", "")
            if p_path and Path(p_path).exists():
                p_inner = f'<img src="{e(Path(p_path).resolve().as_uri())}" data-pptx="image" data-src="{e(str(Path(p_path).resolve()))}"/>'
            else:
                p_inner = f'<span data-pptx="svg-icon" style="display:inline-flex;color:var(--g2);">{icon_svg(c.get("icon", "city"), 40)}</span><div class="photo-ph-text" data-qa="leaf" data-pptx="text">{e(c.get("photo_placeholder", "待替换实景照片"))}</div>'
            cols.append(f"""
            <div class="col-panel c{idx}" data-pptx="roundrect">
              <div class="col-head" data-pptx="grad-rect">
                <div class="col-head-title" data-qa="leaf" data-pptx="text">{e(c['title'])}</div>
                <div class="col-head-tag" data-qa="leaf" data-pptx="roundrect-text">{e(c.get('tag', ''))}</div>
              </div>
              <div class="col-inner">
                <div class="col-bullets">{rows}</div>
                <div class="photo-box" data-pptx="roundrect">
                  {p_inner}
                  <div class="photo-cap" data-qa="leaf" data-pptx="rect-text">{e(c.get('photo_caption', ''))}</div>
                </div>
              </div>
            </div>""")
        b = slide.get("bottom_banner")
        bhtml = f'<section class="bottom-strip" data-pptx="roundrect"><div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b["label"])}</div><div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b["text"])}</div></section>' if b else ""
        return f'<section class="three-col">{"".join(cols)}</section>{bhtml}'

    if layout == "invest-reform":
        parts = [render_glow_kpi_row(slide.get("kpis", []))]
        left = slide.get("left_panel", {})
        series = left.get("series", [])
        mx = max((float(x["value"]) for x in series), default=1.0) or 1.0
        bgrads = [
            f"linear-gradient(90deg, {theme['g1']}, {theme['g2']})",
            f"linear-gradient(90deg, {theme['g2']}, {theme['g3']})",
            f"linear-gradient(90deg, {theme['g3']}, {theme['g4']})",
            f"linear-gradient(90deg, {theme['g4']}, {theme['g5']})",
        ]
        ir_unit = left.get("unit", "")
        bars = "".join(f"""
            <div class="hbar-row" style="grid-template-columns:156px 1fr 112px;">
              <div class="hbar-cat" style="font-size:20px;" data-qa="leaf" data-pptx="text">{e(it['label'])}</div>
              <div class="hbar-track" data-pptx="roundrect"><div class="hbar-fill" style="width:{max(8.0, float(it['value'])/mx*100):.1f}%;background:{bgrads[i % 4]};" data-pptx="grad-roundrect"></div></div>
              <div class="{"hbar-val top1" if i == 0 else "hbar-val"}" data-qa="leaf" data-pptx="text">{e(it.get('display') or f"{it['value']}{(' ' + ir_unit) if ir_unit else ''}")}</div>
            </div>""" for i, it in enumerate(series))
        prog = left.get("progress", {})
        left_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left.get('pill', ''))}</div>
          </div>
          <div class="hbar-list">{bars}</div>
          <div class="prog-box" data-pptx="roundrect">
            <div class="prog-head">
              <div class="prog-lab" data-qa="leaf" data-pptx="text">{e(prog['label'])}</div>
              <div class="prog-val" data-qa="leaf" data-pptx="text">{e(prog['display'])}</div>
            </div>
            <div class="prog-track" data-pptx="roundrect"><div class="prog-fill" style="width:{prog.get('pct', 80)}%;" data-pptx="grad-roundrect"></div></div>
          </div>
        </div>"""

        right = slide.get("right_panel", {})
        erows = "".join(f"""
            <div class="effect-row {"red" if it.get("red") else ""}" data-pptx="roundrect">
              <div class="ef-left">
                <div class="ef-title" data-qa="leaf" data-pptx="text">{e(it['title'])}</div>
                <div class="ef-desc" data-qa="leaf" data-pptx="text">{e(it['desc'])}</div>
              </div>
              <div class="ef-kpi {"" if it.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(it['kpi'])}</div>
            </div>""" for it in right.get("items", []))
        right_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right.get('pill', ''))}</div>
          </div>
          <div class="effect-list">{erows}</div>
        </div>"""
        parts.append(f'<section class="split-2">{left_html}{right_html}</section>')
        return "\n".join(parts)

    if layout == "three-bands":
        parts = [render_glow_kpi_row(slide.get("kpis", []))]
        bands = []
        for idx, b in enumerate(slide.get("bands", [])[:3]):
            tiles = "".join(
                f'<div class="hband-tile" data-pptx="roundrect"><div class="hband-val {"red" if t.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(t["value"])}</div><div class="hband-lab" data-qa="leaf" data-pptx="text">{e(t["label"])}</div></div>'
                for t in b.get("tiles", [])
            )
            bands.append(f"""
            <div class="hband b{idx}" data-pptx="roundrect">
              <div class="hband-side" data-pptx="grad-rect">
                <div class="hband-title" data-qa="leaf" data-pptx="text">{e(b['title'])}</div>
                <div class="hband-sub" data-qa="leaf" data-pptx="text">{e(b.get('sub', ''))}</div>
              </div>
              <div class="hband-body">
                <div class="hband-tiles" style="grid-template-columns:repeat({len(b.get('tiles', []))}, 1fr);">{tiles}</div>
                <div class="hband-note" data-qa="leaf" data-pptx="text">{e(b.get('note', ''))}</div>
              </div>
            </div>""")
        parts.append(f'<section class="hband-list">{"".join(bands)}</section>')
        return "\n".join(parts)

    if layout == "diagnostic-rows":
        rows = []
        for idx, r in enumerate(slide.get("rows", [])[:5]):
            chips = "".join(
                f'<div class="diag-chip {"warn" if m.get("warn") else ""}" data-pptx="roundrect"><div class="dc-val" data-qa="leaf" data-pptx="text">{e(m["value"])}</div><div class="dc-lab" data-qa="leaf" data-pptx="text">{e(m["label"])}</div></div>'
                for m in r.get("metrics", [])
            )
            rows.append(f"""
            <div class="diag-row" data-pptx="roundrect">
              <div class="diag-badge {"red" if idx < 2 else "blue"}" data-qa="leaf" data-pptx="roundrect-text">{e(r['num'])}</div>
              <div class="diag-head">
                <div class="diag-title" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
                <div class="diag-sub" data-qa="leaf" data-pptx="text">{e(r['sub'])}</div>
              </div>
              <div class="diag-metrics" style="grid-template-columns:repeat({len(r.get('metrics', []))}, 1fr);">{chips}</div>
            </div>""")
        return f'<section class="diag-list">{"".join(rows)}</section>'

    if layout == "quadrant-focus":
        quads = []
        for idx, q in enumerate(slide.get("quads", [])[:4]):
            items = "".join(f'<div class="quad-item" data-pptx="roundrect"><span data-qa="leaf" data-pptx="text">{e(it)}</span></div>' for it in q.get("items", []))
            tags = "".join(f'<span class="{"pill-hero" if ti == 0 and q.get("red_first") else "pill-soft"}" style="padding:6px 14px;font-size:17px;" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</span>' for ti, t in enumerate(q.get("tags", [])))
            quads.append(f"""
            <div class="quad-card q{idx}" data-pptx="roundrect">
              <div class="panel-top" style="padding-bottom:10px;">
                <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(q['title'])}</div></div>
                <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(q.get('pill', ''))}</div>
              </div>
              <div class="quad-items">{items}</div>
              {f'<div class="pill-row" style="margin-top:0;">{tags}</div>' if tags else ''}
            </div>""")
        b = slide.get("bottom_banner", {})
        return f"""
        <section class="quad-stage">
          {"".join(quads)}
          {f'<div class="quad-center" data-qa="leaf" data-pptx="roundrect-text">{e(slide["center_badge"])}</div>' if slide.get("center_badge") else ""}
        </section>
        <section class="bottom-strip" data-pptx="roundrect">
          <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '总体判断'))}</div>
          <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
        </section>"""

    if layout == "hierarchy-blueprint":
        pos_cards = "".join(
            f'<div class="bp-subcard {"red" if i == 0 else ""}" data-pptx="roundrect"><div class="bp-sc-title" data-qa="leaf" data-pptx="text">{e(x["title"])}</div><div class="bp-sc-sub" data-qa="leaf" data-pptx="text">{e(x["sub"])}</div></div>'
            for i, x in enumerate(slide.get("positions", []))
        )
        base_cards = "".join(
            f'<div class="bp-subcard" data-pptx="roundrect"><div class="bp-sc-title" data-qa="leaf" data-pptx="text">{e(x["title"])}</div><div class="bp-sc-sub" data-qa="leaf" data-pptx="text">{e(x["sub"])}</div></div>'
            for x in slide.get("foundations", [])
        )
        drvs = "".join(
            f'<div class="chevron-box c{i % 3}" style="padding:14px 24px;" data-pptx="{"pentagon" if i == 0 else "chevron"}"><div class="chev-title" data-qa="leaf" data-pptx="text">{e(x["title"])}</div><div class="chev-sub" data-qa="leaf" data-pptx="text">{e(x["sub"])}</div></div>'
            for i, x in enumerate(slide.get("drivers", []))
        )
        cards3 = "".join(f"""
            <div class="bp-namecard n{i}" data-pptx="roundrect">
              <div class="glow-circle" style="width:54px;height:54px;background:linear-gradient(135deg,var(--g2),var(--g1));" data-pptx="grad-circle"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFFFFF;">{icon_svg(x.get('icon', 'flag'), 24)}</span></div>
              <div>
                <div class="bp-sc-title" style="font-size:23px;text-align:left;" data-qa="leaf" data-pptx="text">{e(x['title'])}</div>
                <div class="bp-sc-sub" style="text-align:left;" data-qa="leaf" data-pptx="text">{e(x['sub'])}</div>
              </div>
            </div>""" for i, x in enumerate(slide.get("namecards", [])))
        b = slide.get("bottom_banner", {})
        return f"""
        <section class="bp-shell">
          <div class="bp-axis" data-pptx="grad-roundrect">
            <div class="bp-year" data-qa="leaf" data-pptx="text">{e(slide.get('year', '规划'))}</div>
            <div class="bp-vtitle" data-qa="leaf" data-pptx="text">{"<br/>".join(e(ch) for ch in slide.get("axis_title", "总体蓝图"))}</div>
            <div class="bp-dot" data-pptx="grad-circle"></div>
          </div>
          <div class="bp-layers">
            <div class="bp-top-bar" data-pptx="grad-roundrect">
              <div class="bp-top-l" data-qa="leaf" data-pptx="text">{e(slide.get('top_left', '核心主线'))}</div>
              <div class="bp-top-r" data-qa="leaf" data-pptx="text">{e(slide.get('top_right', '战略统领'))}</div>
            </div>
            <div class="bp-row-2">
              <div class="bp-box" data-pptx="roundrect">
                <div class="sub-heading"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(slide.get('pos_heading', '核心定位'))}</span></div>
                <div class="bp-cards-2">{pos_cards}</div>
              </div>
              <div class="bp-box" data-pptx="roundrect">
                <div class="sub-heading"><span class="sub-diamond"></span><span data-qa="leaf" data-pptx="text">{e(slide.get('base_heading', '支撑基础'))}</span></div>
                <div class="bp-cards-2">{base_cards}</div>
              </div>
            </div>
            <div class="bp-box" data-pptx="roundrect">
              <div class="sub-heading"><span class="sub-diamond red"></span><span data-qa="leaf" data-pptx="text">{e(slide.get('drv_heading', '核心动力'))}</span></div>
              <div class="chevron-row" style="margin-top:0;grid-template-columns:repeat({max(1, len(slide.get('drivers', [])))},1fr);">{drvs}</div>
            </div>
            <div class="bp-box" data-pptx="roundrect">
              <div class="sub-heading"><span class="sub-diamond"></span><span data-qa="leaf" data-pptx="text">{e(slide.get('card_heading', '重点示范'))}</span></div>
              <div class="bp-cards-3">{cards3}</div>
            </div>
            <div class="bottom-strip" data-pptx="roundrect">
              <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '最终落点'))}</div>
              <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
            </div>
          </div>
        </section>"""

    if layout == "targets-split":
        parts = [render_glow_kpi_row(slide.get("kpis", []))]
        left = slide.get("left_panel", {})
        tr_l = "".join(f"""
            <tr data-pptx="table-row">
              <td class="td-name" data-qa="leaf" data-pptx="text">{e(r['name'])}</td>
              <td class="td-val" data-qa="leaf" data-pptx="text">{e(r['value'])}</td>
              <td class="td-note" data-qa="leaf" data-pptx="text">{e(r.get('note', ''))}</td>
            </tr>""" for r in left.get("rows", []))
        left_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left.get('pill', ''))}</div>
          </div>
          <table class="clean-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (left.get("table_headers") or ["预期指标", "目标值", "导向说明"])[:3])}</tr></thead>
            <tbody>{tr_l}</tbody>
          </table>
        </div>"""

        right = slide.get("right_panel", {})
        r_rows = "".join(f"""
            <div class="col-row" style="padding:14px 20px;" data-pptx="roundrect">
              <div class="col-row-k" style="font-size:22px;" data-qa="leaf" data-pptx="text">{e(r['name'])}</div>
              <div class="col-row-v {"" if r.get("red") else "blue"}" style="font-size:28px;" data-qa="leaf" data-pptx="text">{e(r['value'])}</div>
            </div>""" for r in right.get("rows", []))
        right_html = f"""
        <div class="clean-panel" data-pptx="roundrect">
          <div class="panel-top">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right.get('pill', ''))}</div>
          </div>
          <div class="col-bullets" style="flex:1;justify-content:space-between;">{r_rows}</div>
        </div>"""
        b = slide.get("bottom_banner", {})
        parts.append(f'<section class="split-2">{left_html}{right_html}</section>')
        parts.append(f'<section class="bottom-strip" data-pptx="roundrect"><div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get("label", "口径说明"))}</div><div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get("text", ""))}</div></section>')
        return "\n".join(parts)

    return None
