---
tags:
  - 主题/复习
  - 类型/周复习
aliases:
  - "Day49"
  - "Week07"
---

# Day49 - Week7 Review 第七周综合复习

## 1. 学习目标

复习 Day43–Day48 的核心知识，加强函数记忆、代码复写能力、数据流分析和张量形状推导能力。

## 2. Transformer 与 LLM 数据流

原始文本  
→ Tokenization  
→ Token ID  
→ Embedding  
→ Transformer Blocks  
→ Logits  
→ Token Sampling  
→ Decode

Tokenization：将文本切分为 Token，并映射为 Token ID。

Embedding：将离散的 Token ID 映射为连续向量。

## 3. Embedding

```
embedding = nn.Embedding(1000, 128)
vectors = embedding(token_ids)

print(vectors.shape)
```

Embedding 会**在原始输入形状末尾增加一个向量维度**。

|输入形状|向量维度|输出形状|
|---|---|---|
|(3,)|128|(3,128)|
|(2,3)|128|(2,3,128)|
|(3,2)|768|(3,2,768)|

易错点：

- 创建嵌入层后直接调用对象。
    
- shape 是属性，不是 torch.shape() 函数。
    
- 区分向量维度与张量维度数量。
    

## 4. Cosine Similarity

```
import torch.nn.functional as F

similarity = F.cosine_similarity(
    vec_a,
    vec_b,
    dim=0
)
```

余弦相似度用于衡量向量方向的相似程度。

本次实验：

- A 与 B：0.8
    
- A 与 C：0
    

应用场景：RAG 向量检索、语义搜索、文本匹配。

## 5. Top-K 检索

```
top_values, top_indices = torch.topk(scores, k=2)
```

返回值：

- top_values：最大的 K 个数值。
    
- top_indices：对应的原始索引。
    

本次实验：

- 最高相似度：[0.92, 0.87]
    
- 文档索引：[1, 3]
    

## 6. Scaled Dot-Product Attention

四个计算步骤：

1. QK 转置矩阵乘法。
    
2. Scaling 缩放。
    
3. Softmax 计算权重。
    
4. 与 Value 加权求和。
    

```
scores = query @ keys.T

key_dim = keys.shape[-1]

scaled_scores = scores / (key_dim ** 0.5)

weights = torch.softmax(scaled_scores, dim=0)

output = weights @ values
```

本次运行结果：

- 原始分数：[1.0000, 0.0000, 0.6000]
    
- 缩放分数：[0.7071, 0.0000, 0.4243]
    
- 注意力权重：[0.4451, 0.2195, 0.3354]
    
- 最终输出：[6.4636, 7.0728]
    
- 输出形状：(2,)
    

易错点：

- Key 向量维度不等于 Key 数量。
    
- Scaling 需要除以维度的平方根。
    
- Softmax 必须在加权求和之前执行。
    
- 矩阵乘法的形状不能直接逐项相乘。
    

这个练习的分数是一维 Key 向量，`dim=0` 正好**沿 Key 归一化**。多个 Query 时见 [[notes/Week 07 Transformer与推理/Day46 - Attention Mechanism 深入|Day46 的张量维度说明]]。

## 7. LLM Token Sampling

本次使用的采样流程：

Temperature  
→ Softmax  
→ Top-K  
→ 重新归一化  
→ Sampling  
→ 获取原始 Token ID

```
adjusted_logits = logits / temperature

probs = torch.softmax(adjusted_logits, dim=0)

candidate_probs, candidate_indices = torch.topk(
    probs, k
)

normalized_probs = candidate_probs / candidate_probs.sum()

sampled_index = torch.multinomial(
    normalized_probs,
    num_samples=1
)

generated_token_id = candidate_indices[sampled_index]

print(generated_token_id.item())
```

Temperature 越低，概率分布通常越集中；越高，概率分布越平缓。

Top-K 保留分数最高的 K 个候选项，而不是随机选择 K 个。

multinomial 返回采样位置，需要通过 candidate_indices 获取原始 Token ID。

item() 将单元素 Tensor 转换为 Python 标量。

本次运行：

- 候选 Token ID：[1,3,0]
    
- 采样位置：0
    
- 最终 Token ID：1
    

## 8. 本地 LLM 推理

模型：Qwen2.5-0.5B-Instruct

运行设备：RTX 4060 Laptop GPU

模型精度：FP16

推理流程：

1. 加载 Tokenizer 和 Model。
    
2. 将模型移动到 GPU。
    
3. 切换评估模式。
    
4. 构建 messages。
    
5. 应用 Chat Template。
    
6. Tokenizer 编码。
    
7. model.generate()。
    
8. 提取新生成 Token。
    
9. Decode 解码。
    

### 常用代码模板

```
prompt_text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

model_inputs = tokenizer(
    prompt_text,
    return_tensors="pt",
    add_special_tokens=False
).to(model.device)

with torch.no_grad():
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=256,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.9
    )

input_length = model_inputs["input_ids"].shape[1]

new_token_ids = generated_ids[:, input_length:]

response_text = tokenizer.decode(
    new_token_ids[0],
    skip_special_tokens=True
)
```

本次本地模型推理运行成功。

输入 Token 数量：28。

新生成 Token 数量：256。

模型回答存在知识性错误，并达到最大生成长度限制。**模型正常运行不代表回答一定正确**。

## 9. 重点薄弱知识点

- Tensor 维度与形状推导
    
- Tensor 整数索引与切片
    
- 矩阵乘法形状变化
    
- Python 字典与列表语法
    
- 对象、属性、方法的区别
    
- 完整代码流程的主动回忆
    
- 无提示独立编程能力
    

## 10. 后续学习策略

继续推进 RAG、Agent 和 AI 工程实战。

Tensor 基础通过 B 站视频与专项代码练习进行补习，不阻塞学习主线。

建立常用代码模板，重点记录：

- 函数名称
    
- 函数作用
    
- 输入参数
    
- 返回结果
    
- 张量形状
    
- 常见错误
    

## 11. Week7 学习成果

- Transformer 架构基础
    
- Tokenization
    
- Embedding
    
- Attention
    
- LLM 生成原理
    
- 本地 LLM 推理
    
- 多轮对话历史管理
    
- Week7 综合代码复写
    
- 综合运行验收
    
- Git 提交
    

下一阶段进入 [[notes/Week 08 RAG入门/Day50 - RAG Basics|Day50 · RAG 检索增强生成]]。

## 知识关联

- [[maps/复习与实践|复习与实践]]
- 本周学习记录 · [[notes/Week 07 Transformer与推理/Day43 - Transformer 架构入门|Day43]] · [[notes/Week 07 Transformer与推理/Day44 - Tokenization 分词技术|Day44]] · [[notes/Week 07 Transformer与推理/Day45 - Embedding 词嵌入|Day45]] · [[notes/Week 07 Transformer与推理/Day46 - Attention Mechanism 深入|Day46]] · [[notes/Week 07 Transformer与推理/Day47 - LLM Basics 大语言模型基础|Day47]] · [[notes/Week 07 Transformer与推理/Day48 - LLM Inference 本地大语言模型推理|Day48]]
