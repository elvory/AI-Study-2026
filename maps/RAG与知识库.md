---
tags:
  - 主题/RAG
  - 类型/主题入口
---

# RAG 与知识库

[[AI学习知识图谱|返回学习总览]]

## 从哪里开始

想理解问答链路，先看检索与生成。想把真实文件接进知识库，接着看文档加载与来源元数据。

1. [[knowledge/RAG/RAG检索与生成|RAG 检索与生成]] · 检索、构建上下文、生成回答，以及空检索的判断。
2. [[knowledge/RAG/文档加载与来源元数据|文档加载与来源元数据]] · TXT、Markdown、PDF 怎样变成后续可以切分和溯源的记录。

## 实践记录

- [[notes/Week 08 RAG入门/Day50 - RAG Basics|Day50 · 关键词检索与本地问答]] · 在内存文本中检索，将参考资料放入提示词，零命中时在生成前退出。
- [[notes/Week 08 RAG入门/Day51 - Document Loading|Day51 · 文档加载]] · 合并 TXT、Markdown 和单页 PDF 的提取结果，保留来源及 PDF 页序。

## 下一步

Day52 计划做文本切分。练习时检查每个片段能否追溯到原文件和 PDF 页序，再考虑词向量和索引。

## 前置知识

- [[notes/Week 07 Transformer与推理/Day45 - Embedding 词嵌入|Day45 · Embedding 与向量检索基础]]
- [[notes/Week 07 Transformer与推理/Day48 - LLM Inference 本地大语言模型推理|Day48 · 本地模型推理与 Chat Template]]
