# high-density-ppt-skill · 高密度去 AI 味原生可编辑 PPT 技能包

> 丢进一份 Word / PDF / 零散工作要点，只回 **1 轮极简选择题**（或直接回“按推荐来”），AI 全自动完成口径核对、36 套异构骨架排版、DOM 防重叠/防溢字/防空框质检，并 **1:1 导出 PowerPoint / WPS 双击可改字的原生 `.pptx`**。

- **全平台兼容**：豆包工作 / WorkBuddy / 扣子空间 / Cursor / Trae / Claude Code / Codex / Antigravity / 纯网页对话框
- **12 套主题色卡**：政务亮蓝、鼠尾草绿、青碧珊瑚、靛紫科技、翡翠琥珀、深海蓝青、党建红、高级黑金等，一句话十几秒全套换色
- **36 套异构视觉骨架**：告别千篇一律的“卡片套娃”，自动根据页面内容逻辑动态切换多图数据墙、趋势折线阶梯、倒梯形漏斗、六形态诊断大屏、实景全幅遮罩大片等
- **附赠纯提示词文档**：不装任何工具的小白也可以直接打开 [高密度去AI味PPT_完整提示词与用法指南.md](./高密度去AI味PPT_完整提示词与用法指南.md) 或 Word 版复制即用

---

## 30 秒极速上手（无需敲命令）

### 方式一：给 AI 装上本 Skill（推荐，直出原生 `.pptx`）
1. 点击页面右上角绿色 **`Code` → `Download ZIP`** 下载并解压。
2. 把 `high-density-ppt` 文件夹放进你正在用的 AI 助手技能目录：
   - **豆包工作 / WorkBuddy / 扣子空间**：在“技能 / Skills”里导入压缩包，或直接拖进当前工作区。
   - **Claude Code / Codex / Antigravity**：放入 `~/.agents/skills/high-density-ppt`（Windows：`C:\Users\<你的用户名>\.agents\skills\high-density-ppt`）。
   - **Cursor / Trae**：放入当前项目的 `.agents/skills/high-density-ppt` 或 `.cursor/skills/high-density-ppt`。
3. 丢进你的汇报文档，只说一句人话：
   > **“用 high-density-ppt 这个技能帮我把这个 PPT 做出来”**

### 方式二：纯网页版 AI（零安装）
直接打开仓库里的 [高密度去AI味PPT_完整提示词与用法指南.md](./高密度去AI味PPT_完整提示词与用法指南.md)（或同目录 `.docx` Word 文件），复制「完整提示词」粘贴给网页版豆包 / Kimi / DeepSeek / ChatGPT / Claude 即可使用。

---

## 本地命令行快速体验（可选，开发者适用）

```bash
pip install -r requirements.txt
python scripts/render_deck.py \
  --spec examples/demo_work_report/demo_spec.json \
  --out-dir demo_out \
  --pptx demo_out/demo_editable.pptx
```

---

## 目录说明

- `SKILL.md`：AI 自动触发的核心技能指令（36 套骨架动态路由 + 去 AI 味铁律 + 小白极简交互）
- `README_新手3分钟上手.md` / `点我看用法.txt`：小白快速上手说明
- `高密度去AI味PPT_完整提示词与用法指南.md` / `.docx`：可直接转发/复制的完整提示词文档
- `references/schema.md`：12 套主题色卡与结构化规范
- `scripts/`：1920×1080 矢量渲染、DOM 质检、`python-pptx` 原生导出、口径核对脚本
- `examples/demo_work_report/`：自带 7 页虚拟城市工作汇报演示 Demo（无任何真实个人或机构隐私数据）
