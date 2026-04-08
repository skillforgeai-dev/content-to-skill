---
name: skill-batch
description: "Batch process multiple inputs — auto-detect merge vs split into separate skills"
allowed-tools: Read Bash Grep Glob Write WebFetch
---

# /skill-batch

批量处理多个素材，自动判断合并还是拆分为多个 skill。

## Usage

```
/skill-batch
```

用户在调用前或调用后提供多个素材。

## Behavior

1. 逐个提取所有素材内容（同 `/skill-ingest`）
2. 分析素材之间的关系：
   - **同主题、互补视角** → 建议合并为一个 skill
   - **不同主题** → 建议拆分为多个 skill
   - **混合情况** → 分组展示，让用户决定
3. 展示分组方案：
   ```
   📋 批量分析 (共 N 条素材):

   建议分组:
   - Skill A: [素材1 + 素材3] → 主题: xxx → 推荐: 知识型
   - Skill B: [素材2] → 主题: yyy → 推荐: 动作型
   - Skill C: [素材4 + 素材5] → 主题: zzz → 推荐: 知识型
   ```
4. 用户确认或调整分组后，对每组执行 `/skill-generate`
5. 全部生成后，逐个或批量 `/skill-package`
