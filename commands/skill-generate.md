---
name: skill-generate
description: "Generate a complete skill from ingested content with optional custom instructions"
argument-hint: "[custom instructions]"
allowed-tools: Read Bash Grep Glob Write
---

# /skill-generate

根据素材和分类结果生成 skill。支持接收用户自定义指令。

## Usage

```
/skill-generate
/skill-generate [用户指令]
```

在素材已准备好、分类已确定的前提下调用。也可以直接调用并附带指令，跳过分类步骤。

## Behavior

1. 确认已有素材和分类结果。如果没有，提示用户先提供素材或执行 `/skill-ingest`
2. 如果用户附带了指令，用指令覆盖自动分类的方向
3. 根据 skill 类型选择对应模板：
   - 知识型 → 框架/分析流程/输出模板/关键概念
   - 动作型 → 可执行步骤/脚本/输入输出规格/验证
4. 确定语言：跟随素材语言，frontmatter 保持英语
5. 展示生成计划：
   ```
   📦 生成计划:
   - SKILL.md ✅
   - references/ [✅ 或 ❌]
   - scripts/ [✅ 或 ❌]
   - commands/ [✅ 或 ❌]
   - hooks/ [✅ 或 ❌]
   - agents/ [✅ 或 ❌]
   ```
6. 用户确认后，生成完整 skill 文件夹
7. 展示生成结果摘要：skill 名称、类型、文件列表、核心能力、触发词

不做打包。用户满意后可以用 `/skill-package` 打包交付。
