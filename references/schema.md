# `deck-spec.json` 完整字段契约（v2.0 · 代码实测对齐版）

> 本文档与 `scripts/html_builder.py`、`scripts/themes.py` 100% 同步。写完 JSON 后请先运行 `python scripts/validate_spec.py --spec <deck-spec.json>` 做渲染前自检。

---

## 1. 顶层结构与通用页级字段

```json
{
  "meta": {
    "title": "汇报总标题（可选）",
    "theme": "sky_gov_red",
    "style": "gov",
    "theme_overrides": { "g1": "#0B46A2" },
    "font": "Microsoft YaHei",
    "total_pages": 7,
    "source": ""
  },
  "slides": [
    {
      "page_no": 1,
      "slug": "cover",
      "layout": "cover",
      "title": "页主标题（必填）",
      "header_sub": "顶栏右侧副标题（可选，优先级高于 section_tag）",
      "section_tag": "顶栏右侧短标签（可选）",
      "lead": "导语横条（可选，支持 **关键词** 高亮；留空不显示）",
      "source": ""
    }
  ]
}
```

- **双模式版面风格（`meta.style`）**：
  - `"gov"`（默认）：政务/国企/正式大会风，带深色梯度页眉与高密度结构框；
  - `"editorial"`：咨询/杂志/商业复盘风，暖白纸张底 `#FAF9F6` + 极简无框 Action-Title 页眉细线 + 左置竖线导语，彻底告别重型页眉与政务感。
- **图片路径**：`photo` / `photo_path` / `hero_photo` / `src` 均支持**相对路径**（自动按 `deck-spec.json` 所在目录解析），导出 `.pptx` 时支持 PNG/JPG/WebP（WebP 自动无损转 PNG 嵌入）。
- **页脚来源**：`meta.source` 或单页 `slide.source` 留空（`""`）时不渲染左下角来源文字，仅保留右下角页码。

---

## 2. 内置 12 套同色系梯度配色（`meta.theme`）

| `theme` Key | 配色风格 | 适用汇报场景 |
| :--- | :--- | :--- |
| `sky_gov_red` | 政务亮蓝梯度 · 朱红点睛 | 综合工作汇报、发展计划、产业规划（默认） |
| `sage_terracotta` | 莫兰迪鼠尾草绿 · 陶土暖棕 | ESG/双碳汇报、消费品牌、清新现代总结 |
| `crimson_gold` | 党建绛红梯度 · 鎏金点睛 | 党建总结、年度表彰、正式工作大会 |
| `obsidian_gold` | 深空石墨黑金 · 奢华极简 | 资本路演、旗舰产品发布、高管汇报 |
| `teal_coral` | 青碧现代梯度 · 珊瑚红点睛 | 文旅融合、现代服务业、城市更新、商业复盘 |
| `emerald_amber` | 生态翠绿梯度 · 暖金点睛 | 生态环保、绿色低碳、现代农业专题 |
| `navy_gold` | 藏青商务梯度 · 鎏金朱红 | 经营分析、国企改革、投融资与述职 |
| `indigo_cyan` | 靛紫科技梯度 · 电光青点睛 | 数字政务、人工智能、科创高地与智能制造 |
| `cobalt_orange` | 克莱因电蓝 · 活力橙 | AI 大模型、互联网增长、先锋产品演示 |
| `plum_rose` | 暮光梅紫梯度 · 玫红点睛 | 品牌洞察、创意消费、美学设计汇报 |
| `slate_terracotta` | 灰蓝钢青梯度 · 赭红点睛 | 调研分析、问题剖析、克制稳重型专报 |
| `ochre_cinnabar` | 赭石文博梯度 · 朱砂点睛 | 文化遗产、历史人文、专题展陈汇报 |

> 可用命令 `python scripts/render_deck.py --list-themes` 查看最新列表。

---

## 3. 内置 18 个矢量图标枚举（`icon` 字段）

`chart` | `trend` | `city` | `patent` | `heart` | `user` | `leaf` | `flag` | `gear` | `shield` | `coin` | `layers` | `spark` | `check` | `globe` | `factory` | `award` | `train`

（未填或传错时自动回退为 `chart`。）

---

## 4. 主力通用骨架精确契约（23 套内置 `--template` 模板，覆盖全部汇报场景）

> 原则：**相邻两页禁止使用同一 `layout`**；按每页内容逻辑灵活混搭，不强加无意义图表。对任意主力骨架均可运行 `python scripts/validate_spec.py --template <骨架名>` 领取 100% 合法 JSON 壳子。

### 4.1 封面与收口

1. **`cover`（极简实景大片 / 对开杂志海报封面）**
   - **极简实景模式（传入 `photo` 即启用）**：
     `title`（支持 `**关键词**` 金色高亮）、`photo`（无文字主题摄影图路径）、`subtitle?`、`align?`（`"left"` | `"center"`）
   - **无图对开海报模式（不传 `photo`）**：左侧 60% 暖纸巨幅 2 行排版 + 右侧 40% 满版深色 Data-as-Art 垂直指标海报（零套娃方框、零圆环装饰）：
     `title`（支持 `**关键词**`）、`eyebrow?`、`subtitle?`、`meta?`、`kpis?: [{value, label}]`（建议 3–4 项）

2. **`ending`（收口封底）**
   - `title`、`subtitle?`、`desc?`、`pills?: [str]`（3–4 个关键词）、`meta?`

### 4.2 数据总览与结构拆解（无图也可出大片）

3. **`dashboard-split`（总览仪表盘：圆标 KPI + 斑马纹表 + SVG 环表 + 推进箭头）**
   - `kpis?: [{value, label, unit?, icon?}]`（3–4 项）
   - `left_panel`: `{title, pill?, table_headers?: [str,str,str], table_rows: [{name, value, note?}], check_note?, dual_grad_bar?: [{value, label}]}`
   - `right_panel`: `{title, pill?, gauges?: [{value, name, pct?, unit?, sub?, red?}], chevrons?: {title, items: [{title, sub?}]}, hero_badge?: {badge, title, tags?: [str]}}`

4. **`projects-dashboard`（项目/业绩排行：通栏大数带 + 水平梯度条形图 + 异构右栏）**
   - `kpis?: [{value, label, unit?, red?}]`（4–6 项）
   - `left_chart`: `{title, unit_label, unit?, series: [{label, value: number, display?}]}`（5–7 项）
   - `right_panel`: `{title, pill?, top_chevrons?: {title, items: [{title, sub}]}, other_tiles?: {title, items: [{value, name}]}, hero_badge?: {badge, title, tags?: [str]}}`
   - `bottom_banner?: {label, text}`

5. **`strategic-house`（三层战略架构：顶三引擎箭头 + 中左右双翼 + 底三柱托盘）**
   - `top_engines`: `{title, pill?, items: [{num, title, desc, metric}]}`（最多 3 项）
   - `mid_left`: `{title, pill?, rows: [{num, title, desc, metric, red?}]}`（建议 2 行）
   - `mid_right`: `{title, pill?, kpis: [{value, label, red?}], desc?, tags?: [str]}`（最多 2 个 KPI）
   - `base_pillars`: `[{num, title, tag, desc, metric}]`（最多 3 项）

6. **`funnel-split`（转化递进：顶部大数带 + 左四层倒梯形漏斗 + 右举措与增速柱图）**
   - `kpis?: [{value, label, unit?, red?}]`
   - `left_funnel`: `{title, pill?, tiers: [{main, sub}], left_items?: [{icon?, label, val}], right_items?: [{icon?, label, val}]}`（4 层）
   - `right_panel`: `{title, pill?, rows?: [{title, desc, metric}], chart_title?, series?: [{label, value: number}]}`

7. **`invest-dataviz`（资源投入与绩效：三联顶带 + 100% 堆叠条 + 圆环 Donut + 绩效表）**
   - `top3`: `[{value, label, sub, icon?, gold?}]`（3 项）
   - `vbar_chart`: `{title, note?, unit?, series: [{label, value: number, display?}]}`（3–4 项）
   - `donut_chart`: `{title, note?, center_val, center_lab, segments: [{label, value: number, display}]}`（3 项）
   - `right_table`: `{title, note?, table_headers?: [str,str,str], rows: [{area, kpi, detail, icon?}], callouts: [{val, title, sub, red?}], progress: {label, display, pct: number}}`

8. **`targets-dataviz`（目标对比拆解：左深色进度脊 + 右上双环/双轨基期对比条 + 右下无框表）**
   - `left_title`: str
   - `left_kpis`: `[{label, value, sub, icon?, pct?}]`（3 项）
   - `right_top`: `{title, note?, gauges: [{value, name, sub, pct?}], bars: [{name, value, base_pct?, tgt_pct?, base_label?, sub?, delta?, icon?, red?}]}`
   - `right_bottom`: `{title, note?, table_headers?: [str,str,str], rows: [{name, value, note, icon?}]}`
   - `bottom_banner?: {label?, text}`

9. **`problems-matrix`（六形态高密诊断大屏：五维雷达 + 双警戒环 + 粗轨能量差距条 + 双层破局带 + 三联顶帽卡 + 底部深色定调条）**
   - `radar_title?`、`radar_note?`、`radar_ratios?: [5 个 0~1 小数]`、`radar_labels?: [5 个短标签]`（未传时自动从 `gap_bars` 派生）
   - `gap_title?`、`gap_note?`、`gap_bars: [{k, v, pct: number, red?}]`（4–5 项）
   - `featured_diag: [{num, title, key, desc, action}]`（前 2 项核心堵点）
   - `pillar_diag: [{num, title, stat, desc, action?, red?}]`（后 3 项细部短板）
   - `takeaway?: {badge?, text, tag?}`（底部深色攻坚定调条）

10. **`waterfall-split`（垂直瀑布贡献桥看板：顶 KPI 丝带 + 左阶梯瀑布桥 + 右斑马微条台账 + 深色核心引擎块）**
    - `kpis?: [{value, unit?, label, red?}]`（4 项；兼容 `top4` 格式）
    - `waterfall`: `{title, unit_label?, unit?, total_label?, total_value?, total_display?, items: [{label, value: number, sub?, display?, table_value?, highlight?}]}`（4–6 项）
    - `right_panel`: `{title, pill?, table_headers?: [str,str,str,str], hero_badge: {badge, kicker?, title, desc?, tags?: [str]}}`

11. **`ascending-stairs`（五级上升阶梯：适合里程碑/五大亮点/能力跃升，无图大片）**
    - `steps`: `[{num, title, hero, desc, sub?, tags?: [str], red?}]`（**固定 5 项**）

12. **`arrow-notched-rows`（尖头缺口诊断条：左彩头 + 右多指标对比行）**
    - `rows`: `[{num, title, sub, metrics: [{value, label, warn?}]}]`（3–5 行）

13. **`signpost-compare`（中轴双向路标：左右交替对比举措/阶段）**
    - `items`: `[{title, sign_text, note_title, note_text, tags?: [str]}]`（4 项）
    - `bottom_banner?: {label?, text}`

14. **`radial-monolith` / `multi-chart-wall` / `quadrant-focus` / `center-pyramid` / `outlook-matrix` / `highlights-infographic` / `three-col-photo`**
    - 均已内置于 `validate_spec.py --template <骨架名>`（共 23 套），直接领标准壳子填空即可，确保字段 100% 零笔误。

### 4.3 高质感实景摄影 + 渐变遮罩骨架（有实拍/配图时首选）

13. **`culture-city-gallery`（上排三幅等比横幅实景叠渐变遮罩浮双核大数 + 下排三列细目卡）**
    - `columns`（3 列）: `[{num, title, tag, photo_path, photo_label, hero_kpis: [{v, k, gold?}], details: [{k, sub, v, red?}], foot_badge, foot_text}]`

14. **`livelihood-triad`（左 37% 通高实景大图渐变遮罩浮数 + 右 63% 三域异构仪表带）**
    - `hero_photo`: `{photo_path, badge, main_num, main_sub, rows: [{tag, desc, val}]}`
    - `safety`（右上进度条域）: `{num, title, note, fund_bars: [{k, v, pct, sub}], callout: {v, k, sub}}`
    - `ecology`（右中双圆环域）: `{num, title, note, gauges: [{pct, val, label, sub}], stats: [{v, k, sub, red?}]}`
    - `livelihood`（右下深色卡域）: `{num, title, note, highlight: {badge, v, k, sub}, stats: [{v, k, sub, red?}]}`

15. **`blueprint-arch`（左全高深色统揽脊 + 右斜拼双梯形定位 + 三动力进度卡 + 三联实景名片）**
    - `roof`: `{tag, hero, desc, mid_tag?, mid_text?, spine_kpis?: [{v, l}], spine_progress?: {label, delta, pct}}`
    - `base`: `{left_tag, left_title, right_badge, right_text}`
    - `pos_title`, `pos_note?`, `positions`: `[{title, sub, icon?, kpi?, kpi_lab?}]`（2 项）
    - `drv_title`, `drv_note?`, `drivers`: `[{title, val?, pct?, pct_label?, desc, red?}]`（3 项；含 `val` 时渲染亮色进度卡，不含 `val` 时渲染推进箭头）
    - `card_title`, `card_note?`, `city_cards`: `[{photo, title, sub, metric?, metric_lab?, tag?}]`（3 项）

16. **`three-col-photo`（三列实景图文卡：自带无图优雅占位降级）**
    - `columns`（3 列）: `[{title, tag?, icon?, rows: [{k, v, red?}], photo_path?, photo_placeholder?, photo_caption?}]`
    - `bottom_banner?: {label, text}`

17. **`highlights-infographic`（五大核心亮点异构混排：增速柱图 + 四象限图标/六边形/半圆仪，零配图王牌页）**
    - `feat1`: `{num, title, sub, chart_title, chart_note?, bars: [{label, value, num, sub, red?}]}`（3 条）
    - `feat2`: `{num, title, note?, stats: [{icon?, value, label}], highlight_badge, highlight_text}`
    - `feat3`: `{num, title, note?, hero_val, hero_lab, rows: [{icon?, label, value, red?}]}`
    - `feat4`: `{num, title, note?, items: [{badge, title, highlight?}]}`
    - `feat5`: `{num, title, note?, items: [{icon?, label, value, sub?}], gauge: {name, value, unit?, pct}}`

> 窄槽位防折行小贴士：`funnel-split` 的 `right_panel.rows[].title` 建议 ≤ 4 字；`problems-matrix` 的 `radar_labels` 建议写成 `2字+百分比`（如 `"研发 62%"`），`pillar_diag[].desc` 建议 ≤ 18 字。
> 其余扩展骨架（共 36 个，如 `review-editorial`、`outlook-matrix`、`mech-hub`、`three-bands`、`diagnostic-rows`、`quadrant-focus` 等）均可通过 `python scripts/render_deck.py --list-layouts` 查看并调用。
