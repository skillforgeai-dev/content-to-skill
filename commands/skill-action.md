---
name: skill-action
description: "Force Action-type skill generation, skipping auto-classification"
allowed-tools: Read Bash Grep Glob Write
---

# /skill-action

强制以动作型模式生成 skill，跳过自动分类。

## Usage

```
/skill-action
```

## Behavior

等同于 `/skill-classify` 结果为动作型后直接执行 `/skill-generate`。

1. 跳过分类步骤，直接以动作型模板处理素材
2. 生成侧重：可执行步骤、脚本、命令、输入/输出规格、验证流程
3. 其余流程与 `/skill-generate` 一致
