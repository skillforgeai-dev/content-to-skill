---
name: skill-ingest
description: "Extract and preview content from any input format without generating a skill"
argument-hint: "[file or URL]"
allowed-tools: Read Bash Grep Glob WebFetch
---

# /skill-ingest

提取和预处理素材内容，不做分类和生成。适用于用户想先看看内容提取结果再决定怎么处理的场景。

## Usage

```
/skill-ingest
```

用户提供素材后调用，或调用后再提供素材。

## Behavior

1. 判断输入类型（文本/PDF/DOCX/音频/视频/URL/图片/社交媒体帖子）
2. 执行对应的提取流程：
   - 文本/Markdown → 直接使用
   - PDF/DOCX → 用对应工具读取
   - 音频 → Whisper 转录
   - 视频 → 提取音频 → Whisper 转录
   - URL → web_fetch 或浏览器抓取
   - 图片 → OCR 读取文字
   - 社交媒体 → 浏览器抓取完整帖子
3. 输出提取结果摘要：
   - 内容字数/时长
   - 检测到的语言
   - 核心主题（1-3 个关键词）
   - 是否有可执行的步骤/代码
4. 如果是多素材输入，逐个列出每条素材的摘要

不做分类判断，不做 skill 生成。用户看完摘要后可以用 `/skill-classify` 或 `/skill-generate` 继续。
