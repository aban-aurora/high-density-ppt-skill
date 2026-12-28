# 30 秒上手指南（豆包工作 / WorkBuddy / Cursor / Claude Code / 网页版通用）

不需要看复杂教程，也**不需要敲任何命令行**，只要 2 步：

### 第一步：把这个文件夹交给你的 AI
- **豆包工作 / WorkBuddy / 扣子空间**：在“技能 / Skills”里导入本压缩包，或者直接把解压后的 `high-density-ppt` 文件夹拖进当前工作区。
- **Claude Code / Codex / Antigravity**：把 `high-density-ppt` 放到 `~/.agents/skills/`（Windows 为 `C:\Users\<用户名>\.agents\skills\`）。
- **Cursor / Trae**：放到你当前项目目录的 `.agents/skills/`（或 `.cursor/skills/`）下。
- **纯网页版聊天窗（网页豆包/Kimi/ChatGPT）**：把 `SKILL.md` 和 `references/schema.md` 直接传进对话框，自动启用轻量兜底模式。

### 第二步：丢进你的文档，随便说一句人话就行
把你的 Word / PDF / 零散工作要点发给 AI，直接说：

> **“你用这个技能帮我把这个 PPT 做出来”**

之后 AI 会自己读稿、后台装好缺的依赖、悄悄核对数据口径，只问你 **1 轮极简选择题**（页数、颜色、要不要图，懒得选直接回 **“按推荐来”**），剩下从排版、查叠字到导出双击可改字的 `.pptx` 全程自动跑完交给你！

---

*(可选：懂终端的朋友也可切进本目录跑 `python scripts/render_deck.py --spec examples/demo_work_report/demo_spec.json --out-dir demo_out --pptx demo_out/demo_editable.pptx`，30 秒体验自带的 7 页模拟汇报 Demo。)*
