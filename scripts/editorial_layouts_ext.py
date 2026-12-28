# -*- coding: utf-8 -*-
"""高密度 PPT v7.0 高质感实景渐变遮罩 + 深度异构版式库。

设计原则：
- 大幅实景摄影 + 丝滑半透明渐变阴影遮罩（SVG 3× 透明导出，PNG 与 PPTX 100% 同步还原）+ 原生可编辑大字；
- 照片画幅严格统一规整（杜绝同页横竖混排），且每页视觉形态强服务于内容逻辑、相邻页构图完全不雷同：
  - `culture-city-gallery`：上排三幅统一 1.45:1 满版横幅实景图 + 渐变遮罩浮出双核巨数 / 下排三列对齐细目卡
  - `invest-dataviz`：顶三联指标带 + 左双数据图（100% 堆叠资金条 + 三色圆环图）+ 右蓝头绩效表与进度能量带
  - `livelihood-triad`：左 37% 通高实景大图 + 渐变阴影浮出核心指标与三行磨砂实绩 / 右 63% 三域异构仪表带
  - `problems-matrix`：顶四维警示巨数带 + 左对标差距横柱图与五维雷达 / 右 2+3 异构剖析网格
  - `outlook-matrix`：顶左 58% 全景实景图与渐变阴影总研判 + 顶右 42% 四阶递深视野阶梯 / 底左 2×2 机遇格 + 底右 4 级破题带
  - `blueprint-arch`：左全高深色三层统揽脊 + 右三层异构蓝图（斜拼梯形定位 + 三阶动力带 + 三张实景名片大图）
"""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from shape_svgs import hexagon_svg, radar_web_svg, trapezoid_wing_svg

EDITORIAL_EXT_CSS = """
/* ========== P06：三幅统一横幅实景大图 + 深蓝渐变遮罩浮字 + 下排对齐蓝渐变细目卡 ========== */
.p6v-grid {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  min-height: 0;
}
.p6v-col {
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.p6v-card {
  position: relative;
  height: 404px;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 10px 26px rgba(var(--shadow-rgb), 0.16);
  flex-shrink: 0;
}
.p6v-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.p6v-scrim {
  position: absolute;
  inset: 0;
  pointer-events: none;
}
.p6v-top-bar {
  position: absolute;
  top: 14px;
  left: 16px;
  right: 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  z-index: 3;
}
.p6v-pill-l {
  padding: 5px 14px;
  border-radius: 999px;
  background: rgba(var(--scrim-rgb), 0.84);
  color: #FFFFFF;
  font-size: 16.5px;
  font-weight: 800;
}
.p6v-pill-r {
  padding: 4px 12px;
  border-radius: 999px;
  background: rgba(255, 228, 138, 0.94);
  color: var(--g1);
  font-size: 14px;
  font-weight: 800;
}
.p6v-photo-overlay {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 16px 20px 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  z-index: 3;
}
.p6v-cap {
  font-size: 15.5px;
  font-weight: 700;
  color: rgba(255, 255, 255, 0.92);
}
.p6v-kpis {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  border-top: 1px solid rgba(255, 255, 255, 0.24);
  padding-top: 10px;
}
.p6v-kpi {
  display: flex;
  flex-direction: column;
  gap: 1px;
}
.p6v-kv {
  font-size: 38px;
  font-weight: 800;
  color: #FFFFFF;
  line-height: 1.34;
}
.p6v-kv.gold { color: #FFE48A; }
.p6v-kl {
  font-size: 14.5px;
  font-weight: 700;
  color: rgba(255, 255, 255, 0.9);
}

.p6v-bot {
  flex: 1;
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 8px 22px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.p6v-drow {
  flex: 1;
  background: linear-gradient(95deg, var(--tint) 0%, var(--soft) 100%);
  border-radius: 10px;
  padding: 10px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.p6v-dk { font-size: 17px; font-weight: 800; color: var(--ink); }
.p6v-ds { font-size: 13.5px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.p6v-dv { font-size: 25px; font-weight: 800; color: var(--g1); white-space: nowrap; }
.p6v-dv.red { color: var(--a2); }
.p6v-foot {
  background: linear-gradient(95deg, var(--g1), var(--head));
  border-radius: 10px;
  padding: 9px 14px;
  display: flex;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
}
.p6v-fb {
  padding: 3px 10px;
  border-radius: 6px;
  background: #FFE48A;
  color: var(--g1);
  font-size: 14px;
  font-weight: 800;
  white-space: nowrap;
}
.p6v-ft {
  font-size: 14.5px;
  font-weight: 700;
  color: #FFFFFF;
  line-height: 1.32;
}

/* ========== P07：协调双图 + 紧凑蓝头绩效表 + 进度能量带（保持已认可标杆） ========== */
.p7c-top3 {
  background: linear-gradient(100deg, var(--g1) 0%, var(--g2) 52%, var(--g3) 100%);
  border-radius: 14px;
  padding: 13px 20px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  box-shadow: 0 8px 22px rgba(var(--shadow-rgb), 0.22);
  flex-shrink: 0;
}
.p7c-k {
  padding: 0 20px;
  border-right: 1px solid rgba(255,255,255,0.22);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.p7c-k:first-child { padding-left: 8px; }
.p7c-k:last-child { border-right: none; padding-right: 8px; }
.p7c-kv { font-size: 42px; font-weight: 800; color: #FFFFFF; line-height: 1.36; }
.p7c-kv.gold { color: #FFE48A; }
.p7c-kl { font-size: 16.5px; font-weight: 800; color: rgba(255,255,255,0.95); }
.p7c-ks { font-size: 13.5px; font-weight: 600; color: rgba(255,255,255,0.84); }
.p7c-ico {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: rgba(255,255,255,0.16);
  color: #FFE48A;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.p7c-main { flex: 1; display: grid; grid-template-columns: 0.96fr 1.04fr; gap: 20px; min-height: 0; }
.p7c-col { display: flex; flex-direction: column; gap: 16px; min-height: 0; }
.p7c-card {
  background: #FFFFFF;
  border: 1.5px solid var(--border-strong);
  border-radius: 14px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  box-shadow: 0 6px 18px rgba(var(--g2-rgb), 0.05);
  min-height: 0;
}
.p7v-stack-bar { height: 42px; border-radius: 10px; overflow: hidden; display: flex; gap: 3px; flex-shrink: 0; }
.p7v-sb-seg { height: 100%; display: flex; align-items: center; justify-content: center; color: #FFFFFF; font-size: 16px; font-weight: 800; white-space: nowrap; }
.p7v-sb-seg.s0 { background: linear-gradient(90deg, var(--g1), var(--g2)); }
.p7v-sb-seg.s1 { background: linear-gradient(90deg, var(--head), var(--main)); }
.p7v-sb-seg.s2 { background: linear-gradient(90deg, var(--g3), var(--main)); }
.p7v-sb-seg.s3 { background: var(--ice-deep); color: var(--g1); }
.p7v-4tiles { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.p7v-ft { background: var(--soft); border: 1px solid var(--border); border-radius: 10px; padding: 10px 8px; text-align: center; display: flex; flex-direction: column; gap: 2px; }
.p7v-ft.top { background: var(--accent-soft); border-color: var(--accent-border); }
.p7v-ft-v { font-size: 30px; font-weight: 800; color: var(--g1); line-height: 1.36; }
.p7v-ft.top .p7v-ft-v { color: var(--a2); }
.p7v-ft-l { font-size: 15.5px; font-weight: 800; color: var(--ink); }
.p7v-ft-p { font-size: 13px; font-weight: 700; color: var(--muted); }
.p7v-donut-row { flex: 1; display: grid; grid-template-columns: 220px 1fr; gap: 18px; align-items: center; min-height: 0; }
.p7v-donut-box { position: relative; width: 216px; height: 216px; margin: 0 auto; }
.p7v-donut-center { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; pointer-events: none; }
.p7v-dc-v { font-size: 27px; font-weight: 800; color: var(--g1); line-height: 1.32; }
.p7v-dc-l { font-size: 13.5px; font-weight: 700; color: var(--muted); }
.p7v-dlist { display: flex; flex-direction: column; gap: 12px; }
.p7v-ditem { display: flex; flex-direction: column; gap: 5px; }
.p7v-di-top { display: flex; align-items: baseline; justify-content: space-between; }
.p7v-di-k { font-size: 17px; font-weight: 800; color: var(--ink); }
.p7v-di-v { font-size: 24px; font-weight: 800; color: var(--g1); }
.p7v-di-v.red { color: var(--a2); }
.p7v-di-tr { height: 10px; background: var(--ice-deep); border-radius: 999px; overflow: hidden; }
.p7v-di-fi { height: 100%; border-radius: 999px; }
.p7c-callouts { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; flex-shrink: 0; }
.p7c-co { background: linear-gradient(135deg, var(--tint) 0%, #FFFFFF 100%); border: 1px solid var(--border); border-radius: 12px; padding: 12px 16px; box-shadow: 0 4px 14px rgba(var(--g2-rgb), 0.05); }
.p7c-co.red { background: linear-gradient(135deg, var(--accent-soft) 0%, #FFFFFF 100%); border-color: var(--accent-border); }
.p7c-co-v { font-size: 34px; font-weight: 800; color: var(--g1); line-height: 1.34; }
.p7c-co.red .p7c-co-v { color: var(--a2); }
.p7c-co-t { font-size: 15.5px; font-weight: 800; color: var(--ink); }
.p7c-co-s { font-size: 13.5px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.p7c-prog { background: linear-gradient(100deg, var(--g1), var(--head)); border-radius: 14px; padding: 14px 20px; color: #FFFFFF; display: flex; flex-direction: column; gap: 8px; flex-shrink: 0; box-shadow: 0 6px 18px rgba(var(--shadow-rgb), 0.2); }

/* ========== P08：左 37% 通高生态实景大图 + 渐变阴影磨砂实绩 / 右 63% 三域异构仪表带 ========== */
.p8v-shell {
  flex: 1;
  display: grid;
  grid-template-columns: 664px 1fr;
  gap: 22px;
  min-height: 0;
}
.p8v-hero {
  position: relative;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 12px 30px rgba(var(--shadow-rgb), 0.18);
  min-height: 0;
}
.p8v-hero-img { width: 100%; height: 100%; object-fit: cover; display: block; }
.p8v-hero-top {
  position: absolute;
  top: 20px;
  left: 22px;
  z-index: 3;
}
.p8v-hero-badge {
  display: inline-block;
  padding: 6px 16px;
  border-radius: 999px;
  background: rgba(var(--scrim-rgb), 0.84);
  color: #FFE48A;
  font-size: 15.5px;
  font-weight: 800;
}
.p8v-hero-bot {
  position: absolute;
  left: 22px;
  right: 22px;
  bottom: 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  z-index: 3;
}
.p8v-main-num {
  font-size: 52px;
  font-weight: 800;
  color: #FFE48A;
  line-height: 1.32;
}
.p8v-main-sub {
  font-size: 20px;
  font-weight: 800;
  color: #FFFFFF;
}
.p8v-glass-list {
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin-top: 4px;
}
.p8v-grow {
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.28);
  border-radius: 11px;
  padding: 10px 15px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.p8v-gt { font-size: 14px; font-weight: 800; color: #FFE48A; }
.p8v-gd { font-size: 14px; font-weight: 600; color: rgba(255, 255, 255, 0.94); margin-top: 2px; }
.p8v-gv { font-size: 24px; font-weight: 800; color: #FFFFFF; white-space: nowrap; }

.p8v-right {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
  min-height: 0;
}
.p8v-band {
  flex: 1;
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 7px 20px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.p8v-band.eco {
  background: linear-gradient(100deg, var(--soft) 0%, var(--tint) 55%, var(--soft) 100%);
  border-color: var(--border);
}
.p8v-band.liv {}

.p8v-saf-body {
  flex: 1;
  display: grid;
  grid-template-columns: 1.45fr 0.72fr;
  gap: 16px;
  align-items: center;
}
.p8v-fbars { display: flex; flex-direction: column; justify-content: center; gap: 12px; }
.p8v-fb-row { display: flex; flex-direction: column; gap: 4px; }
.p8v-fb-top { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; }
.p8v-fb-k { font-size: 17px; font-weight: 800; color: var(--ink); }
.p8v-fb-v { font-size: 28px; font-weight: 800; color: var(--g1); line-height: 1.28; }
.p8v-fb-tr { height: 11px; background: var(--ice); border-radius: 999px; overflow: hidden; }
.p8v-fb-fi { height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--g1), var(--main)); }
.p8v-fb-s { font-size: 13.5px; font-weight: 600; color: var(--muted); }
.p8v-saf-co {
  background: linear-gradient(145deg, var(--accent-soft) 0%, var(--accent-soft-2) 100%);
  border: 1px solid var(--accent-border);
  border-radius: 12px;
  padding: 14px 18px;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.p8v-sc-v { font-size: 40px; font-weight: 800; color: var(--a2); line-height: 1.32; }
.p8v-sc-k { font-size: 16.5px; font-weight: 800; color: var(--ink); }
.p8v-sc-s { font-size: 13.5px; font-weight: 600; color: var(--muted); }

.p8v-eco-body {
  flex: 1;
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 16px;
  align-items: center;
}
.p8v-gauges { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.p8v-gbox {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 10px 12px;
  display: flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 3px 10px rgba(var(--g2-rgb), 0.05);
}
.p8v-ring-wrap { position: relative; width: 86px; height: 86px; flex-shrink: 0; }
.p8v-ring-txt { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: 800; color: var(--g1); }
.p8v-eco-stats { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; height: 100%; }
.p8v-est {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 2px;
  box-shadow: 0 3px 10px rgba(var(--g2-rgb), 0.05);
}
.p8v-est.red { background: var(--accent-soft); border-color: var(--accent-border); }
.p8v-ev { font-size: 34px; font-weight: 800; color: var(--g1); line-height: 1.34; }
.p8v-est.red .p8v-ev { color: var(--a2); }
.p8v-ek { font-size: 16px; font-weight: 800; color: var(--ink); }
.p8v-es { font-size: 13.5px; font-weight: 600; color: var(--muted); }

.p8v-liv-body {
  flex: 1;
  display: grid;
  grid-template-columns: 0.92fr 1fr 1fr;
  gap: 14px;
  align-items: stretch;
}
.p8v-hl {
  background: linear-gradient(125deg, var(--g1), var(--head));
  border-radius: 12px;
  padding: 14px 16px;
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.p8v-hl-b {
  align-self: flex-start;
  padding: 2px 10px;
  border-radius: 999px;
  background: #FFE48A;
  color: var(--g1);
  font-size: 13.5px;
  font-weight: 800;
}
.p8v-hl-v { font-size: 38px; font-weight: 800; color: #FFFFFF; line-height: 1.32; }
.p8v-hl-k { font-size: 15.5px; font-weight: 800; color: #FFE48A; }
.p8v-hl-s { font-size: 13.5px; font-weight: 600; color: rgba(255, 255, 255, 0.92); }
.p8v-lcard {
  background: var(--tint);
  border-radius: 12px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.p8v-lv { font-size: 38px; font-weight: 800; color: var(--g1); line-height: 1.32; }
.p8v-lv.red { color: var(--a2); }
.p8v-lk { font-size: 16.5px; font-weight: 800; color: var(--ink); }
.p8v-ls { font-size: 14px; font-weight: 600; color: var(--muted); }

/* ========== P09：problems-matrix（高密度 6 形态异构诊断大屏：深色雷达+双警戒环 + 粗轨能量差距条 + 双层破局带 + 渐变顶帽三联卡 + 深色定调通栏，全页大字撑框！） ========== */
.p9m-shell {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.p9m-top {
  flex: 1.06;
  display: grid;
  grid-template-columns: 1.04fr 0.96fr;
  gap: 18px;
  min-height: 0;
}
.p9m-dark-radar {
  background: linear-gradient(142deg, var(--scrim-dark) 0%, var(--g1) 52%, var(--deep) 100%);
  border-radius: 16px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 10px 26px rgba(var(--shadow-rgb), 0.22);
  color: #FFFFFF;
  min-height: 0;
}
.p9m-dhead {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 8px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.20);
  flex-shrink: 0;
}
.p9m-dt { font-size: 24px; font-weight: 800; color: #FFFFFF; }
.p9m-dn {
  padding: 4px 14px;
  border-radius: 999px;
  background: rgba(255, 228, 138, 0.20);
  color: #FFE48A;
  font-size: 16px;
  font-weight: 800;
}
.p9m-dr-body {
  flex: 1;
  display: grid;
  grid-template-columns: 382px 1fr;
  gap: 16px;
  align-items: center;
  min-height: 0;
}
.p9m-radar-box {
  position: relative;
  width: 382px;
  height: 306px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: center;
}
.p9m-rlab {
  position: absolute;
  font-size: 18px;
  font-weight: 800;
  color: #FFFFFF;
  white-space: nowrap;
}
.p9m-rings {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  height: 100%;
  padding: 6px 0;
}
.p9m-ring-card {
  flex: 1;
  background: rgba(255, 255, 255, 0.11);
  border: 1.5px solid rgba(255, 255, 255, 0.22);
  border-radius: 14px;
  padding: 12px 16px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.p9m-ring-wrap {
  position: relative;
  width: 112px;
  height: 112px;
  flex-shrink: 0;
}
.p9m-ring-num {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: 900;
  color: #FFE48A;
}
.p9m-rc-k { font-size: 24px; font-weight: 800; color: #FFFFFF; line-height: 1.25; }
.p9m-rc-gap { font-size: 26px; font-weight: 900; color: #FFE48A; line-height: 1.25; margin-top: 3px; }
.p9m-rc-sub { font-size: 18px; font-weight: 600; color: rgba(255, 255, 255, 0.88); margin-top: 3px; }

.p9m-bars-panel {
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 16px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  box-shadow: 0 8px 22px rgba(var(--g2-rgb), 0.07);
  min-height: 0;
}
.p9m-bars {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.p9m-brow {
  display: grid;
  grid-template-columns: 196px 1fr 86px;
  align-items: center;
  gap: 12px;
}
.p9m-bk { font-size: 18.5px; font-weight: 800; color: var(--ink); text-align: right; white-space: nowrap; }
.p9m-btr {
  height: 30px;
  background: var(--ice);
  border-radius: 999px;
  overflow: hidden;
  position: relative;
}
.p9m-bfi {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, var(--red-start), var(--red-end));
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding-right: 12px;
  color: #FFFFFF;
  font-size: 17.5px;
  font-weight: 800;
}
.p9m-bfi.good { background: linear-gradient(90deg, var(--g1), var(--g3)); }
.p9m-bgap { font-size: 23px; font-weight: 900; color: var(--a2); text-align: right; white-space: nowrap; }
.p9m-bgap.good { color: var(--g1); }

.p9m-bot {
  flex: 1.02;
  display: grid;
  grid-template-columns: 1.12fr 0.88fr;
  gap: 18px;
  min-height: 0;
}
.p9m-feat-col {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  min-height: 0;
}
.p9m-fband {
  flex: 1;
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: grid;
  grid-template-columns: 208px 1fr;
  box-shadow: 0 7px 20px rgba(var(--g2-rgb), 0.06);
}
.p9m-fbadge {
  background: linear-gradient(145deg, var(--g1), var(--deep));
  color: #FFFFFF;
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.p9m-fbadge.em { background: linear-gradient(145deg, var(--red-start), var(--red-end)); }
.p9m-fnum { font-size: 17px; font-weight: 800; color: #FFE48A; letter-spacing: 1px; }
.p9m-fkey { font-size: 27px; font-weight: 900; color: #FFFFFF; line-height: 1.24; }
.p9m-fcontent {
  padding: 16px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}
.p9m-ftitle { font-size: 26px; font-weight: 800; color: var(--g1); line-height: 1.25; }
.p9m-fdesc { font-size: 21px; font-weight: 600; color: var(--ink); line-height: 1.38; }
.p9m-fact {
  display: inline-flex;
  align-self: flex-start;
  padding: 6px 16px;
  border-radius: 8px;
  background: var(--ice);
  color: var(--g1);
  font-size: 19.5px;
  font-weight: 800;
}

.p9m-pil-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  min-height: 0;
}
.p9m-pcard {
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 7px 20px rgba(var(--g2-rgb), 0.06);
}
.p9m-phead {
  background: linear-gradient(95deg, var(--g1), var(--g3));
  padding: 12px 14px;
  color: #FFFFFF;
  font-size: 18.5px;
  font-weight: 800;
  line-height: 1.25;
  white-space: nowrap;
  flex-shrink: 0;
}
.p9m-phead.red { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.p9m-pbody {
  flex: 1;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.p9m-pstat {
  font-size: 36px;
  font-weight: 900;
  color: var(--a2);
  line-height: 1.24;
  flex-shrink: 0;
}
.p9m-pstat.good { color: var(--g1); }
.p9m-pdesc {
  flex: 1;
  background: var(--tint);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px 13px;
  display: flex;
  align-items: center;
  font-size: 19.5px;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.40;
}
.p9m-pact {
  background: var(--ice);
  border-radius: 8px;
  padding: 8px 12px;
  font-size: 18px;
  font-weight: 800;
  color: var(--g1);
  line-height: 1.32;
  flex-shrink: 0;
}

.p9m-takeaway {
  background: linear-gradient(95deg, var(--scrim-dark) 0%, var(--g1) 58%, var(--deep) 100%);
  border-radius: 14px;
  padding: 13px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  flex-shrink: 0;
  box-shadow: 0 8px 20px rgba(var(--shadow-rgb), 0.20);
}
.p9m-tk-left { display: flex; align-items: center; gap: 16px; min-width: 0; }
.p9m-tk-badge {
  padding: 6px 16px;
  border-radius: 8px;
  background: #FFE48A;
  color: var(--g1);
  font-size: 17px;
  font-weight: 900;
  white-space: nowrap;
  flex-shrink: 0;
}
.p9m-tk-text { font-size: 20px; font-weight: 700; color: #FFFFFF; line-height: 1.32; }
.p9m-tk-tag { font-size: 18px; font-weight: 800; color: #FFE48A; white-space: nowrap; flex-shrink: 0; }

/* ========== 高密度瀑布贡献桥看板：waterfall-split（顶部大数带 + 左饱和垂直瀑布桥 + 右斑马纹大字明细表 + 深色核心引擎块） ========== */
.wf-shell {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}
.wf-main {
  flex: 1;
  display: grid;
  grid-template-columns: 1.16fr 0.84fr;
  gap: 20px;
  min-height: 0;
}
.wf-left {
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 18px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(var(--g2-rgb), 0.07);
  min-height: 0;
}
.wf-chart-box {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 0;
}
.wf-right {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
  min-height: 0;
}
.wf-table-card {
  flex: 1;
  background: #FFFFFF;
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(var(--g2-rgb), 0.07);
  min-height: 0;
}
.wf-tbl {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  flex: 1;
}
.wf-tbl th {
  background: linear-gradient(90deg, var(--g1), var(--g3));
  color: #FFFFFF;
  font-size: 18.5px;
  font-weight: 800;
  padding: 10px 14px;
  text-align: left;
}
.wf-tbl th:first-child { border-radius: 8px 0 0 8px; }
.wf-tbl th:last-child { border-radius: 0 8px 8px 0; }
.wf-tbl td {
  padding: 10px 14px;
  border-bottom: 1px solid var(--ice);
  vertical-align: middle;
}
.wf-tbl tbody tr:nth-child(even) td { background: var(--tint); }
.wf-tbl tr:last-child td { border-bottom: none; }
.wf-td-name { font-size: 22px; font-weight: 800; color: var(--ink); white-space: nowrap; }
.wf-td-val { font-size: 25px; font-weight: 900; color: var(--g1); white-space: nowrap; }
.wf-td-val.em { color: var(--a2); }
.wf-td-pct { font-size: 20px; font-weight: 800; color: var(--g2); white-space: nowrap; }
.wf-pct-cell { display: flex; align-items: center; gap: 10px; }
.wf-pct-bar { width: 76px; height: 12px; background: var(--ice-deep); border-radius: 999px; overflow: hidden; flex-shrink: 0; }
.wf-pct-fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--g1), var(--g3)); }
.wf-pct-fill.em { background: linear-gradient(90deg, var(--red-start), var(--red-end)); }
.wf-td-sub { font-size: 19px; font-weight: 700; color: var(--muted); white-space: nowrap; }

.wf-hero-box {
  background: linear-gradient(120deg, var(--scrim-dark) 0%, var(--g1) 54%, var(--deep) 100%);
  border-radius: 16px;
  padding: 18px 24px;
  display: grid;
  grid-template-columns: 186px 1fr;
  gap: 20px;
  align-items: center;
  flex-shrink: 0;
  box-shadow: 0 10px 26px rgba(var(--shadow-rgb), 0.22);
}
.wf-hb-left {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-right: 18px;
  border-right: 1.5px solid rgba(255, 255, 255, 0.22);
}
.wf-hb-num {
  font-size: 52px;
  font-weight: 900;
  color: #FFE48A;
  line-height: 1.28;
  letter-spacing: -0.6px;
}
.wf-hb-kicker {
  font-size: 17.5px;
  font-weight: 800;
  color: rgba(255, 255, 255, 0.90);
}
.wf-hb-right { display: flex; flex-direction: column; gap: 8px; }
.wf-hb-title { font-size: 25px; font-weight: 800; color: #FFFFFF; line-height: 1.26; }
.wf-hb-desc { font-size: 19px; font-weight: 600; color: rgba(255, 255, 255, 0.92); line-height: 1.38; }
.wf-hb-tags { display: flex; flex-wrap: wrap; gap: 8px; }
.wf-hb-tag {
  padding: 5px 14px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.16);
  border: 1px solid rgba(255, 228, 138, 0.45);
  color: #FFE48A;
  font-size: 17.5px;
  font-weight: 800;
}

/* ========== P10：顶左 58% 全景高铁大图+渐变遮罩总研判 + 顶右 42% 四阶递深视野阶梯 / 底左 2×2 机遇格 + 底右 4 级朱红破题带 ========== */
.p10v-top {
  height: 326px;
  display: grid;
  grid-template-columns: 1.38fr 1fr;
  gap: 20px;
  flex-shrink: 0;
}
.p10v-hero {
  position: relative;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 12px 28px rgba(var(--shadow-rgb), 0.18);
}
.p10v-hero-img { width: 100%; height: 100%; object-fit: cover; display: block; }
.p10v-hero-content {
  position: absolute;
  left: 26px;
  right: 26px;
  bottom: 20px;
  top: 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  z-index: 3;
}
.p10v-hbadge {
  align-self: flex-start;
  padding: 5px 15px;
  border-radius: 999px;
  background: #FFE48A;
  color: var(--g1);
  font-size: 16px;
  font-weight: 800;
}
.p10v-hmain { font-size: 46px; font-weight: 800; color: #FFFFFF; line-height: 1.3; }
.p10v-hsub { font-size: 18.5px; font-weight: 700; color: rgba(255, 255, 255, 0.94); margin-top: 2px; }
.p10v-hpills { display: flex; align-items: center; gap: 10px; }
.p10v-hp {
  padding: 5px 15px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.18);
  border: 1px solid rgba(255, 255, 255, 0.34);
  color: #FFFFFF;
  font-size: 15.5px;
  font-weight: 800;
}

.p10v-ladder {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  box-shadow: 0 8px 22px rgba(var(--g2-rgb), 0.07);
}
.p10v-steps { flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }
.p10v-step {
  flex: 1;
  border-radius: 10px;
  padding: 8px 16px;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.p10v-step.s0 { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.p10v-step.s1 { background: linear-gradient(95deg, var(--deep), var(--g2)); }
.p10v-step.s2 { background: linear-gradient(95deg, var(--g1), var(--deep)); }
.p10v-step.s3 { background: linear-gradient(95deg, var(--g1), var(--g1)); }
.p10v-sdim { font-size: 15px; font-weight: 800; color: #FFE48A; white-space: nowrap; }
.p10v-skey { font-size: 21px; font-weight: 800; color: #FFFFFF; white-space: nowrap; }
.p10v-ssub { font-size: 14px; font-weight: 600; color: rgba(255, 255, 255, 0.92); text-align: right; }

.p10v-bot {
  flex: 1;
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: 20px;
  min-height: 0;
}
.p10v-panel {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 8px 22px rgba(var(--g2-rgb), 0.06);
  min-height: 0;
}
.p10v-phead {
  background: linear-gradient(95deg, var(--g1), var(--g3));
  padding: 10px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}
.p10v-panel.chg .p10v-phead {
  background: linear-gradient(95deg, var(--red-end), var(--red-start));
}
.p10v-pht { font-size: 20px; font-weight: 800; color: #FFFFFF; }
.p10v-phn { font-size: 14.5px; font-weight: 700; color: rgba(255, 255, 255, 0.92); }
.p10v-pbody {
  flex: 1;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  min-height: 0;
}
.p10v-opp-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr;
  gap: 12px;
  min-height: 0;
}
.p10v-ocard {
  background: linear-gradient(155deg, var(--tint) 0%, var(--ice) 100%);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 15px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
}
.p10v-otag { font-size: 14px; font-weight: 800; color: var(--g2); }
.p10v-ot { font-size: 19px; font-weight: 800; color: var(--g1); line-height: 1.28; }
.p10v-od { font-size: 14.5px; font-weight: 600; color: var(--ink); line-height: 1.4; }
.p10v-of { font-size: 14px; font-weight: 800; color: var(--g1); }

.p10v-chg-list {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  min-height: 0;
}
.p10v-crow {
  flex: 1;
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  border-radius: 11px;
  padding: 10px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
.p10v-ctop { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.p10v-ct { font-size: 18px; font-weight: 800; color: var(--a2); }
.p10v-cf {
  padding: 3px 10px;
  border-radius: 6px;
  background: rgba(var(--accent-rgb), 0.11);
  color: var(--a2);
  font-size: 13.5px;
  font-weight: 800;
  white-space: nowrap;
}
.p10v-cd { font-size: 14.5px; font-weight: 600; color: var(--ink); line-height: 1.38; }

/* ========== P11：左全高深蓝三层脊 + 右三层异构蓝图（深蓝→白底朱红数据→实景渐变浮数，打破纯蓝单一） ========== */
.p11v-shell { flex: 1; display: grid; grid-template-columns: 392px 1fr; gap: 22px; min-height: 0; }
.p11v-spine {
  background: linear-gradient(165deg, var(--g1) 0%, var(--deep) 55%, var(--g3) 100%);
  border-radius: 16px;
  padding: 22px 22px;
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  box-shadow: 0 10px 26px rgba(var(--shadow-rgb), 0.25);
}
.p11v-sp-tag { font-size: 16px; font-weight: 800; color: #FFE48A; }
.p11v-sp-hero { font-size: 46px; font-weight: 800; color: #FFFFFF; line-height: 1.32; margin-top: 2px; }
.p11v-sp-desc { font-size: 15.5px; font-weight: 600; color: rgba(255,255,255,0.92); line-height: 1.42; margin-top: 4px; }
.p11v-sp-kpis {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.p11v-sk {
  background: rgba(255,255,255,0.14);
  border: 1px solid rgba(255,255,255,0.24);
  border-radius: 11px;
  padding: 13px 14px;
  display: flex;
  flex-direction: column;
  gap: 3px;
}
.p11v-sk-v { font-size: 32px; font-weight: 800; color: #FFE48A; line-height: 1.32; }
.p11v-sk-l { font-size: 14px; font-weight: 700; color: rgba(255,255,255,0.94); }
.p11v-sp-prog {
  background: rgba(0, 0, 0, 0.18);
  border: 1px solid rgba(255,255,255,0.16);
  border-radius: 11px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.p11v-sp-box {
  background: rgba(255,255,255,0.13);
  border: 1.5px solid rgba(255,255,255,0.26);
  border-radius: 12px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.p11v-sb-t { font-size: 17px; font-weight: 800; color: #FFE48A; }
.p11v-sb-d { font-size: 15.5px; font-weight: 700; color: #FFFFFF; line-height: 1.38; }
.p11v-right { display: flex; flex-direction: column; justify-content: space-between; gap: 15px; min-height: 0; }
.p11v-band { background: #FFFFFF; border: 1px solid var(--border); border-radius: 14px; padding: 13px 18px; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 6px 18px rgba(var(--g2-rgb), 0.06); min-height: 0; }
.p11v-pos2 { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; flex: 1; }
.p11v-pbox { position: relative; padding: 14px 34px 14px 22px; color: #FFFFFF; display: flex; align-items: center; justify-content: space-between; gap: 14px; }
.p11v-pbox.p1 { padding: 14px 22px 14px 38px; }
.p11v-pb-t { font-size: 23px; font-weight: 800; color: #FFFFFF; }
.p11v-pb-s { font-size: 14px; font-weight: 600; color: rgba(255,255,255,0.92); margin-top: 3px; line-height: 1.32; }
.p11v-pb-kpi { text-align: right; flex-shrink: 0; padding-left: 12px; border-left: 1px solid rgba(255,255,255,0.28); }
.p11v-pb-kv { font-size: 32px; font-weight: 800; color: #FFE48A; line-height: 1.25; white-space: nowrap; }
.p11v-pb-kl { font-size: 13px; font-weight: 700; color: rgba(255,255,255,0.9); white-space: nowrap; }

.p11v-chev3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; flex: 1; }
.p11v-ch {
  padding: 14px 24px 14px 22px;
  color: #FFFFFF;
  clip-path: polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%, 14px 50%);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
.p11v-ch:first-child { clip-path: polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%); padding-left: 18px; }
.p11v-ch.c0 { background: linear-gradient(95deg, var(--g1), var(--g2)); }
.p11v-ch.c1 { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.p11v-ch.c2 { background: linear-gradient(95deg, var(--g3), var(--main)); }
.p11v-ch-t { font-size: 24px; font-weight: 800; color: #FFFFFF; }
.p11v-ch-s { font-size: 14.5px; font-weight: 600; color: rgba(255,255,255,0.93); line-height: 1.32; }

/* 中层高反差亮色数据动力卡（打破深蓝叠深蓝单调感，引入朱红大数与进度条） */
.p11v-drv-row { display: grid; grid-template-columns: 1fr 28px 1fr 28px 1fr; align-items: stretch; gap: 6px; flex: 1; min-height: 0; }
.p11v-dcard {
  background: linear-gradient(155deg, var(--tint) 0%, #FFFFFF 100%);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 13px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}
.p11v-dcard.em { background: linear-gradient(155deg, var(--accent-soft) 0%, #FFFFFF 100%); border-color: var(--accent-border); }
.p11v-dc-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.p11v-dc-tag { padding: 4px 11px; border-radius: 6px; background: linear-gradient(95deg, var(--g1), var(--g2)); color: #FFFFFF; font-size: 15px; font-weight: 800; white-space: nowrap; }
.p11v-dcard.em .p11v-dc-tag { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.p11v-dc-val { font-size: 34px; font-weight: 800; color: var(--g1); line-height: 1.32; white-space: nowrap; }
.p11v-dcard.em .p11v-dc-val { color: var(--a2); }
.p11v-dc-brow { display: flex; align-items: center; gap: 10px; }
.p11v-dc-tr { flex: 1; height: 10px; background: var(--ice-deep); border-radius: 999px; overflow: hidden; }
.p11v-dc-fi { height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--g1), var(--g3)); }
.p11v-dcard.em .p11v-dc-fi { background: linear-gradient(90deg, var(--red-start), var(--red-end)); }
.p11v-dc-pct { font-size: 15px; font-weight: 800; color: var(--g1); white-space: nowrap; }
.p11v-dcard.em .p11v-dc-pct { color: var(--a2); }
.p11v-dc-s { font-size: 15px; font-weight: 700; color: var(--ink); line-height: 1.38; }
.p11v-arr-wrap { display: flex; align-items: center; justify-content: center; }
.p11v-arr { width: 26px; height: 26px; border-radius: 50%; background: var(--tint); border: 1px solid var(--border-strong); color: var(--g2); font-size: 16px; font-weight: 900; display: flex; align-items: center; justify-content: center; }

.p11v-cards3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; flex: 1; min-height: 0; }
.p11v-pic-card { border-radius: 12px; overflow: hidden; background: var(--tint); border: 1px solid var(--border); display: flex; flex-direction: column; box-shadow: 0 5px 16px rgba(var(--g2-rgb), 0.08); min-height: 0; }
.p11v-pc-pic { position: relative; width: 100%; height: 194px; flex-shrink: 0; overflow: hidden; }
.p11v-pc-img { width: 100%; height: 100%; object-fit: cover; display: block; }
.p11v-pc-ov {
  position: absolute;
  left: 12px;
  right: 12px;
  bottom: 10px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  z-index: 3;
}
.p11v-pc-mv { font-size: 30px; font-weight: 800; color: #FFE48A; line-height: 1.38; }
.p11v-pc-ml { font-size: 13px; font-weight: 700; color: rgba(255,255,255,0.92); }
.p11v-pc-badge { padding: 3px 10px; border-radius: 999px; background: rgba(var(--scrim-rgb), 0.84); border: 1px solid rgba(255,255,255,0.28); color: #FFFFFF; font-size: 13px; font-weight: 800; }
.p11v-pc-body { padding: 10px 14px; display: flex; flex-direction: column; gap: 3px; justify-content: center; flex: 1; background: #FFFFFF; }
.p11v-pc-t { font-size: 20px; font-weight: 800; color: var(--g1); }
.p11v-pc-s { font-size: 14px; font-weight: 600; color: var(--muted); line-height: 1.3; }
"""


def _img_uri(src: str) -> str:
    if not src:
        return ""
    p = Path(src)
    return p.resolve().as_uri() if p.exists() else ""


def _photo_tag_or_bg(src: str, cls: str, alt: str, theme: dict[str, str], esc=None) -> str:
    """图片存在则渲染 <img>；缺失时自动降级为同主题深色渐变底板，杜绝裂图图标。"""
    import html as _html
    _e = esc or (lambda s: _html.escape(str(s or ""), quote=True))
    uri_str = _img_uri(src)
    if uri_str:
        return f'<img class="{cls}" src="{_e(uri_str)}" data-src="{_e(src)}" data-pptx="image" alt="{_e(alt)}"/>'
    return (
        f'<div class="{cls}" data-pptx="grad-rect" '
        f'style="background:linear-gradient(135deg,{theme["g1"]},{theme["g2"]} 55%,{theme["g3"]});"></div>'
    )


def _scrim_svg(
    gid: str,
    stops: list[tuple[str, str, float]],
    x1: str = "0%",
    y1: str = "0%",
    x2: str = "0%",
    y2: str = "100%",
) -> str:
    """丝滑半透明渐变遮罩 SVG（导出 PPTX 时自动 3× RGBA 透明叠层，不遮死底图）。"""
    st = "".join(f'<stop offset="{off}" stop-color="{col}" stop-opacity="{op:.2f}"/>' for off, col, op in stops)
    return (
        f'<svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'
        f'<defs><linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient></defs>'
        f'<rect x="0" y="0" width="100" height="100" fill="url(#{gid})"/>'
        f'</svg>'
    )


def _mini_ring_svg(pct: float, color: str = "#125FC3", track: str = "#DCEBFA", size: int = 86) -> str:
    r = 35
    c = 2 * math.pi * r
    dash = c * max(0.0, min(100.0, pct)) / 100.0
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 86 86" aria-hidden="true">'
        f'<circle cx="43" cy="43" r="{r}" fill="none" stroke="{track}" stroke-width="8"/>'
        f'<circle cx="43" cy="43" r="{r}" fill="none" stroke="{color}" stroke-width="8" '
        f'stroke-linecap="round" stroke-dasharray="{dash:.1f} {c:.1f}" transform="rotate(-90 43 43)"/>'
        f'</svg>'
    )


def _blue_donut_svg(segments: list[dict[str, Any]], theme: dict[str, str], sf=None) -> str:
    _sf = sf or (lambda v, d=0.0: float(v))
    cx, cy, r_out, r_in = 108, 108, 96, 62
    colors = [theme["g1"], theme["head"], theme["g4"]]
    total = sum(abs(_sf(s.get("value"))) for s in segments) or 1.0
    ang = -90.0
    paths = []
    for i, s in enumerate(segments):
        sweep = abs(_sf(s.get("value"))) / total * 360.0
        a0, a1 = math.radians(ang + 1.4), math.radians(ang + sweep - 1.4)
        large = 1 if sweep > 180 else 0
        x0o, y0o = cx + r_out * math.cos(a0), cy + r_out * math.sin(a0)
        x1o, y1o = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
        x1i, y1i = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        x0i, y0i = cx + r_in * math.cos(a0), cy + r_in * math.sin(a0)
        d = (
            f"M {x0o:.1f} {y0o:.1f} "
            f"A {r_out} {r_out} 0 {large} 1 {x1o:.1f} {y1o:.1f} "
            f"L {x1i:.1f} {y1i:.1f} "
            f"A {r_in} {r_in} 0 {large} 0 {x0i:.1f} {y0i:.1f} Z"
        )
        paths.append(f'<path d="{d}" fill="{colors[i % len(colors)]}"/>')
        ang += sweep
    return f'<svg width="216" height="216" viewBox="0 0 216 216" aria-hidden="true">{"".join(paths)}</svg>'


def render_editorial_ext_layout(layout: str, slide: dict[str, Any], theme: dict[str, str], helpers: dict[str, Any]) -> str | None:
    e = helpers["e"]
    icon_svg = helpers["icon_svg"]

    # ========== P06：culture-city-gallery（三幅统一横幅实景大图 + 深蓝渐变遮罩浮字 + 对齐细目卡） ==========
    if layout == "culture-city-gallery":
        scrim_stops = [
            ("0%", theme["scrim_mid"], 0.08),
            ("36%", theme["scrim_mid"], 0.16),
            ("66%", theme["scrim_mid"], 0.84),
            ("100%", theme["scrim_dark"], 0.96),
        ]
        cols_html = []
        for idx, c in enumerate(slide.get("columns", [])[:3]):
            hkpis = "".join(f"""
                <div class="p6v-kpi">
                  <div class="p6v-kv {"gold" if k.get("gold") else ""}" data-qa="leaf" data-pptx="text">{e(k['v'])}</div>
                  <div class="p6v-kl" data-qa="leaf" data-pptx="text">{e(k['k'])}</div>
                </div>""" for k in c.get("hero_kpis", [])[:2])
            drows = "".join(f"""
                <div class="p6v-drow" data-pptx="roundrect">
                  <div>
                    <div class="p6v-dk" data-qa="leaf" data-pptx="text">{e(r['k'])}</div>
                    <div class="p6v-ds" data-qa="leaf" data-pptx="text">{e(r['sub'])}</div>
                  </div>
                  <div class="p6v-dv {"red" if r.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(r['v'])}</div>
                </div>""" for r in c.get("details", [])[:2])
            cols_html.append(f"""
            <div class="p6v-col">
              <div class="p6v-card">
                {_photo_tag_or_bg(c.get('photo_path', ''), 'p6v-img', e(c.get('title', '')), theme)}
                <div class="p6v-scrim" data-pptx="svg-gauge">{_scrim_svg(f'sc_p6_{idx}', scrim_stops)}</div>
                <div class="p6v-top-bar geo-svg-overlay">
                  <div class="p6v-pill-l" data-qa="leaf" data-pptx="roundrect-text">{e(c['num'])} · {e(c['title'])}</div>
                  <div class="p6v-pill-r" data-qa="leaf" data-pptx="roundrect-text">{e(c['tag'])}</div>
                </div>
                <div class="p6v-photo-overlay geo-svg-overlay">
                  <div class="p6v-cap" data-qa="leaf" data-pptx="text">{e(c['photo_label'])}</div>
                  <div class="p6v-kpis">{hkpis}</div>
                </div>
              </div>
              <div class="p6v-bot" data-pptx="roundrect">
                {drows}
                <div class="p6v-foot" data-pptx="grad-roundrect">
                  <div class="p6v-fb" data-qa="leaf" data-pptx="roundrect-text">{e(c['foot_badge'])}</div>
                  <div class="p6v-ft" data-qa="leaf" data-pptx="text">{e(c['foot_text'])}</div>
                </div>
              </div>
            </div>""")
        return f'<section class="p6v-grid">{"".join(cols_html)}</section>'

    # ========== P07：invest-dataviz（保持已认可标杆版） ==========
    if layout == "invest-dataviz":
        t_icons = ["flag", "layers", "coin"]
        top3 = "".join(f"""
            <div class="p7c-k">
              <div>
                <div class="p7c-kv {"gold" if x.get("gold") else ""}" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
                <div class="p7c-kl" data-qa="leaf" data-pptx="text">{e(x['label'])}</div>
                <div class="p7c-ks" data-qa="leaf" data-pptx="text">{e(x['sub'])}</div>
              </div>
              <div class="p7c-ico" data-pptx="roundrect"><span data-pptx="svg-icon" style="display:inline-flex;color:#FFE48A;">{icon_svg(x.get('icon', t_icons[i % 3]), 28)}</span></div>
            </div>""" for i, x in enumerate(slide.get("top3", [])[:3]))

        vb = slide["vbar_chart"]
        sers = vb.get("series", [])[:4]
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        tot_f = sum(abs(sf(s.get("value"))) for s in sers) or 1.0
        widths = [max(8, round(abs(sf(s.get("value"))) / tot_f * 100)) for s in sers]
        sb_segs = "".join(
            f'<div class="p7v-sb-seg s{i}" style="width:{widths[i]}%;" data-pptx="grad-rect"><span data-qa="leaf" data-pptx="text">{e(s["label"])} {abs(sf(s.get("value")))/tot_f*100:.0f}%</span></div>'
            if widths[i] >= 14 else f'<div class="p7v-sb-seg s{i}" style="width:{widths[i]}%;" data-pptx="rect"></div>'
            for i, s in enumerate(sers)
        )
        unit_str = vb.get("unit", "")
        ftiles = "".join(f"""
            <div class="p7v-ft {"top" if i == 0 else ""}" data-pptx="roundrect">
              <div class="p7v-ft-v" data-qa="leaf" data-pptx="text">{e(s.get('display') or f"{s['value']}{unit_str}")}</div>
              <div class="p7v-ft-l" data-qa="leaf" data-pptx="text">{e(s['label'])}</div>
              <div class="p7v-ft-p" data-qa="leaf" data-pptx="text">占比 {abs(sf(s.get('value')))/tot_f*100:.1f}%</div>
            </div>""" for i, s in enumerate(sers))
        l_top = f"""
        <div class="p7c-card" style="flex:0.88;" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(vb.get('title', ''))}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(vb.get('note', ''))}</div>
          </div>
          <div class="p7v-stack-bar">{sb_segs}</div>
          <div class="p7v-4tiles">{ftiles}</div>
        </div>"""

        dn = slide["donut_chart"]
        segs = dn.get("segments", [])[:3]
        dcolors = [theme["g1"], theme["head"], theme["g4"]]
        tot_d = sum(abs(sf(s.get("value"))) for s in segs) or 1.0
        dlist = "".join(f"""
            <div class="p7v-ditem">
              <div class="p7v-di-top">
                <div class="p7v-di-k" data-qa="leaf" data-pptx="text">{e(s['label'])}（{abs(sf(s.get('value')))/tot_d*100:.1f}%）</div>
                <div class="p7v-di-v {"red" if i == 0 else ""}" data-qa="leaf" data-pptx="text">{e(s['display'])}</div>
              </div>
              <div class="p7v-di-tr" data-pptx="roundrect"><div class="p7v-di-fi" style="width:{round(abs(sf(s.get('value')))/tot_d*100)}%;background:{dcolors[i % 3]};" data-pptx="roundrect"></div></div>
            </div>""" for i, s in enumerate(segs))
        l_bot = f"""
        <div class="p7c-card" style="flex:1.12;" data-pptx="roundrect">
          <div class="ed-sec-head">
            <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(dn.get('title', ''))}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(dn.get('note', ''))}</div>
          </div>
          <div class="p7v-donut-row">
            <div class="p7v-donut-box">
              <div data-pptx="svg-gauge" style="width:216px;height:216px;">{_blue_donut_svg(segs, theme, sf=sf)}</div>
              <div class="p7v-donut-center">
                <div class="p7v-dc-v" data-qa="leaf" data-pptx="text">{e(dn['center_val'])}</div>
                <div class="p7v-dc-l" data-qa="leaf" data-pptx="text">{e(dn['center_lab'])}</div>
              </div>
            </div>
            <div class="p7v-dlist">{dlist}</div>
          </div>
        </div>"""

        rt = slide["right_table"]
        r_icons = ["spark", "layers", "flag", "check"]
        tr_rows = "".join(f"""
            <tr data-pptx="table-row">
              <td style="padding:11px 14px;white-space:nowrap;">
                <div style="display:flex;align-items:center;gap:8px;">
                  <span data-pptx="svg-icon" style="display:inline-flex;color:var(--g2);">{icon_svg(r.get('icon', r_icons[i % 4]), 19)}</span>
                  <span class="td-name" style="font-size:18.5px;" data-qa="leaf" data-pptx="text">{e(r['area'])}</span>
                </div>
              </td>
              <td class="td-val" style="font-size:23px;padding:11px 12px;white-space:nowrap;" data-qa="leaf" data-pptx="text">{e(r['kpi'])}</td>
              <td class="td-note" style="font-size:16px;padding:11px 14px;line-height:1.35;" data-qa="leaf" data-pptx="text">{e(r['detail'])}</td>
            </tr>""" for i, r in enumerate(rt["rows"][:4]))

        callouts = "".join(f"""
            <div class="p7c-co {"red" if c.get("red") else ""}" data-pptx="roundrect">
              <div class="p7c-co-v" data-qa="leaf" data-pptx="text">{e(c['val'])}</div>
              <div class="p7c-co-t" data-qa="leaf" data-pptx="text">{e(c['title'])}</div>
              <div class="p7c-co-s" data-qa="leaf" data-pptx="text">{e(c['sub'])}</div>
            </div>""" for c in rt["callouts"][:2])
        prog = rt["progress"]
        prog_html = f"""
        <div class="p7c-prog" data-pptx="grad-roundrect">
          <div style="display:flex;align-items:baseline;justify-content:space-between;">
            <div style="font-size:18px;font-weight:800;color:#FFFFFF;" data-qa="leaf" data-pptx="text">{e(prog['label'])}</div>
            <div style="font-size:32px;font-weight:800;color:#FFE48A;line-height:1.25;" data-qa="leaf" data-pptx="text">{e(prog['display'])}</div>
          </div>
          <div style="height:12px;background:rgba(255,255,255,0.22);border-radius:999px;overflow:hidden;" data-pptx="roundrect">
            <div style="height:100%;width:{prog['pct']}%;background:linear-gradient(90deg,#FFE48A,#FFFFFF);border-radius:999px;" data-pptx="grad-roundrect"></div>
          </div>
        </div>"""

        return f"""
        <div class="ed-wrap">
          <section class="p7c-top3" data-pptx="grad-roundrect">{top3}</section>
          <section class="p7c-main">
            <div class="p7c-col">{l_top}{l_bot}</div>
            <div class="p7c-col" style="justify-content:space-between;">
              <div style="display:flex;flex-direction:column;gap:8px;flex:1;">
                <div class="ed-sec-head" style="border-bottom:none;padding-bottom:0;">
                  <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(rt.get('title', ''))}</div></div>
                  <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(rt.get('note', ''))}</div>
                </div>
                <table class="ed-open-table" style="flex:1;">
                  <thead><tr data-pptx="table-head">{"".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (rt.get("table_headers") or ["重点领域", "核心实绩", "关键举措与支撑"])[:3])}</tr></thead>
                  <tbody>{tr_rows}</tbody>
                </table>
              </div>
              <div class="p7c-callouts">{callouts}</div>
              {prog_html}
            </div>
          </section>
        </div>"""

    # ========== P08：livelihood-triad（左 37% 通高生态实景大图+渐变遮罩 / 右 63% 三域异构仪表带） ==========
    if layout == "livelihood-triad":
        hp = slide["hero_photo"]
        p8_scrim = [
            ("0%", theme["scrim_mid"], 0.06),
            ("38%", theme["scrim_mid"], 0.18),
            ("60%", theme["scrim_mid"], 0.82),
            ("100%", theme["scrim_dark"], 0.97),
        ]
        grows = "".join(f"""
            <div class="p8v-grow" data-pptx="roundrect">
              <div>
                <div class="p8v-gt" data-qa="leaf" data-pptx="text">{e(r['tag'])}</div>
                <div class="p8v-gd" data-qa="leaf" data-pptx="text">{e(r['desc'])}</div>
              </div>
              <div class="p8v-gv" data-qa="leaf" data-pptx="text">{e(r['val'])}</div>
            </div>""" for r in hp.get("rows", [])[:3])
        left_hero = f"""
        <div class="p8v-hero">
          {_photo_tag_or_bg(hp.get('photo_path', ''), 'p8v-hero-img', '主视觉实景', theme)}
          <div class="p6v-scrim" data-pptx="svg-gauge">{_scrim_svg('sc_p8_hero', p8_scrim)}</div>
          <div class="p8v-hero-top geo-svg-overlay">
            <div class="p8v-hero-badge" data-qa="leaf" data-pptx="roundrect-text">{e(hp['badge'])}</div>
          </div>
          <div class="p8v-hero-bot geo-svg-overlay">
            <div>
              <div class="p8v-main-num" data-qa="leaf" data-pptx="text">{e(hp['main_num'])}</div>
              <div class="p8v-main-sub" data-qa="leaf" data-pptx="text">{e(hp['main_sub'])}</div>
            </div>
            <div class="p8v-glass-list">{grows}</div>
          </div>
        </div>"""

        sf = slide["safety"]
        fbars = "".join(f"""
            <div class="p8v-fb-row">
              <div class="p8v-fb-top">
                <div class="p8v-fb-k" data-qa="leaf" data-pptx="text">{e(b['k'])}</div>
                <div class="p8v-fb-v" data-qa="leaf" data-pptx="text">{e(b['v'])}</div>
              </div>
              <div class="p8v-fb-tr" data-pptx="roundrect"><div class="p8v-fb-fi" style="width:{b['pct']}%;" data-pptx="grad-roundrect"></div></div>
              <div class="p8v-fb-s" data-qa="leaf" data-pptx="text">{e(b['sub'])}</div>
            </div>""" for b in sf["fund_bars"][:2])
        b1 = f"""
        <div class="p8v-band" data-pptx="roundrect">
          <div class="ed-sec-head" style="padding-bottom:6px;">
            <div class="ed-sec-left"><div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(sf['num'])}</div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(sf['title'])}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(sf['note'])}</div>
          </div>
          <div class="p8v-saf-body">
            <div class="p8v-fbars">{fbars}</div>
            <div class="p8v-saf-co" data-pptx="roundrect">
              <div class="p8v-sc-v" data-qa="leaf" data-pptx="text">{e(sf['callout']['v'])}</div>
              <div class="p8v-sc-k" data-qa="leaf" data-pptx="text">{e(sf['callout']['k'])}</div>
              <div class="p8v-sc-s" data-qa="leaf" data-pptx="text">{e(sf['callout']['sub'])}</div>
            </div>
          </div>
        </div>"""

        ec = slide["ecology"]
        gcols = [theme["deep"], theme["g3"]]
        gauges_html = "".join(f"""
            <div class="p8v-gbox" data-pptx="roundrect">
              <div class="p8v-ring-wrap">
                <div data-pptx="svg-gauge" style="width:86px;height:86px;">{_mini_ring_svg(g['pct'], gcols[i % 2], track=theme['ice_deep'])}</div>
                <div class="p8v-ring-txt" data-qa="leaf" data-pptx="text">{e(g['val'])}</div>
              </div>
              <div>
                <div style="font-size:16.5px;font-weight:800;color:var(--ink);" data-qa="leaf" data-pptx="text">{e(g['label'])}</div>
                <div style="font-size:13.5px;font-weight:600;color:var(--muted);margin-top:2px;" data-qa="leaf" data-pptx="text">{e(g['sub'])}</div>
              </div>
            </div>""" for i, g in enumerate(ec["gauges"][:2]))
        estats = "".join(f"""
            <div class="p8v-est {"red" if s.get("red") else ""}" data-pptx="roundrect">
              <div class="p8v-ev" data-qa="leaf" data-pptx="text">{e(s['v'])}</div>
              <div class="p8v-ek" data-qa="leaf" data-pptx="text">{e(s['k'])}</div>
              <div class="p8v-es" data-qa="leaf" data-pptx="text">{e(s['sub'])}</div>
            </div>""" for s in ec["stats"][:2])
        b2 = f"""
        <div class="p8v-band eco" data-pptx="roundrect">
          <div class="ed-sec-head" style="padding-bottom:6px;">
            <div class="ed-sec-left"><div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(ec['num'])}</div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(ec['title'])}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(ec['note'])}</div>
          </div>
          <div class="p8v-eco-body">
            <div class="p8v-gauges">{gauges_html}</div>
            <div class="p8v-eco-stats">{estats}</div>
          </div>
        </div>"""

        lv = slide["livelihood"]
        hl = lv["highlight"]
        lcards = "".join(f"""
            <div class="p8v-lcard" data-pptx="roundrect">
              <div class="p8v-lv {"red" if s.get("red") else ""}" data-qa="leaf" data-pptx="text">{e(s['v'])}</div>
              <div class="p8v-lk" data-qa="leaf" data-pptx="text">{e(s['k'])}</div>
              <div class="p8v-ls" data-qa="leaf" data-pptx="text">{e(s['sub'])}</div>
            </div>""" for s in lv["stats"][:2])
        b3 = f"""
        <div class="p8v-band liv" data-pptx="roundrect">
          <div class="ed-sec-head" style="padding-bottom:6px;">
            <div class="ed-sec-left"><div class="ed-num-tag" data-qa="leaf" data-pptx="roundrect-text">{e(lv['num'])}</div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(lv['title'])}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(lv['note'])}</div>
          </div>
          <div class="p8v-liv-body">
            <div class="p8v-hl" data-pptx="grad-roundrect">
              <div class="p8v-hl-b" data-qa="leaf" data-pptx="roundrect-text">{e(hl['badge'])}</div>
              <div class="p8v-hl-v" data-qa="leaf" data-pptx="text">{e(hl['v'])}</div>
              <div class="p8v-hl-k" data-qa="leaf" data-pptx="text">{e(hl['k'])}</div>
              <div class="p8v-hl-s" data-qa="leaf" data-pptx="text">{e(hl['sub'])}</div>
            </div>
            {lcards}
          </div>
        </div>"""

        return f"""
        <section class="p8v-shell">
          {left_hero}
          <div class="p8v-right">{b1}{b2}{b3}</div>
        </section>"""

    # ========== P09：problems-matrix（高密度 6 形态异构诊断大屏：雷达+双警戒环 + 粗轨能量差距条 + 双层破局带 + 渐变顶帽三联卡 + 定调通栏） ==========
    if layout == "problems-matrix":
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        bars = list(slide.get("gap_bars", []))[:5]
        parsed = []
        for b in bars:
            pct = max(8.0, min(100.0, sf(b.get("pct", 50), 50.0)))
            parsed.append({
                "k": str(b.get("k", "")),
                "v": str(b.get("v", f"{int(round(pct))}%")),
                "pct": pct,
                "gap": round(pct - 100.0),
                "red": bool(b.get("red", pct < 70)),
            })

        # 雷达图数据：优先用 radar_ratios / radar_labels，否则直接从 gap_bars 派生
        if slide.get("radar_ratios"):
            radar_ratios = [max(0.08, min(1.0, sf(v, 0.5))) for v in slide["radar_ratios"][:5]]
        else:
            radar_ratios = [max(0.08, min(1.0, it["pct"] / 100.0)) for it in parsed[:5]]
        while len(radar_ratios) < 5:
            radar_ratios.append(0.55)

        if slide.get("radar_labels"):
            rlabs = [str(x) for x in slide["radar_labels"][:5]]
        else:
            rlabs = [f"{it['k'][:4]} {it['v']}" for it in parsed[:5]]
        while len(rlabs) < 5:
            rlabs.append("")

        # 前 2 项最弱短板做大号 SVG 警戒环形仪表盘
        weakest2 = sorted(parsed, key=lambda x: x["pct"])[:2]
        ring_cards = []
        for idx_w, w_item in enumerate(weakest2):
            ring_col = "#FFE48A" if idx_w == 0 else "#FF9E8A"
            ring_cards.append(f"""
            <div class="p9m-ring-card" data-pptx="roundrect">
              <div class="p9m-ring-wrap">
                <div data-pptx="svg-gauge" style="width:112px;height:112px;">{_mini_ring_svg(w_item['pct'], ring_col, track='rgba(255,255,255,0.20)', size=112)}</div>
                <div class="p9m-ring-num" data-qa="leaf" data-pptx="text">{e(w_item['v'])}</div>
              </div>
              <div style="min-width:0;">
                <div class="p9m-rc-k" data-qa="leaf" data-pptx="text">{e(w_item['k'])}</div>
                <div class="p9m-rc-gap" data-qa="leaf" data-pptx="text">距头部 {w_item['gap']}pt</div>
                <div class="p9m-rc-sub" data-qa="leaf" data-pptx="text">{"头号核心堵点" if idx_w == 0 else "次核心攻坚项"}</div>
              </div>
            </div>""")

        top_left = f"""
        <div class="p9m-dark-radar" data-pptx="grad-roundrect">
          <div class="p9m-dhead">
            <div class="p9m-dt" data-qa="leaf" data-pptx="text">{e(slide.get('radar_title', '五维能力对标雷达与核心警戒'))}</div>
            <div class="p9m-dn" data-qa="leaf" data-pptx="roundrect-text">{e(slide.get('radar_note', '外框头部 · 实域现状'))}</div>
          </div>
          <div class="p9m-dr-body">
            <div class="p9m-radar-box">
              <div data-pptx="svg-gauge" style="width:274px;height:256px;">{radar_web_svg(radar_ratios, 'rd_p9m', w=274, h=256, fill_color="rgba(255, 228, 138, 0.32)", stroke_color="#FFE48A", ref_color="rgba(255,255,255,0.72)", grid_fill="rgba(255,255,255,0.06)", grid_stroke="rgba(255,255,255,0.24)")}</div>
              <div class="p9m-rlab" style="top:0;left:50%;transform:translateX(-50%);" data-qa="leaf" data-pptx="text">{e(rlabs[0])}</div>
              <div class="p9m-rlab" style="top:100px;right:0;" data-qa="leaf" data-pptx="text">{e(rlabs[1])}</div>
              <div class="p9m-rlab" style="bottom:0;right:10px;" data-qa="leaf" data-pptx="text">{e(rlabs[2])}</div>
              <div class="p9m-rlab" style="bottom:0;left:10px;" data-qa="leaf" data-pptx="text">{e(rlabs[3])}</div>
              <div class="p9m-rlab" style="top:100px;left:0;" data-qa="leaf" data-pptx="text">{e(rlabs[4])}</div>
            </div>
            <div class="p9m-rings">{"".join(ring_cards)}</div>
          </div>
        </div>"""

        gbars = "".join(f"""
            <div class="p9m-brow">
              <div class="p9m-bk" data-qa="leaf" data-pptx="text">{e(it['k'])}</div>
              <div class="p9m-btr" data-pptx="roundrect">
                <div class="p9m-bfi {"" if it['red'] else "good"}" style="width:{max(22.0, it['pct']):.1f}%;" data-pptx="grad-roundrect">
                  <span data-qa="leaf" data-pptx="text">{e(it['v'])}</span>
                </div>
              </div>
              <div class="p9m-bgap {"" if it['red'] else "good"}" data-qa="leaf" data-pptx="text">{it['gap']}pt</div>
            </div>""" for it in parsed)

        top_right = f"""
        <div class="p9m-bars-panel" data-pptx="roundrect">
          <div class="panel-top" style="padding-bottom:8px;">
            <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(slide.get('gap_title', '五维运营能力对标差距'))}</div></div>
            <div class="panel-pill" style="font-size:16.5px;padding:5px 14px;" data-qa="leaf" data-pptx="roundrect-text">{e(slide.get('gap_note', '满格 = 头部 100%'))}</div>
          </div>
          <div class="p9m-bars">{gbars}</div>
        </div>"""

        feat_bands = "".join(f"""
            <div class="p9m-fband" data-pptx="roundrect">
              <div class="p9m-fbadge {"em" if idx_f == 0 else ""}" data-pptx="grad-rect">
                <div class="p9m-fnum" data-qa="leaf" data-pptx="text">核心短板 {e(f['num'])}</div>
                <div class="p9m-fkey" data-qa="leaf" data-pptx="text">{e(f['key'])}</div>
              </div>
              <div class="p9m-fcontent">
                <div class="p9m-ftitle" data-qa="leaf" data-pptx="text">{e(f['title'])}</div>
                <div class="p9m-fdesc" data-qa="leaf" data-pptx="text">{e(f['desc'])}</div>
                <div class="p9m-fact" data-qa="leaf" data-pptx="roundrect-text">▶ {e(f['action'])}</div>
              </div>
            </div>""" for idx_f, f in enumerate(slide.get("featured_diag", [])[:2]))

        pil_cards = []
        for p in slide.get("pillar_diag", [])[:3]:
            p_head_txt = f"{p['num']} · {p['title']}"
            p_hfs = "16.5px" if len(p_head_txt) >= 12 else "18.5px"
            pil_cards.append(f"""
            <div class="p9m-pcard" data-pptx="roundrect">
              <div class="p9m-phead {"red" if p.get("red", True) else ""}" style="font-size:{p_hfs};" data-qa="leaf" data-pptx="grad-rect">{e(p_head_txt)}</div>
              <div class="p9m-pbody">
                <div class="p9m-pstat {"" if p.get("red", True) else "good"}" data-qa="leaf" data-pptx="text">{e(p['stat'])}</div>
                <div class="p9m-pdesc" data-qa="leaf" data-pptx="roundrect-text">{e(p['desc'])}</div>
                {f'<div class="p9m-pact" data-qa="leaf" data-pptx="roundrect-text">▶ {e(p["action"])}</div>' if p.get("action") else ""}
              </div>
            </div>""")
        pil_cards = "".join(pil_cards)

        worst = weakest2[0] if weakest2 else {"k": "核心短板", "gap": -40}
        tk = slide.get("takeaway") or {}
        if isinstance(tk, str):
            tk_badge, tk_text, tk_tag = "优先攻坚", tk, f"头号短板 {worst['gap']}pt"
        else:
            tk_badge = tk.get("badge") or "优先攻坚"
            tk_text = tk.get("text") or f"集中资源优先攻克「{worst['k']}（{worst['gap']}pt）」与核心堵点，补齐短板形成下阶段确定性增长。"
            tk_tag = tk.get("tag") or f"头号攻坚 {worst['gap']}pt"

        takeaway_html = f"""
        <div class="p9m-takeaway" data-pptx="grad-roundrect">
          <div class="p9m-tk-left">
            <div class="p9m-tk-badge" data-qa="leaf" data-pptx="roundrect-text">{e(tk_badge)}</div>
            <div class="p9m-tk-text" data-qa="leaf" data-pptx="text">{e(tk_text)}</div>
          </div>
          <div class="p9m-tk-tag" data-qa="leaf" data-pptx="text">{e(tk_tag)}</div>
        </div>"""

        return f"""
        <section class="p9m-shell">
          <div class="p9m-top">{top_left}{top_right}</div>
          <div class="p9m-bot">
            <div class="p9m-feat-col">{feat_bands}</div>
            <div class="p9m-pil-grid">{pil_cards}</div>
          </div>
          {takeaway_html}
        </section>"""

    # ========== 高密度瀑布贡献桥看板：waterfall-split（可选顶 KPI 丝带 + 左饱满瀑布贡献桥 + 右斑马纹大字明细表 + 深色核心引擎块） ==========
    if layout == "waterfall-split":
        sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
        render_kpi_ribbon = helpers["render_kpi_ribbon"]
        kpis_src = slide.get("kpis")
        if not kpis_src and slide.get("top4"):
            # 兼容外部模型误传 top4（v/k/s）格式，自动转为顶栏大数丝带
            kpis_src = [
                {
                    "value": str(x.get("v") or x.get("value") or ""),
                    "unit": str(x.get("unit") or ""),
                    "label": str(x.get("k") or x.get("label") or "") + (f"（{x['s']}）" if x.get("s") else ""),
                    "red": idx == 0 or bool(x.get("red") or x.get("gold")),
                }
                for idx, x in enumerate(slide["top4"][:4])
            ]
        kpi_html = render_kpi_ribbon(kpis_src) if kpis_src else ""

        chart = slide.get("waterfall", {})
        items = list(chart.get("items", []))[:6]
        unit = str(chart.get("unit", ""))
        total_label = str(chart.get("total_label", "合计"))
        vals = [max(0.0, sf(it.get("value", 0), 0.0)) for it in items]
        total_val = sf(chart.get("total_value"), sum(vals)) if chart.get("total_value") is not None else sum(vals)
        if total_val <= 0:
            total_val = sum(vals) or 1.0

        # 高密度饱满 SVG 垂直瀑布贡献桥图（940 x 520，柱宽加粗、顶满画框）
        w_svg, h_svg = 940, 520
        pad_l, pad_r, pad_t, pad_b = 54, 18, 36, 70
        plot_w = w_svg - pad_l - pad_r
        plot_h = h_svg - pad_t - pad_b
        n_cols = len(items) + 1
        slot_w = plot_w / max(1, n_cols)
        bar_w = min(114.0, slot_w * 0.72)
        max_y = total_val * 1.09

        def _y(v: float) -> float:
            return pad_t + plot_h * (1.0 - max(0.0, v) / max_y)

        grid_svg = []
        for g_idx in range(5):
            gv = max_y * (g_idx / 4.0)
            gy = _y(gv)
            grid_svg.append(
                f'<line x1="{pad_l}" y1="{gy:.1f}" x2="{w_svg - pad_r}" y2="{gy:.1f}" '
                f'stroke="{theme["border"]}" stroke-width="{"1.8" if g_idx == 0 else "1.1"}" '
                f'{"stroke-dasharray=\"4,4\"" if g_idx > 0 else ""}/>'
            )
            lbl_v = f"{gv:.1f}" if max_y < 20 else f"{int(round(gv))}"
            grid_svg.append(
                f'<text x="{pad_l - 10}" y="{gy + 5:.1f}" text-anchor="end" font-size="16" font-weight="700" '
                f'fill="{theme["muted"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{lbl_v}</text>'
            )

        max_lbl_len = max((len(str(it.get("label", ""))) for it in items), default=4)
        xlbl_fs = 19 if max_lbl_len <= 5 else (16.5 if max_lbl_len <= 7 else 14)
        xsub_fs = 15.5 if max_lbl_len <= 6 else 13.5
        bars_svg, connectors_svg, labels_svg = [], [], []
        cum = 0.0
        for i, it in enumerate(items):
            v = vals[i]
            y_bot = _y(cum)
            y_top = _y(cum + v)
            bh = max(12.0, y_bot - y_top)
            cx = pad_l + slot_w * (i + 0.5)
            bx = cx - bar_w / 2.0
            is_top = i == 0 or bool(it.get("highlight"))
            grad_id = "wf_accent" if is_top else "wf_main"
            bars_svg.append(
                f'<rect x="{bx:.1f}" y="{y_top:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" rx="8" fill="url(#{grad_id})"/>'
            )
            next_cx = pad_l + slot_w * (i + 1.5)
            next_bx = next_cx - bar_w / 2.0
            connectors_svg.append(
                f'<line x1="{bx + bar_w:.1f}" y1="{y_top:.1f}" x2="{next_bx:.1f}" y2="{y_top:.1f}" '
                f'stroke="{theme["muted"]}" stroke-width="1.6" stroke-dasharray="4,4" stroke-opacity="0.72"/>'
            )
            val_txt = it.get("display") or f"+{v:g}{unit}"
            pct_v = (v / total_val) * 100.0 if total_val > 0 else 0.0
            labels_svg.append(
                f'<text x="{cx:.1f}" y="{y_top - 12:.1f}" text-anchor="middle" font-size="22" font-weight="900" '
                f'fill="{theme["a2"] if is_top else theme["g1"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(val_txt)}</text>'
            )
            if bh >= 28:
                labels_svg.append(
                    f'<text x="{cx:.1f}" y="{y_top + bh / 2.0 + 6:.1f}" text-anchor="middle" font-size="16.5" font-weight="800" '
                    f'fill="#FFFFFF" font-family="Microsoft YaHei, PingFang SC, sans-serif">{pct_v:.1f}%</text>'
                )
            lbl_str = str(it.get("label", ""))
            if len(lbl_str) > 8:
                mid = (len(lbl_str) + 1) // 2
                labels_svg.append(
                    f'<text x="{cx:.1f}" y="{pad_t + plot_h + 24:.1f}" text-anchor="middle" font-size="{xlbl_fs}" font-weight="800" '
                    f'fill="{theme["ink"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(lbl_str[:mid])}</text>'
                )
                labels_svg.append(
                    f'<text x="{cx:.1f}" y="{pad_t + plot_h + 44:.1f}" text-anchor="middle" font-size="{xlbl_fs}" font-weight="800" '
                    f'fill="{theme["ink"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(lbl_str[mid:])}</text>'
                )
                if it.get("sub"):
                    labels_svg.append(
                        f'<text x="{cx:.1f}" y="{pad_t + plot_h + 64:.1f}" text-anchor="middle" font-size="{xsub_fs}" font-weight="700" '
                        f'fill="{theme["muted"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(it["sub"])}</text>'
                    )
            else:
                labels_svg.append(
                    f'<text x="{cx:.1f}" y="{pad_t + plot_h + 30:.1f}" text-anchor="middle" font-size="{xlbl_fs}" font-weight="800" '
                    f'fill="{theme["ink"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(lbl_str)}</text>'
                )
                if it.get("sub"):
                    labels_svg.append(
                        f'<text x="{cx:.1f}" y="{pad_t + plot_h + 56:.1f}" text-anchor="middle" font-size="{xsub_fs}" font-weight="700" '
                        f'fill="{theme["muted"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(it["sub"])}</text>'
                    )
            cum += v

        t_cx = pad_l + slot_w * (len(items) + 0.5)
        t_bx = t_cx - bar_w / 2.0
        t_top = _y(total_val)
        t_bot = _y(0.0)
        bars_svg.append(
            f'<rect x="{t_bx:.1f}" y="{t_top:.1f}" width="{bar_w:.1f}" height="{max(14.0, t_bot - t_top):.1f}" rx="8" fill="url(#wf_total)"/>'
        )
        t_disp = chart.get("total_display") or f"{total_val:g}{unit}"
        labels_svg.append(
            f'<text x="{t_cx:.1f}" y="{t_top - 12:.1f}" text-anchor="middle" font-size="24" font-weight="900" '
            f'fill="{theme["g1"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(t_disp)}</text>'
        )
        labels_svg.append(
            f'<text x="{t_cx:.1f}" y="{t_top + (t_bot - t_top) / 2.0 + 7:.1f}" text-anchor="middle" font-size="18" font-weight="900" '
            f'fill="#FFE48A" font-family="Microsoft YaHei, PingFang SC, sans-serif">100%</text>'
        )
        labels_svg.append(
            f'<text x="{t_cx:.1f}" y="{pad_t + plot_h + 30:.1f}" text-anchor="middle" font-size="20" font-weight="900" '
            f'fill="{theme["g1"]}" font-family="Microsoft YaHei, PingFang SC, sans-serif">{e(total_label)}</text>'
        )

        wf_svg = f"""<svg viewBox="0 0 {w_svg} {h_svg}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">
          <defs>
            <linearGradient id="wf_accent" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stop-color="{theme['a1']}"/>
              <stop offset="100%" stop-color="{theme['a2']}"/>
            </linearGradient>
            <linearGradient id="wf_main" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stop-color="{theme['g3']}"/>
              <stop offset="100%" stop-color="{theme['g2']}"/>
            </linearGradient>
            <linearGradient id="wf_total" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stop-color="{theme['g1']}"/>
              <stop offset="100%" stop-color="{theme['scrim_dark']}"/>
            </linearGradient>
          </defs>
          {"".join(grid_svg)}
          {"".join(connectors_svg)}
          {"".join(bars_svg)}
          {"".join(labels_svg)}
        </svg>"""

        rp = slide.get("right_panel", {})
        t_headers = rp.get("table_headers") or ["分项板块", "规模贡献", "占比", "核心定位"]
        th_html = "".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in t_headers[:4])
        tr_rows = []
        max_v = max(vals) if vals else 1.0
        for i, it in enumerate(items):
            v = vals[i]
            pct_v = (v / total_val) * 100.0 if total_val > 0 else 0.0
            bar_p = max(14.0, (v / max_v) * 100.0) if max_v > 0 else 20.0
            is_em = i == 0 or bool(it.get("highlight"))
            raw_tv = str(it.get("table_value") or "").strip()
            # 防止外部模型把占比误填到 table_value 导致第 2/3 列重复
            val_txt = f"{v:g}{unit}" if (not raw_tv or raw_tv.endswith("%")) else raw_tv
            tr_rows.append(f"""
            <tr data-pptx="table-row">
              <td class="wf-td-name" data-qa="leaf" data-pptx="text">{e(it.get('label', ''))}</td>
              <td class="wf-td-val {"em" if is_em else ""}" data-qa="leaf" data-pptx="text">{e(val_txt)}</td>
              <td><div class="wf-pct-cell"><div class="wf-pct-bar" data-pptx="roundrect"><div class="wf-pct-fill {"em" if is_em else ""}" style="width:{bar_p:.1f}%;" data-pptx="grad-roundrect"></div></div><span class="wf-td-pct" data-qa="leaf" data-pptx="text">{pct_v:.1f}%</span></div></td>
              <td class="wf-td-sub" data-qa="leaf" data-pptx="text">{e(it.get('sub', ''))}</td>
            </tr>""")

        hb = rp.get("hero_badge", {})
        hb_tags = "".join(
            f'<div class="wf-hb-tag" data-qa="leaf" data-pptx="roundrect-text">{e(t)}</div>'
            for t in hb.get("tags", [])[:4]
        )
        hero_box = f"""
        <div class="wf-hero-box" data-pptx="grad-roundrect">
          <div class="wf-hb-left">
            <div class="wf-hb-num" data-qa="leaf" data-pptx="text">{e(hb.get('badge', ''))}</div>
            <div class="wf-hb-kicker" data-qa="leaf" data-pptx="text">{e(hb.get('kicker', '主力引擎占比'))}</div>
          </div>
          <div class="wf-hb-right">
            <div class="wf-hb-title" data-qa="leaf" data-pptx="text">{e(hb.get('title', ''))}</div>
            {f'<div class="wf-hb-desc" data-qa="leaf" data-pptx="text">{e(hb["desc"])}</div>' if hb.get("desc") else ""}
            <div class="wf-hb-tags">{hb_tags}</div>
          </div>
        </div>"""

        unit_pill = chart.get("unit_label") or (f"单位：{unit}" if unit else "")
        unit_pill_html = f'<div class="panel-pill" style="font-size:17px;padding:5px 14px;" data-qa="leaf" data-pptx="roundrect-text">{e(unit_pill)}</div>' if unit_pill else ""
        rp_pill_html = f'<div class="panel-pill" style="font-size:17px;padding:5px 14px;" data-qa="leaf" data-pptx="roundrect-text">{e(rp["pill"])}</div>' if rp.get("pill") else ""
        return f"""
        <section class="wf-shell">
          {kpi_html}
          <div class="wf-main">
            <div class="wf-left" data-pptx="roundrect">
              <div class="panel-top" style="padding-bottom:10px;">
                <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:26px;" data-qa="leaf" data-pptx="text">{e(chart.get('title', '分项贡献瀑布拆解'))}</div></div>
                {unit_pill_html}
              </div>
              <div class="wf-chart-box" data-pptx="svg-gauge">{wf_svg}</div>
            </div>
            <div class="wf-right">
              <div class="wf-table-card" data-pptx="roundrect">
                <div class="panel-top" style="padding-bottom:8px;">
                  <div class="panel-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="panel-title" style="font-size:25px;" data-qa="leaf" data-pptx="text">{e(rp.get('title', '分项贡献结构台账'))}</div></div>
                  {rp_pill_html}
                </div>
                <table class="wf-tbl">
                  <thead><tr data-pptx="table-head">{th_html}</tr></thead>
                  <tbody>{"".join(tr_rows)}</tbody>
                </table>
              </div>
              {hero_box}
            </div>
          </div>
        </section>"""

    # ========== P10：outlook-matrix（顶左全景高铁图+渐变遮罩总研判 / 顶右四阶视野 / 底左 2×2 机遇 / 底右 4 级破题） ==========
    if layout == "outlook-matrix":
        d_icons = ["globe", "flag", "city", "trend"]
        items = slide["items"][:4]
        foot = slide["bottom_banner"]
        p10_scrim = [
            ("0%", theme["scrim_dark"], 0.96),
            ("46%", theme["scrim_mid"], 0.78),
            ("78%", theme["g1"], 0.24),
            ("100%", theme["g1"], 0.06),
        ]
        hpills = "".join(
            f'<div class="p10v-hp" data-qa="leaf" data-pptx="roundrect-text">{e(p)}</div>'
            for p in foot.get("pills", [])
        )
        top_left = f"""
        <div class="p10v-hero">
          {_photo_tag_or_bg(slide.get('hero_photo', ''), 'p10v-hero-img', '全景视界', theme)}
          <div class="p6v-scrim" data-pptx="svg-gauge">{_scrim_svg('sc_p10_hero', p10_scrim, x1='0%', y1='100%', x2='100%', y2='0%')}</div>
          <div class="p10v-hero-content geo-svg-overlay">
            <div class="p10v-hbadge" data-qa="leaf" data-pptx="roundrect-text">{e(foot.get('badge', ''))}</div>
            <div>
              <div class="p10v-hmain" data-qa="leaf" data-pptx="text">{e(foot.get('main', '总体研判'))}</div>
              <div class="p10v-hsub" data-qa="leaf" data-pptx="text">{e(foot.get('text', ''))}</div>
            </div>
            <div class="p10v-hpills">{hpills}</div>
          </div>
        </div>"""

        steps = "".join(f"""
            <div class="p10v-step s{i}" data-pptx="grad-roundrect">
              <div style="display:flex;align-items:center;gap:10px;">
                <span data-pptx="svg-icon" style="display:inline-flex;color:#FFE48A;flex-shrink:0;">{icon_svg(it.get('icon', d_icons[i]), 22)}</span>
                <div class="p10v-sdim" data-qa="leaf" data-pptx="text">{i+1:02d} · {e(it['dim'])}</div>
                <div class="p10v-skey" data-qa="leaf" data-pptx="text">{e(it['opp_tag'])}</div>
              </div>
              <div class="p10v-ssub" data-qa="leaf" data-pptx="text">{e(it['dim_sub'])}</div>
            </div>""" for i, it in enumerate(items))
        top_right = f"""
        <div class="p10v-ladder" data-pptx="roundrect">
          <div class="ed-sec-head" style="padding-bottom:6px;">
            <div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(slide.get('ladder_title', '四维战略视野逐层聚焦'))}</div></div>
            <div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(slide.get('ladder_note', ''))}</div>
          </div>
          <div class="p10v-steps">{steps}</div>
        </div>"""

        ocards = "".join(f"""
            <div class="p10v-ocard" data-pptx="roundrect">
              <div class="p10v-otag" data-qa="leaf" data-pptx="text">{i+1:02d} · {e(it['dim'])} · {e(it['opp_tag'])}</div>
              <div class="p10v-ot" data-qa="leaf" data-pptx="text">{e(it['opp_title'])}</div>
              <div class="p10v-od" data-qa="leaf" data-pptx="text">{e(it['opp_desc'])}</div>
              <div class="p10v-of" data-qa="leaf" data-pptx="text">▶ {e(it['opp_focus'])}</div>
            </div>""" for i, it in enumerate(items))

        crows = "".join(f"""
            <div class="p10v-crow" data-pptx="roundrect">
              <div class="p10v-ctop">
                <div class="p10v-ct" data-qa="leaf" data-pptx="text">{i+1:02d} · {e(it['chg_title'])}</div>
                <div class="p10v-cf" data-qa="leaf" data-pptx="roundrect-text">◆ {e(it['chg_focus'])}</div>
              </div>
              <div class="p10v-cd" data-qa="leaf" data-pptx="text">{e(it['chg_desc'])}</div>
            </div>""" for i, it in enumerate(items))

        return f"""
        <div class="ed-wrap">
          <section class="p10v-top">{top_left}{top_right}</section>
          <section class="p10v-bot">
            <div class="p10v-panel" data-pptx="roundrect">
              <div class="p10v-phead" data-pptx="grad-rect">
                <div class="p10v-pht" data-qa="leaf" data-pptx="text">{e(slide.get('opp_panel_title', '四大战略机遇与势能'))}</div>
                <div class="p10v-phn" data-qa="leaf" data-pptx="text">{e(slide.get('opp_panel_note', '顺势而为 · 抢抓窗口'))}</div>
              </div>
              <div class="p10v-pbody"><div class="p10v-opp-grid">{ocards}</div></div>
            </div>
            <div class="p10v-panel chg" data-pptx="roundrect">
              <div class="p10v-phead" data-pptx="grad-rect">
                <div class="p10v-pht" data-qa="leaf" data-pptx="text">{e(slide.get('chg_panel_title', '四大现实挑战与破题路径'))}</div>
                <div class="p10v-phn" data-qa="leaf" data-pptx="text">{e(slide.get('chg_panel_note', '底线思维 · 精准破局'))}</div>
              </div>
              <div class="p10v-pbody"><div class="p10v-chg-list">{crows}</div></div>
            </div>
          </section>
        </div>"""

    # ========== P11：blueprint-arch（深蓝脊+斜拼梯形+白底朱红数据动力带+实景渐变浮数三联卡） ==========
    if layout == "blueprint-arch":
        roof = slide["roof"]
        base = slide["base"]
        sp_kpis = ""
        if roof.get("spine_kpis"):
            sk_items = "".join(f"""
                <div class="p11v-sk" data-pptx="roundrect">
                  <div class="p11v-sk-v" data-qa="leaf" data-pptx="text">{e(k['v'])}</div>
                  <div class="p11v-sk-l" data-qa="leaf" data-pptx="text">{e(k['l'])}</div>
                </div>""" for k in roof["spine_kpis"][:2])
            sp_kpis = f'<div class="p11v-sp-kpis">{sk_items}</div>'
        sp_prog = ""
        if roof.get("spine_progress"):
            pr = roof["spine_progress"]
            sp_prog = f"""
            <div class="p11v-sp-prog" data-pptx="roundrect">
              <div style="display:flex;justify-content:space-between;align-items:baseline;">
                <span style="font-size:13.5px;font-weight:700;color:rgba(255,255,255,0.9);" data-qa="leaf" data-pptx="text">{e(pr['label'])}</span>
                <span style="font-size:16px;font-weight:800;color:#FFE48A;" data-qa="leaf" data-pptx="text">{e(pr['delta'])}</span>
              </div>
              <div style="height:10px;background:rgba(255,255,255,0.22);border-radius:999px;overflow:hidden;" data-pptx="roundrect">
                <div class="p11v-sp-fill" style="height:100%;width:{pr['pct']}%;background:linear-gradient(90deg,#FFE48A,#FFFFFF);border-radius:999px;" data-pptx="grad-roundrect"></div>
              </div>
            </div>"""

        spine = f"""
        <div class="p11v-spine" data-pptx="grad-roundrect">
          <div>
            <div class="p11v-sp-tag" data-qa="leaf" data-pptx="text">{e(roof['tag'])}</div>
            <div class="p11v-sp-hero" data-qa="leaf" data-pptx="text">{e(roof['hero'])}</div>
            <div class="p11v-sp-desc" data-qa="leaf" data-pptx="text">{e(roof['desc'])}</div>
          </div>
          {sp_kpis}
          {sp_prog}
          <div style="display:flex;flex-direction:column;gap:12px;">
            <div class="p11v-sp-box" data-pptx="roundrect">
              <div class="p11v-sb-t" data-qa="leaf" data-pptx="text">{e(roof.get('mid_tag', '核心主线'))}</div>
              <div class="p11v-sb-d" data-qa="leaf" data-pptx="text">{e(roof.get('mid_text', ''))}</div>
            </div>
            <div class="p11v-sp-box" data-pptx="roundrect">
              <div class="p11v-sb-t" data-qa="leaf" data-pptx="text">{e(base['left_tag'])}</div>
              <div class="p11v-sb-d" data-qa="leaf" data-pptx="text">{e(base['left_title'])}</div>
            </div>
            <div class="p11v-sp-box" data-pptx="roundrect">
              <div class="p11v-sb-t" data-qa="leaf" data-pptx="text">{e(base['right_badge'])}</div>
              <div class="p11v-sb-d" data-qa="leaf" data-pptx="text">{e(base['right_text'])}</div>
            </div>
          </div>
        </div>"""

        pos2_list = []
        for i, x in enumerate(slide.get("positions", [])[:2]):
            kpi_side = ""
            if x.get("kpi"):
                kpi_side = f"""
                <div class="p11v-pb-kpi">
                  <div class="p11v-pb-kv" data-qa="leaf" data-pptx="text">{e(x['kpi'])}</div>
                  <div class="p11v-pb-kl" data-qa="leaf" data-pptx="text">{e(x.get('kpi_lab', ''))}</div>
                </div>"""
            pos2_list.append(f"""
            <div class="p11v-pbox p{i}">
              <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{trapezoid_wing_svg(660, 128, f'tr_p11_{i}', theme['g1'] if i == 0 else theme['g2'], theme['g2'] if i == 0 else theme['main'], slant_right=(i == 0), cut=32)}</div>
              <div class="geo-svg-overlay" style="position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;">
                <div style="display:flex;align-items:center;gap:14px;min-width:0;">
                  <div class="p4e-hex-ico" style="width:52px;height:48px;flex-shrink:0;">
                    <div style="position:absolute;inset:0;" data-pptx="svg-gauge">{hexagon_svg(52, 48, f'hx_p11p_{i}', 'rgba(255,255,255,0.26)', 'rgba(255,255,255,0.12)', stroke='#FFE48A', stroke_w=1.6)}</div>
                    <span style="position:relative;z-index:2;display:inline-flex;color:#FFE48A;" data-pptx="svg-icon">{icon_svg(x.get('icon', 'city'), 22)}</span>
                  </div>
                  <div style="min-width:0;">
                    <div class="p11v-pb-t" data-qa="leaf" data-pptx="text">{e(x['title'])}</div>
                    <div class="p11v-pb-s" data-qa="leaf" data-pptx="text">{e(x['sub'])}</div>
                  </div>
                </div>
                {kpi_side}
              </div>
            </div>""")
        pos2 = "".join(pos2_list)

        drivers = slide.get("drivers", [])[:3]
        if drivers and drivers[0].get("val"):
            # 高反差亮色数据动力卡（白/浅绯底 + 朱红/深蓝大数 + 进度条 + 箭头连接）
            d_parts = []
            sf = helpers.get("safe_float", lambda v, d=0.0: float(v))
            for i, x in enumerate(drivers):
                em = "em" if x.get("red") else ""
                has_pct = x.get("pct") is not None
                pct_val = max(0.0, min(100.0, sf(x["pct"]))) if has_pct else None
                brow_html = ""
                if has_pct and pct_val is not None:
                    pct_lbl = x.get("pct_label") or f"{int(pct_val) if pct_val == int(pct_val) else pct_val}%"
                    brow_html = f"""
                  <div class="p11v-dc-brow">
                    <div class="p11v-dc-tr" data-pptx="roundrect"><div class="p11v-dc-fi" style="width:{pct_val}%;" data-pptx="grad-roundrect"></div></div>
                    <div class="p11v-dc-pct" data-qa="leaf" data-pptx="text">{e(pct_lbl)}</div>
                  </div>"""
                d_parts.append(f"""
                <div class="p11v-dcard {em}" data-pptx="roundrect">
                  <div class="p11v-dc-top">
                    <div class="p11v-dc-tag" data-qa="leaf" data-pptx="roundrect-text">{e(x.get('title', ''))}</div>
                    <div class="p11v-dc-val" data-qa="leaf" data-pptx="text">{e(x.get('val', ''))}</div>
                  </div>
                  {brow_html}
                  <div class="p11v-dc-s" data-qa="leaf" data-pptx="text">{e(x['desc'])}</div>
                </div>""")
                if i < 2:
                    d_parts.append('<div class="p11v-arr-wrap"><div class="p11v-arr" data-qa="leaf" data-pptx="roundrect-text">›</div></div>')
            drv_block = f'<div class="p11v-drv-row">{"".join(d_parts)}</div>'
        else:
            chev3 = "".join(f"""
                <div class="p11v-ch c{i}" data-pptx="{"pentagon" if i == 0 else "chevron"}">
                  <div class="p11v-ch-t" data-qa="leaf" data-pptx="text">{e(x['title'])}</div>
                  <div class="p11v-ch-s" data-qa="leaf" data-pptx="text">{e(x['desc'])}</div>
                </div>""" for i, x in enumerate(drivers))
            drv_block = f'<div class="p11v-chev3">{chev3}</div>'

        card_scrim = [
            ("0%", theme["scrim_mid"], 0.0),
            ("42%", theme["scrim_mid"], 0.08),
            ("76%", theme["scrim_mid"], 0.72),
            ("100%", theme["scrim_dark"], 0.94),
        ]
        cards3_list = []
        for idx, x in enumerate(slide.get("city_cards", [])[:3]):
            ov_html = ""
            if x.get("metric"):
                ov_html = f"""
                <div class="p6v-scrim" data-pptx="svg-gauge">{_scrim_svg(f'sc_p11c_{idx}', card_scrim)}</div>
                <div class="p11v-pc-ov geo-svg-overlay">
                  <div>
                    <div class="p11v-pc-mv" data-qa="leaf" data-pptx="text">{e(x['metric'])}</div>
                    <div class="p11v-pc-ml" data-qa="leaf" data-pptx="text">{e(x.get('metric_lab', ''))}</div>
                  </div>
                  <div class="p11v-pc-badge" data-qa="leaf" data-pptx="roundrect-text">{e(x.get('tag', ''))}</div>
                </div>"""
            cards3_list.append(f"""
            <div class="p11v-pic-card" data-pptx="roundrect">
              <div class="p11v-pc-pic">
                {_photo_tag_or_bg(x.get('photo', ''), 'p11v-pc-img', e(x.get('title', '')), theme)}
                {ov_html}
              </div>
              <div class="p11v-pc-body">
                <div class="p11v-pc-t" data-qa="leaf" data-pptx="text">{e(x['title'])}</div>
                <div class="p11v-pc-s" data-qa="leaf" data-pptx="text">{e(x['sub'])}</div>
              </div>
            </div>""")
        cards3 = "".join(cards3_list)

        return f"""
        <section class="p11v-shell">
          {spine}
          <div class="p11v-right">
            <div class="p11v-band" style="flex:0.84;" data-pptx="roundrect">
              <div class="ed-sec-head"><div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(slide.get('pos_title', '核心定位'))}</div></div><div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(slide.get('pos_note', ''))}</div></div>
              <div class="p11v-pos2">{pos2}</div>
            </div>
            <div class="p11v-band" style="flex:0.86;" data-pptx="roundrect">
              <div class="ed-sec-head"><div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(slide.get('drv_title', '核心抓手'))}</div></div><div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(slide.get('drv_note', ''))}</div></div>
              {drv_block}
            </div>
            <div class="p11v-band" style="flex:1.30;" data-pptx="roundrect">
              <div class="ed-sec-head"><div class="ed-sec-left"><div class="red-bar" data-pptx="rect"></div><div class="ed-sec-title" data-qa="leaf" data-pptx="text">{e(slide.get('card_title', '重点示范'))}</div></div><div class="ed-sec-note" data-qa="leaf" data-pptx="text">{e(slide.get('card_note', ''))}</div></div>
              <div class="p11v-cards3">{cards3}</div>
            </div>
          </div>
        </section>"""

    return None
