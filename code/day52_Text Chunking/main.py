text = "ABCDEFGHIJKLMNO"
chunk_size = 5
chunks = []

for start in range(0, len(text), chunk_size):
    chunk = text[start:start+chunk_size]
    chunks.append(chunk)

print(chunks)



# 带重叠的文本切分
overlap_text = "ABCDEFGHIJKLMNO"
overlap_size = 5
chunk_overlap = 2
overlap_chunks = []

step = overlap_size - chunk_overlap

for start in range(0, len(overlap_text), step):
    chunk = overlap_text[start:start+overlap_size]
    overlap_chunks.append(chunk)

print(overlap_chunks)



# 封装文本切分函数
def split_text(text, chunk_size=100, chunk_overlap=20):
    if chunk_size <= 0 or not 0 <= chunk_overlap < chunk_size:
        raise ValueError("切分参数不合法")

    result_chunks = []
    step = chunk_size - chunk_overlap

    for start in range(0, len(text), step):
        chunk = text[start:start+chunk_size]
        result_chunks.append(chunk)

    return result_chunks

test_chunks = split_text(
    "ABCDEFGHIJKLMNO",
    chunk_size=5,
    chunk_overlap=2
)

print(test_chunks)



# 切分文档并保留 Metadata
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
        "content":chunk_text,
        "source":sample_doc["source"],
        "chunk_id":chunk_id
    })

print(chunks_with_metadata)



# 真实文档切分
from pathlib import Path

real_doc_path = (
    Path(__file__).parent.parent
    / "day51_Document Loading"
    / "docs"
    / "transformer.md"
)

with open(real_doc_path, "r", encoding="utf-8") as file:
    real_doc_text = file.read()

real_chunks = split_text(
    real_doc_text,
    chunk_size=50,
    chunk_overlap=10
)

for real_id, real_chunk in enumerate(real_chunks):
    print(f"Chunk {real_id}:")
    print(real_chunk)
    print("-" * 30)
