---
name: skill-classify
description: "Analyze content and recommend Knowledge-type or Action-type skill classification"
allowed-tools: Read Grep Glob
---

# /skill-classify

分析素材并推荐 skill 类型（知识型 / 动作型），不做生成。

## Usage

```
/skill-classify
```

在已经有素材（通过 `/skill-ingest` 或直接提供）的前提下调用。

## Behavior

1. 分析素材内容的特征信号：
   - 知识型信号：观点、框架、对比、理论、评测
   - 动作型信号：步骤、命令、代码、配置、输入/输出模式
2. 给出推荐：
   ```
   📋 素材分析:
   - 内容类型: [文章/教程/视频/笔记/...]
   - 检测语言: [中文/English/...]
   - 推荐模式: [知识型 / 动作型]
   - 推荐理由: [一句话解释]
   - 知识型信号强度: [强/中/弱] — [具体信号]
   - 动作型信号强度: [强/中/弱] — [具体信号]
   ```
3. 等待用户决定：
   - 接受推荐
   - 手动选择另一种类型
   - 补充指令来改变方向

不做 skill 生成。用户确认后可以用 `/skill-generate` 继续。
