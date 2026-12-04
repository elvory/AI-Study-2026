---
tags:
  - 主题/RAG
  - 类型/每日笔记
aliases:
  - Day51
---

# Day51 · 文档加载

- [[knowledge/RAG/文档加载与来源元数据|概念速查 · 文档加载与来源元数据]]
- [[maps/RAG与知识库|主题入口 · RAG 与知识库]]

## 1. 学习信息

- 日期：2026-12-04
    
- 阶段：Week8
    
- 主题：文档加载
    
- 状态：学习与代码实践完成
    
- 新增依赖：pypdf
    

## 2. Document Loading

文档加载是 RAG 索引阶段的第一个环节，负责**读取外部文件、提取正文并保存元数据**。

原始文档 → Document Loading → Text Chunking → Embedding → Vector Database

## 3. Python 文件读取

```
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
```

|方法|作用|返回类型|
|---|---|---|
|read()|读取全部剩余内容|str|
|readline()|读取下一行|str|
|readlines()|读取全部剩余行|list[str]|

with 可以在退出代码块时自动关闭文件。

## 4. Pathlib 路径操作

```
from pathlib import Path

file_path = Path(__file__).parent / "knowledge.txt"
docs_dir = Path(__file__).parent / "docs"
```

|方法或属性|作用|
|---|---|
|Path()|创建路径对象|
|`__file__`|当前 Python 文件的路径|
|parent|上一级路径|
|name|完整文件名|
|stem|不含最后一个后缀的文件名|
|suffix|文件后缀，包含句点|
|glob()|按指定规则匹配路径|

注意：name、stem、suffix、parent 是属性，不需要加括号。

## 5. 批量文档加载

```
loaded_docs = []

for txt_path in docs_dir.glob("*.txt"):
    with open(txt_path, "r", encoding="utf-8") as file:
        doc_content = file.read()

    loaded_docs.append(doc_content)
```

执行流程：

glob() 查找文件 → open() 打开文件 → read() 读取正文 → append() 保存结果

## 6. Metadata 元数据

Metadata 是描述数据的信息，例如文件名、路径、文件类型和页码。

```
document = {
    "content": doc_text,
    "source": txt_path.name
}
```

RAG 文档集合可以使用 list[dict] 数据结构。

```
for loaded_doc in docs_with_metadata:
    print(loaded_doc["source"])
    print(loaded_doc["content"])
```

元数据可以用于来源引用、答案溯源和检索评估。

## 7. TXT 与 Markdown 统一加载

TXT 和 Markdown 都可以作为纯文本读取。下方整理后的示例先过滤文件，再读取并加入结果。

> [!warning] 练习脚本中的缩进
> [原练习脚本](../../code/day51_Document%20Loading/main.py)的 `append` 在文件类型判断之外，混入 PDF 或其他文件时可能复用上一轮的正文，或者在正文变量尚未赋值时出错。把新增记录的操作与读取放在同一条有效路径上。

```
all_loaded_docs = []

for doc_path in sorted(docs_dir.iterdir()):
    if not doc_path.is_file() or doc_path.suffix.lower() not in {".txt", ".md"}:
        continue

    all_loaded_docs.append({
        "content": doc_path.read_text(encoding="utf-8"),
        "source": doc_path.name,
    })
```

## 8. PDF 文档加载

安装依赖：

```
python -m pip install pypdf
```

逐页读取 PDF：

```
from pypdf import PdfReader

pdf_path = docs_dir / "test.pdf"
reader = PdfReader(pdf_path)

pdf_documents = []

for page_index, page in enumerate(reader.pages):
    page_text = page.extract_text()

    pdf_documents.append({
        "content": page_text,
        "source": pdf_path.name,
        "page": page_index + 1
    })
```

enumerate() 同时返回索引和当前元素。

`page_index + 1` 记录 PDF 文件内从 1 开始的页面顺序，可能与印刷页码不同。

pypdf 不具备 OCR 能力，**纯图片扫描版 PDF 需要额外的文字识别技术**。

## 9. 合并文档记录

```
final_documents = all_loaded_docs + pdf_documents

print(len(final_documents))

for final_doc in final_documents:
    print(final_doc["source"])
```

## 10. 实际运行结果

成功加载以下四条文档记录：

- python.txt
    
- rag.txt
    
- transformer.md
    
- test.pdf（第 1 页）
    

所有基础加载流程均已实际运行通过。`knowledge.txt` 用于单文件读取演示。

以上是当天记录。用当前脚本复现时，先处理上面提到的缩进问题，再核对记录总数。

当前仅验证单页 PDF，尚未验证多页 PDF、损坏文件和扫描版 PDF 的处理，也尚未封装通用加载函数。

## 11. 易错点

- knowledge,txt 与 knowledge.txt 是不同文件名。
    
- read() 不接受 "*.txt" 这样的文件匹配规则。
    
- read()、readline()、readlines() 的返回结果不同。
    
- 字典通过实际存在的键访问对应的值。
    
- name 与 suffix 不同。
    
- Python 索引从 0 开始。
    
- 修改文件后缀不会改变文件真实格式。
    

## 12. 待巩固知识

- 文件读取方法的区别
    
- 字典 Key 与 Value
    
- 对象、属性与方法的区别
    
- enumerate() 的使用
    
- 独立编写批量加载代码
    

当前能够在引导下完成文档加载流程，尚未达到完全独立默写水平。

## 13. 下一步

Day52：Text Chunking（文本切分）。

学习将长文档切分成适合检索的文本片段，并保留文档来源信息。
