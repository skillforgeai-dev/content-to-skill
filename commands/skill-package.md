---
name: skill-package
description: "Validate and package a generated skill folder into an installable .skill file"
argument-hint: "[skill folder path]"
allowed-tools: Read Bash Grep Glob Write
---

# /skill-package

将已生成的 skill 文件夹打包为 .skill 安装包。

## Usage

```
/skill-package
/skill-package [skill文件夹路径]
```

## Behavior

1. 定位最近生成的 skill 文件夹（或用户指定的路径）
2. 执行质量检查：
   - YAML frontmatter 完整性
   - description 是否包含触发词
   - 至少 1 个 example
   - 文件行数 < 500（或已拆分 references）
3. 如果检查有问题，提示用户并建议修复
4. 打包为 .skill 文件
5. 交付给用户
