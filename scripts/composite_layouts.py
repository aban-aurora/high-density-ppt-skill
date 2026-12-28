# -*- coding: utf-8 -*-
"""高密度 PPT 单页多板块紧致混排引擎（v3.5 反空洞精修版）。

核心原则（直接对标两张标杆信息图的紧致饱满度）：
1. 拒绝“一页只放一个大异形图导致的死白荒漠”，每页由 3–4 个紧致咬合的异构板块组成；
2. 同一页不同板块必须混用不同视觉载体（大数字带 + Chevron 推进 + 红蓝实心标签 + 斑马纹表 + SVG 环形仪表 + 双蓝渐变块）；
3. 盒随字走、紧贴内容，字号饱满（常规 20–23px、核心数字 32–48px），消灭“框大字小、空空落落”。
"""
from __future__ import annotations

from typing import Any

COMPOSITE_CSS = """
/* ========== 通用紧致容器 ========== */
.mz-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
}
.mz-row {
  display: grid;
  gap: 16px;
  min-height: 0;
}
.mz-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  box-shadow: 0 5px 18px rgba(18, 95, 195, 0.06);
  min-height: 0;
}
.mz-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 8px;
  border-bottom: 1.5px solid var(--ice-deep);
  flex-shrink: 0;
}
.mz-title-wrap { display: flex; align-items: center; gap: 10px; }
.mz-title { font-size: 24px; font-weight: 800; color: var(--g1); line-height: 1.25; }

/* ========== P02：总体回顾（4 板块紧致混排） ========== */
.p2-top-kpis {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  flex-shrink: 0;
}
.p2-kpi {
  background: linear-gradient(118deg, #FFFFFF 0%, #FFFFFF 58%, var(--ice) 58.2%, #F3F8FF 100%);
  border: 1.5px solid var(--border);
  border-top: 5px solid var(--g1);
  border-radius: 14px;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  box-shadow: 0 4px 14px rgba(18, 95, 195, 0.06);
}
.p2-kpi.k1 { border-top-color: var(--g2); }
.p2-kpi.k2 { border-top-color: #1F82E2; }
.p2-kpi.k3 { border-top-color: var(--g4); }
.p2-kpi-val { font-size: 38px; font-weight: 800; color: var(--g1); line-height: 1.3; }
.p2-kpi-lab { font-size: 20px; font-weight: 800; color: var(--ink); }
.p2-kpi-sub { font-size: 16px; font-weight: 600; color: var(--muted); }

.chev4-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  flex-shrink: 0;
}
.chev4-box {
  padding: 14px 22px 14px 18px;
  color: var(--white);
  clip-path: polygon(0 0, calc(100% - 16px) 0, 100% 50%, calc(100% - 16px) 100%, 0 100%, 12px 50%);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 2px;
}
.chev4-box:first-child {
  clip-path: polygon(0 0, calc(100% - 16px) 0, 100% 50%, calc(100% - 16px) 100%, 0 100%);
  padding-left: 16px;
}
.chev4-box.c0 { background: linear-gradient(95deg, #09398C, #0F51B0); }
.chev4-box.c1 { background: linear-gradient(95deg, #1055B7, #166CD1); }
.chev4-box.c2 { background: linear-gradient(95deg, #176FD4, #2082E3); }
.chev4-box.c3 { background: linear-gradient(95deg, #2082E3, #2B92EB); }
.c4-t { font-size: 22px; font-weight: 800; color: var(--white); }
.c4-s { font-size: 15px; font-weight: 600; color: rgba(255,255,255,0.94); }

/* ========== P04：五方面特点（Bento 多板块紧致混排，蓝主红点） ========== */
.p4-hero-bar {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 14px 20px;
  display: grid;
  grid-template-columns: 420px repeat(3, 1fr);
  gap: 16px;
  align-items: stretch;
  flex-shrink: 0;
  box-shadow: 0 5px 16px rgba(18, 95, 195, 0.06);
}
.p4-hero-left {
  background: linear-gradient(115deg, #0A3E96 0%, #1464CB 62%, #2386E4 100%);
  border-radius: 12px;
  padding: 14px 20px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
.p4-hl-tag { font-size: 17px; font-weight: 700; color: #FFE07A; }
.p4-hl-title { font-size: 26px; font-weight: 800; color: var(--white); }
.p4-hl-sub { font-size: 17px; font-weight: 600; color: rgba(255,255,255,0.94); }

.p4-mini-kpi {
  background: linear-gradient(135deg, #FFFFFF 0%, var(--ice) 100%);
  border: 1.5px solid var(--border);
  border-left: 5px solid var(--g2);
  border-radius: 12px;
  padding: 12px 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.p4-mk-lab { font-size: 21px; font-weight: 800; color: var(--ink); }
.p4-mk-sub { font-size: 16px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.p4-mk-val { font-size: 40px; font-weight: 800; color: var(--a2); white-space: nowrap; line-height: 1.3; }
.p4-mk-val.blue { color: var(--g1); }

.p4-dual-stat {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}
.p4-grad-tile {
  border-radius: 12px;
  padding: 16px 20px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.p4-grad-tile.b0 { background: linear-gradient(120deg, #0B45A0, #166CD1); }
.p4-grad-tile.b1 { background: linear-gradient(120deg, #1979D9, #3BA4F5); }
.p4-gt-val { font-size: 36px; font-weight: 800; color: var(--white); line-height: 1.3; }
.p4-gt-lab { font-size: 18px; font-weight: 600; color: rgba(255,255,255,0.92); }

.p4-ind-split {
  display: grid;
  grid-template-columns: 270px 1fr;
  gap: 16px;
  flex: 1;
  align-items: stretch;
}
.p4-big-blue {
  background: linear-gradient(145deg, #0A3E96 0%, #1567CE 58%, #258AE8 100%);
  border-radius: 12px;
  padding: 18px 20px;
  color: var(--white);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.p4-br-val { font-size: 40px; font-weight: 800; color: #FFE07A; line-height: 1.38; }
.p4-br-lab { font-size: 18px; font-weight: 700; color: rgba(255,255,255,0.95); line-height: 1.35; }

.p4-honor-row {
  display: flex;
  align-items: center;
  gap: 14px;
  background: var(--tint);
  border: 1.5px solid var(--border);
  border-radius: 10px;
  padding: 11px 16px;
  flex: 1;
}
.p4-honor-badge {
  padding: 7px 14px;
  border-radius: 8px;
  color: var(--white);
  font-size: 18px;
  font-weight: 800;
  white-space: nowrap;
  flex-shrink: 0;
}
.p4-honor-badge.red { background: linear-gradient(95deg, var(--red-start), var(--red-end)); }
.p4-honor-badge.blue { background: linear-gradient(95deg, var(--g1), var(--g2)); }
.p4-honor-badge.sky { background: linear-gradient(95deg, var(--g2), var(--g3)); }
.p4-honor-txt { font-size: 20px; font-weight: 800; color: var(--ink); line-height: 1.3; }

/* ========== P12：预期目标（左进度纵列 + 右上环表进度混排 + 右下斑马表） ========== */
.p12-left {
  background: linear-gradient(165deg, var(--g1) 0%, var(--deep) 52%, var(--head) 100%);
  border-radius: 16px;
  padding: 22px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  color: var(--white);
  box-shadow: 0 10px 24px rgba(12, 70, 162, 0.24);
}
.p12-lk-card {
  background: rgba(255,255,255,0.14);
  border: 1.5px solid rgba(255,255,255,0.28);
  border-left: 6px solid #FFE07A;
  border-radius: 14px;
  padding: 16px 20px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.p12-lk-val { font-size: 50px; font-weight: 800; color: var(--white); line-height: 1.38; letter-spacing: -0.5px; }
.p12-lk-lab { font-size: 19px; font-weight: 800; color: #FFE07A; }
.p12-lk-sub { font-size: 15px; font-weight: 500; color: rgba(255,255,255,0.90); line-height: 1.35; }
.p12-mini-track { height: 10px; background: rgba(255,255,255,0.22); border-radius: 999px; overflow: hidden; margin-top: 4px; }
.p12-mini-fill { height: 100%; background: #FFE07A; border-radius: 999px; }

.p12-inno-grid {
  display: grid;
  grid-template-columns: 390px 1fr;
  gap: 16px;
  flex: 1;
  align-items: stretch;
  min-height: 0;
}
.p12-gauges-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  min-height: 0;
}
.p12-bars-3 {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  min-height: 0;
}
.p12-bar-card {
  flex: 1;
  background: var(--tint);
  border: 1.5px solid var(--border);
  border-left: 6px solid var(--g2);
  border-radius: 10px;
  padding: 7px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}
.p12-bar-card.red { border-left-color: var(--red-start); }
.p12-bc-k { font-size: 20px; font-weight: 800; color: var(--ink); line-height: 1.25; }
.p12-bc-sub { font-size: 15.5px; font-weight: 600; color: var(--muted); margin-top: 2px; line-height: 1.25; }
.p12-bc-v { font-size: 27px; font-weight: 800; color: var(--a2); white-space: nowrap; }
.p12-bc-v.blue { color: var(--g1); }
"""


def render_composite_layout(layout: str, slide: dict[str, Any], theme: dict[str, str], helpers: dict[str, Any]) -> str | None:
    e = helpers["e"]
    ring_gauge_svg = helpers["ring_gauge_svg"]

    # P02：总体回顾 · 4 板块紧致混排
    if layout == "review-composite":
        top_kpis = "".join(f"""
            <div class="p2-kpi k{i}" data-pptx="roundrect">
              <div class="p2-kpi-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
              <div class="p2-kpi-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
              <div class="p2-kpi-sub" data-qa="leaf" data-pptx="text">{e(k['sub'])}</div>
            </div>""" for i, k in enumerate(slide.get("top_kpis", [])[:4]))

        left = slide.get("left_panel", {})
        chevs = "".join(f"""
            <div class="chev4-box c{i}" data-pptx="{"pentagon" if i == 0 else "chevron"}">
              <div class="c4-t" data-qa="leaf" data-pptx="text">{e(c['title'])}</div>
              <div class="c4-s" data-qa="leaf" data-pptx="text">{e(c['sub'])}</div>
            </div>""" for i, c in enumerate(left.get("chevrons", [])[:4]))
        lrows = "".join(f"""
            <div class="solid-tag-row" style="padding:12px 16px;" data-pptx="roundrect">
              <div class="solid-tag-pill blue" style="width:184px;padding:10px 14px;{"background:linear-gradient(135deg,var(--head),var(--main));" if idx == 1 else ""}" data-pptx="grad-roundrect">
                <div class="stp-code" data-qa="leaf" data-pptx="text">{e(r['code'])}</div>
                <div class="stp-title" style="font-size:22px;" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
              </div>
              <div class="stp-body" style="gap:4px;">
                <div class="stp-desc" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(r['desc'])}</div>
                <div class="stp-metric" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(r['metric'])}</div>
              </div>
            </div>""" for idx, r in enumerate(left.get("rows", [])))
        left_html = f"""
        <div class="mz-card" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(left['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(left.get('pill', ''))}</div>
          </div>
          <div class="chev4-row">{chevs}</div>
          <div style="flex:1;display:flex;flex-direction:column;gap:12px;">{lrows}</div>
        </div>"""

        right = slide.get("right_panel", {})
        tr_r = "".join(f"""
            <tr data-pptx="table-row">
              <td class="td-name" style="font-size:21px;" data-qa="leaf" data-pptx="text">{e(r['level'])}</td>
              <td class="td-val" style="font-size:28px;" data-qa="leaf" data-pptx="text">{e(r['val'])}</td>
              <td class="td-note" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(r['note'])}</td>
            </tr>""" for r in right.get("rows", []))
        dbar = "".join(
            f'<div class="dual-grad-cell"><div class="dual-grad-val" style="font-size:28px;" data-qa="leaf" data-pptx="text">{e(c["value"])}</div><div class="dual-grad-lab" data-qa="leaf" data-pptx="text">{e(c["label"])}</div></div>'
            for c in right.get("dual_bar", [])[:2]
        )
        right_html = f"""
        <div class="mz-card" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(right['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(right.get('pill', ''))}</div>
          </div>
          <table class="clean-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (right.get("table_headers") or ["维度层级", "核心成果", "推进价值"])[:3])}</tr></thead>
            <tbody>{tr_r}</tbody>
          </table>
          <div class="dual-grad-bar" data-pptx="grad-roundrect">{dbar}</div>
        </div>"""

        b = slide.get("bottom_banner", {})
        return f"""
        <div class="mz-wrap">
          <section class="p2-top-kpis">{top_kpis}</section>
          <section class="mz-row" style="grid-template-columns:1.05fr 0.95fr;flex:1;">{left_html}{right_html}</section>
          <section class="bottom-strip" data-pptx="roundrect">
            <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '总体成效'))}</div>
            <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
          </section>
        </div>"""

    # P04：五方面特点 · Bento 4 板块异构紧致混排（彻底消除左上死白！）
    if layout == "highlights-bento":
        h1 = slide.get("feat1", {})
        h1_kpis = "".join(f"""
            <div class="p4-mini-kpi" data-pptx="roundrect">
              <div><div class="p4-mk-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div><div class="p4-mk-sub" data-qa="leaf" data-pptx="text">{e(k['sub'])}</div></div>
              <div class="p4-mk-val {"" if k.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
            </div>""" for k in h1.get("kpis", [])[:3])
        top_html = f"""
        <section class="p4-hero-bar" data-pptx="roundrect">
          <div class="p4-hero-left" data-pptx="grad-roundrect">
            <div class="p4-hl-tag" data-qa="leaf" data-pptx="text">{e(h1['num'])}</div>
            <div class="p4-hl-title" data-qa="leaf" data-pptx="text">{e(h1['title'])}</div>
            <div class="p4-hl-sub" data-qa="leaf" data-pptx="text">{e(h1['sub'])}</div>
          </div>
          {h1_kpis}
        </section>"""

        f2 = slide.get("feat2", {})
        f2_tiles = "".join(
            f'<div class="p4-grad-tile b{i}" data-pptx="grad-roundrect"><div class="p4-gt-val" data-qa="leaf" data-pptx="text">{e(x["value"])}</div><div class="p4-gt-lab" data-qa="leaf" data-pptx="text">{e(x["label"])}</div></div>'
            for i, x in enumerate(f2.get("stats", [])[:2])
        )
        f2_card = f"""
        <div class="mz-card" style="flex:0.92;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(f2['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(f2['num'])}</div>
          </div>
          <div class="p4-dual-stat">{f2_tiles}</div>
          <div class="bottom-strip" style="padding:10px 16px;" data-pptx="roundrect">
            <div class="bottom-strip-badge" style="font-size:17px;" data-qa="leaf" data-pptx="roundrect-text">{e(f2['highlight_badge'])}</div>
            <div class="bottom-strip-text" style="font-size:19px;" data-qa="leaf" data-pptx="text">{e(f2['highlight_text'])}</div>
          </div>
        </div>"""

        f3 = slide.get("feat3", {})
        f3_rows = "".join(
            f'<div class="col-row" style="padding:12px 18px;" data-pptx="roundrect"><div class="col-row-k" style="font-size:20px;" data-qa="leaf" data-pptx="text">{e(x["label"])}</div><div class="col-row-v {"" if x.get("red") else "blue"}" style="font-size:26px;" data-qa="leaf" data-pptx="text">{e(x["value"])}</div></div>'
            for x in f3.get("rows", [])
        )
        f3_card = f"""
        <div class="mz-card" style="flex:1.08;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(f3['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(f3['num'])}</div>
          </div>
          <div class="p4-ind-split">
            <div class="p4-big-blue" data-pptx="grad-roundrect">
              <div class="p4-br-val" data-qa="leaf" data-pptx="text">{e(f3['hero_val'])}</div>
              <div class="p4-br-lab" data-qa="leaf" data-pptx="text">{e(f3['hero_lab'])}</div>
            </div>
            <div style="display:flex;flex-direction:column;justify-content:space-between;gap:10px;">{f3_rows}</div>
          </div>
        </div>"""

        f4 = slide.get("feat4", {})
        f4_rows = "".join(f"""
            <div class="p4-honor-row" data-pptx="roundrect">
              <div class="p4-honor-badge {"red" if (r.get("highlight") or r.get("red")) else ("blue" if i == 1 else "sky")}" data-qa="leaf" data-pptx="roundrect-text">{e(r['badge'])}</div>
              <div class="p4-honor-txt" data-qa="leaf" data-pptx="text">{e(r['title'])}</div>
            </div>""" for i, r in enumerate(f4.get("items", [])[:3]))
        f4_card = f"""
        <div class="mz-card" style="flex:1.05;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(f4['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(f4['num'])}</div>
          </div>
          <div style="flex:1;display:flex;flex-direction:column;gap:10px;">{f4_rows}</div>
        </div>"""

        f5 = slide.get("feat5", {})
        g = f5.get("gauge", {})
        f5_tiles = "".join(
            f'<div class="col-row" style="flex:1;padding:12px 18px;" data-pptx="roundrect"><div class="col-row-k" style="font-size:21px;" data-qa="leaf" data-pptx="text">{e(x["label"])}</div><div class="col-row-v" style="font-size:28px;" data-qa="leaf" data-pptx="text">{e(x["value"])}</div></div>'
            for x in f5.get("items", [])
        )
        f5_card = f"""
        <div class="mz-card" style="flex:0.95;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(f5['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(f5['num'])}</div>
          </div>
          <div style="flex:1;display:flex;gap:16px;align-items:stretch;">
            <div style="flex:1;display:flex;flex-direction:column;gap:12px;">{f5_tiles}</div>
            <div class="gauge-card" style="width:205px;justify-content:center;" data-pptx="roundrect">
              <div class="ring-wrap" data-pptx="svg-gauge">
                {ring_gauge_svg(g.get('pct', 84), 'rg_p4f5', theme['red_start'], theme['red_end'])}
                <div class="ring-center"><div class="ring-num red" style="font-size:18.5px;line-height:1.25;" data-qa="leaf" data-pptx="text">{e(g['value'])}</div><div class="ring-unit" data-qa="leaf" data-pptx="text">{e(g.get('unit', ''))}</div></div>
              </div>
              <div class="gauge-title" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
            </div>
          </div>
        </div>"""

        return f"""
        <div class="mz-wrap">
          {top_html}
          <section class="mz-row" style="grid-template-columns:1.05fr 0.95fr;flex:1;">
            <div style="display:flex;flex-direction:column;gap:14px;min-height:0;">{f2_card}{f3_card}</div>
            <div style="display:flex;flex-direction:column;gap:14px;min-height:0;">{f4_card}{f5_card}</div>
          </section>
        </div>"""

    # P12：2027 预期目标（左深蓝带进度纵列 + 右上环表+进度卡混排 + 右下斑马纹紧致表）
    if layout == "targets-composite":
        lk = []
        for k in slide.get("left_kpis", [])[:3]:
            bar_html = f'<div class="p12-mini-track" data-pptx="roundrect"><div class="p12-mini-fill" style="width:{k["pct"]}%;" data-pptx="roundrect"></div></div>' if k.get("pct") else ""
            lk.append(f"""
            <div class="p12-lk-card" data-pptx="roundrect">
              <div class="p12-lk-lab" data-qa="leaf" data-pptx="text">{e(k['label'])}</div>
              <div class="p12-lk-val" data-qa="leaf" data-pptx="text">{e(k['value'])}</div>
              <div class="p12-lk-sub" data-qa="leaf" data-pptx="text">{e(k['sub'])}</div>
              {bar_html}
            </div>""")
        left_col = f"""
        <div class="p12-left" data-pptx="grad-roundrect">
          <div class="lmg-l-head" data-qa="leaf" data-pptx="text">{e(slide.get('left_title', '三大综合发展目标'))}</div>
          {"".join(lk)}
        </div>"""

        rt = slide.get("right_top", {})
        g_cards = []
        for idx, g in enumerate(rt.get("gauges", [])[:2]):
            c1, c2 = (theme["red_start"], theme["red_end"]) if idx == 0 else (theme["g1"], theme["g3"])
            g_cards.append(f"""
            <div class="gauge-card" style="justify-content:center;" data-pptx="roundrect">
              <div class="ring-wrap" data-pptx="svg-gauge">
                {ring_gauge_svg(g.get('pct', 75), f'rg_p12_{idx}', c1, c2)}
                <div class="ring-center"><div class="ring-num {"red" if idx==0 else ""}" data-qa="leaf" data-pptx="text">{e(g['value'])}</div></div>
              </div>
              <div class="gauge-title" data-qa="leaf" data-pptx="text">{e(g['name'])}</div>
              <div class="gauge-sub" data-qa="leaf" data-pptx="text">{e(g['sub'])}</div>
            </div>""")
        b_cards = "".join(f"""
            <div class="p12-bar-card {"red" if x.get("red") else ""}" data-pptx="roundrect">
              <div><div class="p12-bc-k" data-qa="leaf" data-pptx="text">{e(x['name'])}</div><div class="p12-bc-sub" data-qa="leaf" data-pptx="text">{e(x['sub'])}</div></div>
              <div class="p12-bc-v {"" if x.get("red") else "blue"}" data-qa="leaf" data-pptx="text">{e(x['value'])}</div>
            </div>""" for x in rt.get("bars", [])[:3])
        rt_html = f"""
        <div class="mz-card" style="flex:0.96;padding:12px 20px;gap:10px;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(rt['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(rt.get('pill', ''))}</div>
          </div>
          <div class="p12-inno-grid">
            <div class="p12-gauges-2">{"".join(g_cards)}</div>
            <div class="p12-bars-3">{b_cards}</div>
          </div>
        </div>"""

        rb = slide.get("right_bottom", {})
        rb_tr = "".join(f"""
            <tr data-pptx="table-row">
              <td class="td-name" style="font-size:20px;padding:5px 14px;" data-qa="leaf" data-pptx="text">{e(r['name'])}</td>
              <td class="td-val" style="font-size:24px;padding:5px 14px;" data-qa="leaf" data-pptx="text">{e(r['value'])}</td>
              <td class="td-note" style="font-size:18px;padding:5px 14px;" data-qa="leaf" data-pptx="text">{e(r['note'])}</td>
            </tr>""" for r in rb.get("rows", []))
        rb_html = f"""
        <div class="mz-card" style="flex:1.04;padding:12px 20px;gap:10px;" data-pptx="roundrect">
          <div class="mz-head">
            <div class="mz-title-wrap"><div class="red-bar" data-pptx="rect"></div><div class="mz-title" data-qa="leaf" data-pptx="text">{e(rb['title'])}</div></div>
            <div class="panel-pill" data-qa="leaf" data-pptx="roundrect-text">{e(rb.get('pill', ''))}</div>
          </div>
          <table class="clean-table">
            <thead><tr data-pptx="table-head">{"".join(f'<th style="padding:6px 14px;font-size:19px;" data-qa="leaf" data-pptx="text">{e(h)}</th>' for h in (rb.get("table_headers") or ["核心指标", "预期目标", "保障导向"])[:3])}</tr></thead>
            <tbody>{rb_tr}</tbody>
          </table>
        </div>"""

        b = slide.get("bottom_banner", {})
        return f"""
        <section class="lmg-shell" style="grid-template-columns:430px 1fr;">
          {left_col}
          <div style="display:flex;flex-direction:column;gap:14px;min-height:0;">
            {rt_html}
            {rb_html}
            <section class="bottom-strip" data-pptx="roundrect">
              <div class="bottom-strip-badge" data-qa="leaf" data-pptx="roundrect-text">{e(b.get('label', '口径说明'))}</div>
              <div class="bottom-strip-text" data-qa="leaf" data-pptx="text">{e(b.get('text', ''))}</div>
            </section>
          </div>
        </section>"""

    return None
