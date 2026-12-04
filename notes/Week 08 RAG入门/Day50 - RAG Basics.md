---
tags:
  - 主题/RAG
  - 类型/每日笔记
aliases:
  - "Day50"
---

# Day50 - RAG Basics

## 学习信息

- 日期：2026-12-01
    
- 阶段：Week8
    
- 主题：检索增强生成基础
    
- 状态：学习与代码实践完成
    

## 1. RAG 基本概念

RAG：Retrieval-Augmented Generation（检索增强生成）。

核心思想：先检索资料，再让大语言模型根据资料生成回答。

主要作用：

- 补充模型缺少的知识
    
- 接入私人知识库
    
- 为回答提供可核对的上下文，实际效果取决于检索、上下文和生成质量
    
- 无须重新训练大语言模型即可利用外部资料
    

## 2. RAG 三大核心环节

|环节|含义|作用|
|---|---|---|
|Retrieval|检索|查找相关资料|
|Augmentation|增强|将资料与问题组合为 Prompt|
|Generation|生成|使用 LLM 生成回答|

## 3. 向量检索型 RAG 的两个阶段

### Indexing（索引阶段）

原始文档 → 文档加载 → 文本切分 → Embedding → 向量索引存储

### Querying（问答阶段）

用户问题 → 问题向量化 → 相似度检索 → Top-K 资料 → Prompt → LLM → 回答

文档、切分方式和 Embedding 模型及编码配置保持一致时，可以复用已有索引。下面的练习使用内存中的文本列表做关键词查找，暂时用不到向量索引。

## 4. 今日代码实践

使用 Python 和本地 Qwen2.5-0.5B-Instruct 实现简易 RAG。

代码用 `query in doc` 在内存中的 5 条文本中逐条做区分大小写的子串匹配。`query` 是硬编码的检索词，`question` 是单独传给模型的问题。命中结果按原顺序拼接，向量化、排序和 Top-K 留待后续练习。

### 关键词检索

```
retrieved_docs = []

for doc in documents:
    if query in doc:
        retrieved_docs.append(doc)
```

变量区别：

- documents：完整知识库，list
    
- doc：当前遍历的文档，str
    
- query：检索关键词，str
    
- retrieved_docs：检索结果，list
    

### 文本拼接

```
context = "\n".join(retrieved_docs)
```

join() 用于将多个字符串拼接为一个字符串。

### Prompt 构建

```
prompt = f"""
请根据以下参考资料回答用户问题。
如果资料不足，请回答不知道。

参考资料：
{context}

用户问题：
{question}
"""
```

### LLM 推理流程

1. from_pretrained()：加载模型与分词器
    
2. apply_chat_template()：应用聊天模板
    
3. tokenizer()：编码模型输入
    
4. model.generate()：生成 Token
    
5. 切片提取新生成的 Token
    
6. tokenizer.decode()：解码为文本
    

### 提取新生成的 Token

```
input_length = inputs["input_ids"].shape[1]
new_tokens = outputs[0][input_length:]
```

### 空检索护栏

```
if not retrieved_docs:
    print("知识库中没有相关资料，无法回答。")
    exit()
```

**在检索结果为空时直接结束脚本**，避免无依据的生成以及不必要的模型加载。

## 5. 实际测试结果

当前[练习脚本](../../code/day50_RAG%20basics/main.py)固定使用 `query = "Docker"`。知识库中的 5 条文本均无匹配，所以该脚本在导入 `torch` 和加载模型前结束。下表也记录了此前切换检索词或补充参考资料时的结果。

|测试内容|结果|
|---|---|
|关键词检索|成功|
|Prompt 构建|成功|
|本地模型推理|成功|
|初次 RAG 回答|出现幻觉|
|补充参考资料后|正确回答|
|Docker 知识库外问题|模型未遵守拒答指令|
|添加空检索护栏后|程序在生成前返回无匹配提示|

## 6. 易错点与薄弱知识

- for doc in documents 取出的是元素，而不是索引。
    
- 不要混淆整个列表与当前遍历元素。
    
- Python 列表不能使用字符串作为索引。
    
- join() 是字符串对象的方法。
    
- Tokenizer 编码应该传入完整的 chat_text。
    
- from_pretrained() 用于加载预训练模型或分词器。
    
- torch.Size([1, 71]) 表示一条序列包含 71 个 Token。
    
- Tensor 形状推导仍需加强。
    
- LLM 完整推理流程仍未达到独立默写水平。
    
- 当前 Transformers 版本提示使用 dtype 替代 torch_dtype。
    

## 7. 今日核心收获

RAG 并不能完全消除幻觉。

检索正确不代表生成一定正确，**需要分别评估检索质量、上下文质量和生成质量**。

Prompt 约束不一定可靠，可以通过程序逻辑添加 Guardrail（护栏机制）。

空检索护栏只能处理没有检索结果的情况，不能保证非空资料一定相关或答案一定正确。

## 8. 下一步

后续练习见 [[notes/Week 08 RAG入门/Day51 - Document Loading|Day51 · 文档加载]]。

学习如何读取真实文件，为建立本地知识库做准备。

## 参考资料

- [Lewis 等 · Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)

## 知识关联

- [[maps/RAG与知识库|RAG 与知识库]]
- [[knowledge/RAG/RAG检索与生成|概念速查 · RAG 检索与生成]]
- 关联笔记 · [[notes/Week 07 Transformer与推理/Day45 - Embedding 词嵌入|Day45 · 向量检索基础]] · [[notes/Week 07 Transformer与推理/Day48 - LLM Inference 本地大语言模型推理|Day48 · 本地 LLM 推理]]
