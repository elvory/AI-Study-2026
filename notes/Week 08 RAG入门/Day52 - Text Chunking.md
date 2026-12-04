# Day52 - Text Chunking

## 1. 学习信息

- 阶段：Week8
    
- 主题：文本切分
    
- 状态：学习与代码实践完成
    
- 新增依赖：无
    

## 2. Text Chunking 基本概念

Text Chunking 是将长文本切分成多个较小的文本片段，每个片段称为 Chunk。

RAG 索引流程：

Document Loading → Text Chunking → Embedding → Vector Database

主要作用：

- 提高检索精细程度
    
- 减少无关信息干扰
    
- 降低 Token 消耗
    
- 控制上下文长度
    

## 3. Python 切片复习

```
text = "ABCDEFGHIJKLMNO"

print(text[0:5])
```

输出：ABCDE

切片语法：

```
text[start:end]
```

遵循左闭右开原则，包含 start，不包含 end。

## 4. 固定长度切分

```
text = "ABCDEFGHIJKLMNO"
chunk_size = 5
chunks = []

for start in range(0, len(text), chunk_size):
    chunk = text[start:start + chunk_size]
    chunks.append(chunk)
```

输出：

```
['ABCDE', 'FGHIJ', 'KLMNO']
```

## 5. Chunk Overlap

Overlap 指相邻文本片段之间保留的重叠内容。

核心公式：

step = chunk_size - chunk_overlap

|参数|作用|
|---|---|
|chunk_size|每个片段的最大长度|
|chunk_overlap|相邻片段重叠长度|
|step|每次移动的距离|

当 chunk_size = 5，chunk_overlap = 2 时：

step = 3

切分结果：

```
['ABCDE', 'DEFGH', 'GHIJK', 'JKLMN', 'MNO']
```

## 6. 封装文本切分函数

```
def split_text(text, chunk_size=100, chunk_overlap=20):
    if chunk_size <= 0 or not 0 <= chunk_overlap < chunk_size:
        raise ValueError("切分参数不合法")

    result_chunks = []
    step = chunk_size - chunk_overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]
        result_chunks.append(chunk)

    return result_chunks
```

参数约束：

```
0 <= chunk_overlap < chunk_size
```

raise 用于主动抛出异常。

## 7. 函数参数传递

```
real_chunks = split_text(
    real_doc_text,
    chunk_size=50,
    chunk_overlap=10
)
```

数据关系：

|变量|作用|
|---|---|
|real_doc_text|函数外部的原始文本|
|text|接收原始文本的参数|
|chunk_size|片段最大长度|
|chunk_overlap|重叠长度|
|step|函数内部计算出的步长|
|result_chunks|函数内部保存结果的列表|
|real_chunks|函数外部接收返回值的变量|

函数的核心过程：

输入参数 → 函数内部处理 → return 返回结果

step 是函数内部变量，不是函数接收的参数。

## 8. 保留 Metadata

```
sample_doc = {
    "content": "ABCDEFGHIJKLMNO",
    "source": "test.txt"
}

document_chunks = split_text(
    sample_doc["content"],
    chunk_size=5,
    chunk_overlap=2
)

chunks_with_metadata = []

for chunk_id, chunk_text in enumerate(document_chunks):
    chunks_with_metadata.append({
        "content": chunk_text,
        "source": sample_doc["source"],
        "chunk_id": chunk_id
    })
```

切分后的每个 Chunk 应保留原始文档来源。

本次约定 chunk_id 从 0 开始。

## 9. 真实文档切分

成功读取 Day51 的 transformer.md 文件，并使用以下参数完成切分：

- chunk_size = 50
    
- chunk_overlap = 10
    
- step = 40
    

实际生成 3 个 Chunk。

本次实现的是字符级切分，而不是 Token 级切分。

## 10. Chunk Size 与 Overlap 的取舍

|参数变化|优点|缺点|
|---|---|---|
|Chunk Size 较大|保留更多上下文|容易混入无关信息|
|Chunk Size 较小|检索更加细粒度|可能破坏完整语义|
|Overlap 较大|保留更多边界信息|增加重复内容|
|Overlap 较小|降低存储开销|可能丢失边界信息|

不存在适用于所有场景的最优切分参数。

## 11. 易错点

- 切片结束索引不包含在结果中。
    
- step 与 chunk_size 的作用不同。
    
- range() 的步长不能为 0。
    
- 不要混用不同练习中的变量。
    
- 字典通过键获取对应的值。
    
- 调用函数时不能传入未定义的关键字参数。
    
- 函数内部变量与外部变量需要区分。
    
- 固定长度切分可能截断单词和完整语义。
    

## 12. 实际验收与局限

已通过：

- 固定长度切分
    
- 重叠文本切分
    
- 函数调用
    
- 模拟文档 Metadata 保留
    
- 真实 Markdown 文档切分
    

尚未实际验证：

- 非法参数异常处理
    
- 多文档批量切分
    
- 真实文档切分后的 Metadata 继承
    
- 末尾冗余片段处理
    
- 语义切分
    

## 13. 待巩固知识

- 函数定义与调用
    
- 参数传递
    
- 默认参数
    
- 局部变量
    
- return 返回值
    
- 字典取值
    

切片和循环使用有所进步，但函数的独立编写与数据流分析仍需加强。

## 14. 下一步

Day53：Text Embedding（文本向量化）。

学习如何将文本片段转换为具有语义信息的向量。