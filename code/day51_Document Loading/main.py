# 文档加载
from pathlib import Path

file_path = Path(__file__).parent / "knowledge.txt"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)

#   代码	                        作用
# __file__	                当前 Python 文件的路径
# Path(__file__).parent	    当前 Python 文件所在目录
# "r"	                    只读模式（read）
# encoding="utf-8"	        使用 UTF-8 编码读取文件
# file.read()	            读取全部文本内容
# with	                    在退出代码块时自动关闭文件


#   方法	            作用	        返回类型
# file.read()	    读取全部剩余内容	    str
# file.readline()	读取下一行	            str
# file.readlines()	读取全部剩余行	        list[str]


with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
print(type(lines))


with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())

with open(file_path, "r", encoding="utf-8") as file:
    print(file.readline())

with open(file_path, "r", encoding="utf-8") as file:
    print(file.readlines())



# 批量文档加载
docs_dir = Path(__file__).parent / "docs"

for txt_path in docs_dir.glob("*.txt"):
    print(txt_path.name)



loaded_docs = []

for txt_path in docs_dir.glob("*.txt"):
    with open(txt_path, "r", encoding="utf-8") as file:
        doc_content = file.read()

    loaded_docs.append(doc_content)

print(loaded_docs)


# Metadata（元数据）
docs_with_metadata = []

for txt_path in docs_dir.glob("*.txt"):
    with open(txt_path, "r", encoding="utf-8") as file:
        doc_text = file.read()

    document = {
        "content":doc_text,
        "source": txt_path.name
    }

    docs_with_metadata.append(document)

print(docs_with_metadata)



for loaded_doc in docs_with_metadata:
    print("文件来源：",loaded_doc["source"])
    print("文档内容：",loaded_doc["content"])



# Markdown 文档加载
all_loaded_docs = []    # 列表1

for doc_path in docs_dir.glob("*"):
    if doc_path.suffix in [".txt", ".md"]:
        with open(doc_path, "r", encoding="utf-8") as file:
            text_content = file.read()

        all_loaded_docs.append({
            "content": text_content,
            "source": doc_path.name
        })

print(all_loaded_docs)


test_path = Path("transformer.md")

print(test_path.name)
print(test_path.stem)
print(test_path.suffix)


# PDF 文档加载
from pypdf import PdfReader

pdf_path = docs_dir / "test.pdf"
reader = PdfReader(pdf_path)

pdf_documents = []      #列表2

for page_index, page in enumerate(reader.pages):
    page_text = page.extract_text()

    pdf_documents.append({
        "content": page_text,
        "source": pdf_path.name,
        "page": page_index + 1
    })

print(pdf_documents)



# 统一知识库
final_documents = all_loaded_docs + pdf_documents

print("文档记录总数：", len(final_documents))

for final_doc in final_documents:
    print("文件来源：", final_doc["source"])
