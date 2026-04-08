<div align="center">

# content-to-skill

### 万物皆可 Skill

**开源 Claude 技能：将任何内容转化为可安装的 Claude 技能 — 无需代码、无需命令行、无需配置。**

扔进任何文件，获得一个结构完整、可直接安装的技能。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/skillforgeai-dev/content-to-skill/validate-skill.yml?label=CI&logo=github)](https://github.com/skillforgeai-dev/content-to-skill/actions)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](../CONTRIBUTING.md)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blueviolet)](https://github.com/skillforgeai-dev/content-to-skill)

[English](../README.md) · [中文](README-zh.md)

<img src="../assets/demo.svg" alt="content-to-skill 演示" width="700">

</div>

---

## 30 秒上手

```bash
# 1. 安装（任选其一）
npx skills add skillforgeai-dev/content-to-skill          # Skills CLI
claude install-skill https://github.com/skillforgeai-dev/content-to-skill  # Claude 原生

# 2. 使用 — 直接跟 Claude 说
"把这个 PDF 转成 skill"              # 附上任何文件
"万物皆可 skill，把这个视频转成 skill"  # 中文原生支持
```

搞定。不需要 API key，不需要配置，不需要安装依赖。直接在 Claude 里运行。

---

## 为什么选 content-to-skill？

你的知识散落各处 — 播客转录、PDF 白皮书、团队手册、Excel 流程、教学视频。你希望 Claude 能**持续使用**这些知识，而不是读一次就忘。

content-to-skill 帮你搭桥：**任何内容输入 → 结构化、可复用的 Claude 技能输出。**

核心优势：

- **零摩擦** — 在 Claude 内部运行（Claude Code、Cowork、Claude.ai），不需要终端、不需要 Python、不需要配置
- **智能分类** — 自动检测内容应该生成**知识型**技能（分析框架、参考指南）还是**动作型**技能（可执行流程），也支持手动切换
- **完整技能结构** — 不只生成 SKILL.md，还会按需生成 `commands/`、`scripts/`、`references/`、`hooks/`、`agents/`
- **10+ 输入格式** — 文本、PDF、DOCX、PPTX、XLSX、CSV、音频、视频、URL、图片、社交媒体帖子、混合批量
- **多语言支持** — 自动检测输入语言，用同语言生成技能正文，非英语技能自动生成双语描述
- **质量把关** — 每个生成的技能都通过 12 项质量检查

---

## 工作原理

```mermaid
flowchart LR
    subgraph input [你的内容]
        PDF["PDF"]
        Video["视频"]
        Audio["音频"]
        PPTX["PPTX"]
        XLSX["XLSX"]
        URL["URL"]
        Text["文本"]
        Image["图片"]
    end

    subgraph pipeline [6 步流水线]
        Intent["0. 解析意图"]
        Ingest["1. 提取内容"]
        Classify["2. 分类"]
        Lang["3. 语言检测"]
        Generate["4. 生成"]
        QC["5. 质量检查"]
    end

    subgraph output_skill [Claude 技能]
        SKILL["SKILL.md"]
        Refs["references/"]
        Scripts["scripts/"]
        Cmds["commands/"]
    end

    input --> Intent --> Ingest --> Classify --> Lang --> Generate --> QC --> output_skill
```

<details>
<summary><b>详细流水线（点击展开）</b></summary>

| 步骤 | 做什么 | 使用工具 |
|------|--------|----------|
| **0. 解析意图** | 区分用户指令和原始素材 | — |
| **1. 提取内容** | 从任何格式中提取文本 | pypdf, pandoc, markitdown, whisper, openpyxl, vision |
| **2. 分类** | 知识型还是动作型？ | 自动检测 + 用户手动选择 |
| **3. 语言检测** | 匹配输入语言，非英语自动双语描述 | — |
| **4. 生成** | 创建 SKILL.md + 按需生成 references/、scripts/、commands/ | 模板 A（知识型）/ B（动作型） |
| **5. 质量检查** | 12 项检查清单 | kebab-case、示例、双语描述等 |
| **6. 打包** | 交付可安装的技能 | package_skill.py |

</details>

---

## 知识型 vs 动作型

这是 content-to-skill 区别于所有其他工具的核心能力。不是把内容塞进一个模板，而是**分类后生成正确的结构**：

| | 知识型 | 动作型 |
|---|---|---|
| **用途** | 结构化分析参考 | 可执行工作流 |
| **适合** | 文章、研究、观点、框架 | 教程、指南、模板、流程 |
| **结构** | 框架 → 概念 → 分析流程 → 输出模板 | 前置条件 → 步骤 → 输入/输出 → 验证 |
| **示例** | "用达利奥大周期分析地缘风险" | "一步步部署测试环境" |

---

## 生成结构

大多数工具只输出一个 SKILL.md 文件。content-to-skill 在内容需要时生成**完整的技能结构**：

```
<skill-name>/
├── SKILL.md              # 核心指令（必须，始终生成）
├── references/           # 详细文档、查阅表（内容 > 500 行时）
│   ├── setup-guide.md
│   └── api-reference.md
├── scripts/              # 确定性任务的辅助脚本
│   └── health_check.py
├── commands/             # 独立子流程的斜杠命令
│   ├── deploy-staging.md
│   └── rollback.md
├── hooks/                # 文件编辑或工具使用时的自动触发
└── agents/               # 复杂工作流的子 agent 定义
```

| 组件 | 何时生成 | 示例 |
|---|---|---|
| `SKILL.md` | 始终 | 每个技能 |
| `references/` | 内容 > 500 行或多个子主题 | 大型教程、多章指南 |
| `scripts/` | 确定性/可重复任务 | 数据处理、API 调用、计算 |
| `commands/` | 用户可独立调用的子工作流 | 部署技能的 `/deploy-staging` 和 `/deploy-prod` |
| `hooks/` | 需要自动触发 | 每次文件保存时运行的 lint 技能 |
| `agents/` | 需要角色分工 | 架构审查 + 安全审查分开的 review 技能 |

查看 [`examples/api-deploy-workflow/`](../examples/api-deploy-workflow/) 了解包含命令、脚本和参考文件的完整多文件示例。

---

## 示例

<details>
<summary><b>示例 1：播客转录 → Prompt Engineering 技能</b>（知识型）</summary>

**输入**：45 分钟播客转录 — 专家讨论 prompt 工程（访谈格式，大量闲聊）。

**命令**：`"turn this podcast transcript into a skill"`

**过程**：检测英语、对话内容 → 分类为知识型 → 提取可操作技巧，去除闲聊 → 按主题组织，标注发言者。

**输出** — `prompt-engineering-best-practices/`：
```
prompt-engineering-best-practices/
├── SKILL.md                    # 核心技巧 + 决策框架
└── references/
    ├── prompt-templates.md     # 6 个可复用模板
    └── evaluation-framework.md # 如何测试 prompt 质量
```

</details>

<details>
<summary><b>示例 2：中文番茄工作法指南 → 学习技能</b>（动作型，双语）</summary>

**输入**：2000 字中文文章，关于使用番茄工作法学习。

**命令**：`"帮我把这个番茄工作法指南转成skill"`

**过程**：检测中文、教程内容 → 分类为动作型 → 正文用中文，frontmatter 用英语 → 双语描述。

**输出** — `pomodoro-learning/`：
```yaml
---
name: pomodoro-learning
description: >
  Guide students through Pomodoro Technique study sessions with
  科学时间管理方法指导，帮助学生使用番茄工作法高效学习。
---
```

生成的 SKILL.md 涵盖：5 步流程（计划 → 计时 → 执行 → 短休 → 长休）、难度自适应、Anki 集成、常见错误、2 个场景示例。

</details>

<details>
<summary><b>示例 3：Excel 预算模板 → 财务规划技能</b>（动作型，含脚本）</summary>

**输入**：`.xlsx` 季度预算模板，包含收入预测公式。

**命令**：`"This Excel template has a great budgeting workflow. Convert it into a skill."`

**过程**：读取工作表结构、表头、公式 → 分类为动作型 → 将公式链提取为步骤 → 条件格式转为决策点。

**输出** — `quarterly-budget-planning/`：
```
quarterly-budget-planning/
├── SKILL.md                    # 预算规划流程
└── scripts/
    └── budget_calculator.py    # 从公式自动化的计算脚本
```

</details>

浏览 `examples/` 查看 5 个真实生成的技能，展示多种输入格式：[文本文章](../examples/git-rebase-workflow/)、[多文件 PDF 工作流](../examples/api-deploy-workflow/)、[Twitter/X 链接](../examples/context-engineering-guide/)、[播客音频](../examples/optimal-study-protocols/)、[视频访谈](../examples/ai-industry-insights/)。

---

## 命令列表

8 个斜杠命令让你精细控制整个流水线：

| 命令 | 说明 |
|---|---|
| `/to-skill` | 一键转换 — 主入口 |
| `/skill-ingest` | 仅提取内容（不分类） |
| `/skill-classify` | 分析并推荐知识型/动作型 |
| `/skill-generate` | 生成技能（可附自定义指令） |
| `/skill-knowledge` | 强制知识型 |
| `/skill-action` | 强制动作型 |
| `/skill-batch` | 批量处理多个输入 |
| `/skill-package` | 打包成可安装的 `.skill` 文件 |

**大多数用户只需要 `/to-skill`** — 它自动串联整个流水线。其他命令为需要逐步控制的高级用户准备。

---

## 与其他工具对比

| 特性 | content-to-skill | Skill Seekers (12k stars) | repo2skill |
|---|---|---|---|
| **运行方式** | 原生在 Claude 内运行，零配置 | 独立 Python CLI（`pip install`） | 在 Claude/OpenCode 内运行 |
| **知识/动作分类** | 自动检测 + 手动覆盖 | 无 | 无 |
| **输入格式** | 10+（PDF、音频、视频、XLSX...） | 17 种来源 | 仅 GitHub/GitLab/Gitee 仓库 |
| **输出结构** | SKILL.md + commands/ scripts/ references/ | ZIP 包含 references/ | 单个 SKILL.md |
| **语言感知** | 双语自动检测（中/英） | 11 种 UI 语言，输出以英语为主 | 中文 + 英语 |
| **斜杠命令** | 8 个模块化命令 | 30 个 CLI 命令 | 仅自然语言 |
| **MCP / 插件** | 暂未支持 | 支持（40 个 MCP 工具 + 插件） | 不支持 |
| **目标用户** | Claude 用户（非开发者 + 高级用户） | 开发者、CI/CD 管线 | 开发者 |
| **需要 API Key** | 不需要 | 需要（增强/上传功能） | 不需要 |

**我们的定位**：你已经在用 Claude，想把**任何内容** — 不只是代码仓库 — 转成技能，**不离开对话**。

---

## 安装

### 方式 1：Skills CLI（支持 Claude Code、Cursor、Codex 等 40+ 代理）

```bash
npx skills add skillforgeai-dev/content-to-skill
```

### 方式 2：Claude install-skill

```bash
claude install-skill https://github.com/skillforgeai-dev/content-to-skill
```

### 方式 3：手动克隆

```bash
git clone https://github.com/skillforgeai-dev/content-to-skill.git ~/.claude/skills/content-to-skill
```

### 方式 4：项目级别

```bash
git clone https://github.com/skillforgeai-dev/content-to-skill.git .claude/skills/content-to-skill
```

安装后直接跟 Claude 说：`"把这个 PDF 转成 skill"` 或 `/to-skill`。

---

## 项目结构

```
content-to-skill/
├── SKILL.md                    # 核心技能指令
├── commands/                   # 8 个斜杠命令
│   ├── to-skill.md             # 一键入口
│   ├── skill-ingest.md         # 内容提取
│   ├── skill-classify.md       # 知识型 vs 动作型
│   ├── skill-generate.md       # 带指令的生成
│   ├── skill-knowledge.md      # 强制知识型
│   ├── skill-action.md         # 强制动作型
│   ├── skill-batch.md          # 批量处理
│   └── skill-package.md        # 打包 .skill
├── scripts/
│   └── transcribe.py           # 基于 Whisper 的音视频转录
├── examples/                   # 5 个示例技能
│   ├── git-rebase-workflow/    # 文本输入 → 动作型（端到端演示）
│   ├── api-deploy-workflow/    # PDF 输入 → 动作型（多文件输出）
│   ├── context-engineering-guide/ # Twitter/X 链接 → 知识型
│   ├── optimal-study-protocols/# 音频输入 → 动作型
│   └── ai-industry-insights/   # 视频输入 → 知识型
├── assets/
│   └── demo.svg                # 动画演示
├── .github/
│   ├── scripts/
│   │   └── validate_skill.py   # 技能质量验证器
│   └── workflows/
│       └── validate-skill.yml  # CI: 验证所有 SKILL.md
├── docs/
│   └── README-zh.md            # 中文文档
├── CLAUDE.md                   # AI 代理开发指南
├── CONTRIBUTING.md
├── LICENSE (MIT)
└── .gitignore
```

---

## 谁适合使用？

- **Claude 重度用户** — 从阅读、观看、学习中构建个人技能库
- **团队负责人** — 将团队知识（入职文档、操作手册）编码为可复用技能
- **非开发者** — 不碰终端也能拥有技能超能力
- **内容创作者** — 将教程、课程、指南打包为可安装技能
- **多语言用户** — 尤其是中文使用者，需要原生语言支持

---

## 贡献

欢迎贡献！详见 [CONTRIBUTING.md](../CONTRIBUTING.md)。

**新手友好任务：**

- 添加新的输入格式支持（Notion 导出、Obsidian vault、RSS feed）
- 提交示例技能到 `examples/`
- 改进知识/动作分类的准确性
- 翻译命令文件
- 报告技能质量问题

---

## 许可证

MIT — 详见 [LICENSE](../LICENSE)。
