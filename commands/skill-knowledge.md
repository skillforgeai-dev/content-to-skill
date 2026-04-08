---
name: skill-knowledge
description: "Force Knowledge-type skill generation, skipping auto-classification"
allowed-tools: Read Bash Grep Glob Write
---

# /skill-knowledge

强制以知识型模式生成 skill，跳过自动分类。

## Usage

```
/skill-knowledge
```

## Behavior

等同于 `/skill-classify` 结果为知识型后直接执行 `/skill-generate`。

1. 跳过分类步骤，直接以知识型模板处理素材
2. 生成侧重：分析框架、对比矩阵、决策树、输出模板、关键概念
3. 其余流程与 `/skill-generate` 一致
