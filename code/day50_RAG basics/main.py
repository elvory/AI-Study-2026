documents = [
    "Python是一种高级编程语言。",
    "PyTorch是一个深度学习框架。",
    "Transformer是一种基于注意力机制的模型架构。",
    "RAG的全称是Retrieval-Augmented Generation（检索增强生成），通过检索外部知识增强大语言模型的回答。",
    "FAISS是一个高效的向量相似度检索库。"
]

query = "Docker"
question = "什么是Docker？"

print("Python" in "Python是一种编程语言")

# 检索(Retrieval)
retrieved_docs = []

for doc in documents:
    if query in doc:
        retrieved_docs.append(doc)

print(retrieved_docs)

if not retrieved_docs:
    print("知识库中没有相关资料，无法回答。")
    exit()

# 增强(Augmentation)
#join()用于将多个字符串拼接成一个字符串
context = "\n".join(retrieved_docs)

print(context)
print(type(context))


# f-string（格式化字符串）

prompt = f"""
请根据以下参考资料回答用户问题。
如果资料不足，请回答不知道。

参考资料：
{context}

用户问题：
{question}
"""

print(prompt)


# 生成(Generation)
import torch
from transformers import AutoModelForCausalLM
from transformers import AutoTokenizer

model_path = r"D:\AI-models\Qwen2.5-0.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_path)

model = AutoModelForCausalLM.from_pretrained(
    model_path,
    dtype=torch.float16
).to("cuda")

model.eval()


# Tokenizer 编码
messages = [
    {"role": "system",
     "content": "你是一个知识库问答助手。"
    },
    {"role": "user",
     "content": prompt
    }
]

chat_text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

inputs = tokenizer(
    chat_text,
    return_tensors="pt",
    add_special_tokens=False
).to("cuda")

print(inputs["input_ids"].shape)

# LLM生成
with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=256,
        do_sample=False
    )

# 解码(Decode)
input_length = inputs["input_ids"].shape[1]
new_tokens = outputs[0][input_length:]

answer = tokenizer.decode(
    new_tokens,
    skip_special_tokens=True
)

print("AI回答：", answer)
