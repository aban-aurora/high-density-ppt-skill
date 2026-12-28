---
name: high-density-ppt
description: 当用户说“用这个技能帮我做PPT”“把这个文档做成PPT”“去AI味做工作汇报PPT”或上传文档/要点要求制作PPT时自动触发。全自动完成：静默体检与装依赖 → 读稿核对口径 → 只问1轮极简人话选择题（页数/配色/配图）→ 36套异构骨架去AI味排版 + DOM防重叠防空框质检 + 自修 → 1:1导出原生可编辑 .pptx（兼容豆包工作、WorkBuddy、Claude Code、Codex、Cursor、Trae、Antigravity及纯网页对话兜底）。
---

# high-density-ppt（开箱即用 · 哪怕用户只说一句“用这个技能帮我做PPT”）

> **核心原则（最高优先级，必须严格执行）**：
> 1. **默认用户是纯小白**：用户通常只会丢一份文档过来并说“用这个技能帮我把这个 PPT 做出来”，**绝不会给技术要求**。所有技术动作（查环境、装依赖、领模板、校验、修压字、导 `.pptx`）全部由你在后台静默完成，**严禁向用户提 `JSON`、`DOM`、`CDP`、`schema`、`layout`、`pip` 等黑话，严禁让用户自己敲终端命令！**
> 2. **路径自适配**：下文所有 `scripts/...`、`references/...` 均指**本 `SKILL.md` 同级目录**下的相对路径。无论用户把文件夹放进技能目录、上传压缩包还是直接拖进工作区，执行前先定位到本 `SKILL.md` 所在目录。
> 3. **严禁编造事实**：若用户既没传文档也没给要点，先温和请对方把文档或工作要点发过来，严禁凭空编造数据。

---

## 第一轮收到文档后：必须立刻按顺序做这 3 件事

### 1. 后台静默读稿 + 环境自检（不打扰用户）
- **读稿**：读取用户发来的 `.docx / .pdf / .md / .txt` 或文字（若无内置读 Word 工具，直接用 Python `python-docx` 或标准库 `zipfile` 读取 `word/document.xml`）；长报告拆完分页后可后台跑 `python scripts/outline_qa.py --src <分页文案.md>` 悄悄查出算错加总、可疑万元/亿元单位与待定稿 `X`。
- **静默验环境**：运行 `python scripts/check_env.py`：
  - 若 `recommended_mode == "INSTALL_DEPS"`（缺少 `Pillow` 或 `python-pptx`），**直接执行它返回的 `quick_install_cmd`**（已自动拼好当前 Python 解释器 + 清华源 + 绝对路径 `requirements.txt`）；
  - 若 `recommended_mode == "FULL"`（找到 Chrome / Edge / Chromium / Playwright 浏览器）→ 走下方**满血引擎模式**（若 `cjk_font.ok == false`，Linux 云沙箱先补装 `fonts-noto-cjk` 或 `fonts-wqy-zenhei`）；
  - 若 `recommended_mode == "FALLBACK_NO_BROWSER"` 或纯网页聊天窗 → 走末尾**轻量兜底模式**（绝不报错摆烂）。

### 2. 只发「1 轮极简人话选择题」给用户确认（不要分三四轮反复打断！）
用简短轻松的口吻发出如下确认（带默认推荐，让小白回一句 **“按推荐来”** 就能直接开做）：
1. **页数与结构**：我已读完材料，建议做成 **`N` 页**（列出每页 1 行简短标题；若查到原稿有疑似算错加总、可疑单位或待回填 `X`，顺手标出请对方核对）；
2. **配色风格**：
   - **`A. 政务亮蓝`（默认推荐，正式通用）** / `B. 清新鼠尾草绿`（现代透气）/ `C. 青碧珊瑚`（商业复盘）/ `D. 庄重党建红` / `E. 高级黑金`
   - `F. 拿不准，先用第 1 页正文出 4 套色卡对比图给我盲选（再确认 1 次）`
3. **配图与遮罩大片策略（有生图能力时默认优先出实景遮罩大片！）**：
   - **若当前助手自带生图工具**：默认推荐 **`A. 自动生成 2–4 张无文字高清实景大片，启用封面全幅渐变遮罩 + 1–2 页内页实景遮罩骨架（强烈推荐，质感最炸）`**；同时提供 `B. 我发你自己的实拍图`、`C. 全程不用照片，纯高密数据图表版式`；
   - **若当前助手没有生图工具**：提供 **`A. 我发你几张实拍图（启用遮罩大片版式）`** / **`B. 没照片，直接用零配图高密数据图表版式（默认推荐）`**；
4. **补充一句话**：“懒得一项项选，直接回 **‘按推荐来’** 我就按默认配色 + 推荐配图一路做到交稿；想先看 4 色对比图请回 **F**。”

> *例外*：如果用户第一句话里已经明确说了“不用问我，直接做”或已经指定了页数与配色，则跳过本轮确认直接进入执行！

---

## 第二轮用户确认后：全自动一路做到交稿（零打扰、自动自修）

### 步骤 A · 仅当用户明确选了“先出 4 色试样图（F）”时执行
1. 先按用户文档做好 `deck-spec.json`（或前 2 页），运行试色脚本（自动跳过封面抽第 1 页正文，4 色反差一眼看清）：
   ```bash
   python scripts/render_palette_samples.py \
     --spec <deck-spec.json> \
     --out <输出目录>/palette-choices.png \
     --themes sky_gov_red,sage_terracotta,crimson_gold,obsidian_gold
   ```
2. 把 `palette-choices.png` 发给用户，等对方回一个字母（A/B/C/D，或从 12 套里另选）后立刻跑完后续全部步骤。

### 步骤 B · 领标准模板填 `deck-spec.json` + 渲染前自检（防写错字段）
1. 选骨架遵循下方「无图 / 有图骨架分流」和「去 AI 味铁律」，**相邻两页严禁使用同一骨架**。
2. 对每个要用的骨架，先运行命令领 100% 合法的标准 JSON 壳子，再把用户的真实数据填进去（绝不瞎猜字段名）：
   ```bash
   python scripts/validate_spec.py --list-templates
   python scripts/validate_spec.py --template <骨架名>
   ```
   （完整字段与 12 套配色表见 `references/schema.md`，查看全量 36 套骨架可跑 `python scripts/render_deck.py --list-layouts`。）
3. 写完 `deck-spec.json` 必跑校验，清零所有 `errors`：
   ```bash
   python scripts/validate_spec.py --spec <deck-spec.json>
   ```

### 步骤 C · 高清出图 + DOM 防叠字防空框质检 + 静默自修 + 导出原生 `.pptx`
```bash
python scripts/render_deck.py \
  --spec <deck-spec.json> \
  --out-dir <输出目录> \
  --pptx <输出目录>/汇报成稿_editable.pptx
```
- **静默自修循环**：若 `qa_report.json` 不是 `PASS`（出现文字溢出、重叠、越界、空框或漏字），**不要把报错甩给用户**，由你自动精简超长句子或更换更匹配的骨架重跑，最多自修 3 轮直到满足：`status == "PASS"`、`total_errors == 0`、`pptx.total_missing_texts == 0`、`pptx.missing_images == []`。
- **交付给用户**：把 **`png/contact-overview.png`（全本总览图）** 和 **`汇报成稿_editable.pptx`（PowerPoint/WPS 双击直接改字）** 一起交到用户手上，顺嘴告诉对方：“想换其他汇报配色（共 12 套），直接跟我说一声十几秒重出一套。”

---

## 骨架动态选配矩阵 & 丰满度铁律（严禁每篇文档套同一套固定骨架，严禁空落落！）

> **反八股最高红线**：本引擎内置 **36 套异构骨架**（其中 **23 套** 可用 `validate_spec.py --template <骨架名>` 直接领标准 JSON 壳子）。**严禁偷懒把每份文档都固定写成 `cover → waterfall-split → funnel-split → problems-matrix → strategic-house`！** 必须根据当前文档每一页的真实内容逻辑，从下方 5 大场景池里**动态组合、相邻不重样、换稿换构图**：

| 页面内容逻辑 | 可自由选配的异构骨架池（按文档题材灵活换用，勿总挑第一个！） |
| :--- | :--- |
| **封面 / 收口** | `cover`（**有图默认传 16:9 实景图走全幅渐变遮罩大片**；无图走极简斜切光影，**严禁在封面放数据卡片**）、`ending` |
| **总览 / 核心亮点** | `highlights-infographic`（五亮点高密信息图：锚点+柱图+六边形+半圆表，**丰满度天花板**）、`dashboard-split`（圆标KPI+斑马表+三环表+箭头）、`radial-monolith`（左大圆辐射+右深色纵柱）、`review-editorial`（四扇区蓝环+4实景图带） |
| **数据构成 / 投入产出** | `invest-dataviz`（三联巨数+100%堆叠条+多色圆环Donut+绩效表）、`multi-chart-wall`（三彩块+竖向柱图+多色圆环+台账）、`waterfall-split`（垂直瀑布贡献桥+斑马微条表）、`projects-dashboard`（横柱排行+梯队箭头） |
| **转化 / 历程 / 实景综合** | `livelihood-triad`（**左1/3通高实景遮罩大片**+右三域仪表带）、`culture-city-gallery`（**上三幅横幅实景遮罩**+下三列细目）、`funnel-split`（四级倒梯形漏斗+增速柱图）、`ascending-stairs`（五级斜向上升阶梯）、`center-pyramid`（中心三层金字塔+左右展开） |
| **问题诊断 / 形势研判** | `problems-matrix`（六形态大屏：五维雷达+双警戒环+粗轨能量条+破局带+三联顶帽卡）、`quadrant-focus`（2×2四象限+中心徽章）、`outlook-matrix`（**顶左58%全景实景遮罩**+四阶视野+机遇VS破题）、`signpost-compare`（中轴双向路标）、`arrow-notched-rows`（尖头缺口诊断条） |
| **来年目标 / 行动蓝图** | `targets-dataviz`（左深色进度脊+双轨基期对比条+无框表）、`blueprint-arch`（**左深色纵脊+底三幅实景遮罩名片**）、`strategic-house`（三引擎屋顶+双翼+深色底座） |

- **拒绝“空落落”· 信息丰满度 4 条硬规定**：
  1. **导语 `lead` 必填**：每一页内页必须写 1 句带 `**关键词**` 高亮的核心结论导语，压实顶部节奏；
  2. **拒绝 6 字干巴巴塞大框**：每个卡片/模块的描述必须提炼原稿扎实业务细节（**单条 16–28 字，窄槽位 ≤ 18 字**），不得只扔半句空话导致卡片大半留白；
  3. **有辅助指标位必填满**：使用 `funnel-split` 时务必从原稿提取 6 项真实指标填满左右两翼 `left_items` / `right_items`；使用 `strategic-house` 时 `tags` 填满 3 项；使用 `highlights-infographic` / `invest-dataviz` 等多组件骨架时务必填全各子区块；
  4. **有生图能力时优先上实景遮罩大片**：只要当前助手自带生图工具（或用户发了实拍图），默认优先生成 **2–4 张无文字高清实景大图** 存进 `assets/`，必配 **`cover`（全幅实景遮罩）+ 1–2 页实景遮罩内页**（如 `livelihood-triad` / `blueprint-arch` / `outlook-matrix` / `culture-city-gallery`），彻底提升材质层次与高级感！

---

## 去 AI 味排版铁律（满血模式 & 轻量兜底模式通用）

1. **去边框套娃与粗彩边条**：严禁满屏等大方块平铺与习惯性粗顶边线/粗左边线；按页交替使用纯白柔影浮卡、浅色无框底块、渐变顶栏帽、极细线框与磨砂玻璃层。
2. **主色多阶梯度 + 语义克制用红**：大面积结构块用主色系多阶明度渐变；暖红全页仅限 1–2 处核心突破数、导语关键词或强警示项，严禁普通色块乱涂红。
3. **动态换骨架、不写死新八股**：相邻两页禁同构图；无需图表时不硬塞无意义装饰圆或奇怪图形。
4. **3 倍字号极差防空框**：核心大数字特粗放大、说明压成短句（单条 ≤ 30 字），禁大框塞小字留半截空白。
5. **严禁编造数据**：原稿无进度比例时不传 `pct`，不脑补增速或金额。

## 轻量兜底模式（仅当无浏览器或纯网页对话框无法跑 `render_deck.py` 时启用）
直接严格套用上方「去 AI 味排版铁律」+ `references/schema.md` 中的 **12 套内置主题配色**，用当前环境自带的 `python-pptx` 或内置 PPT/HTML 能力生成 16:9 可编辑 `.pptx`（或高还原预览 HTML），绝不因缺浏览器而中断服务。
