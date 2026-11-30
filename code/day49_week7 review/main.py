import torch
import torch.nn as nn

# 练习1：Embedding 独立复写
review_token_ids = torch.tensor([10, 25, 36])

# 创建 Embedding 层
review_embedding = nn.Embedding(num_embeddings=1000,embedding_dim=128)

# 将 Token ID 转换为向量
review_vectors = review_embedding(review_token_ids)

# 输出张量及其形状
print(review_vectors)

print(review_vectors.shape)



# 练习2：Cosine Similarity
import torch.nn.functional as F

review_vec_a = torch.tensor([1.0, 0.0])
review_vec_b = torch.tensor([0.8, 0.6])
review_vec_c = torch.tensor([0.0, 1.0])

review_sim_ab = F.cosine_similarity(
    review_vec_a,
    review_vec_b,
    dim=0
)

review_sim_ac = F.cosine_similarity(
    review_vec_a,
    review_vec_c,
    dim=0
)

print(review_sim_ab)
print(review_sim_ac)





# 练习3：Top-K 向量检索

review_scores = torch.tensor([
    0.65, 0.92, 0.31, 0.87, 0.76
])

review_k = 2

review_top_values,review_top_indices = torch.topk(
    review_scores,
    review_k
)

print(review_top_values)
print(review_top_indices)







# 练习4：Scaled Dot-Product Attention

# Query
review_query = torch.tensor([1.0, 0.0])

# Key
review_keys = torch.tensor([
    [1.0, 0.0],
    [0.0, 1.0],
    [0.6, 0.8]
])

# Value
review_values = torch.tensor([
    [10.0, 0.0],
    [0.0, 20.0],
    [6.0, 8.0]
])


# Step 1：计算注意力分数
review_attention_scores = review_query @ review_keys.T

print(review_attention_scores)


# Step 2：缩放注意力分数
review_key_dim = review_keys.shape[-1]
review_scaled_scores = review_attention_scores / (review_key_dim**0.5)

print(review_scaled_scores)


# Step 3：计算注意力权重
review_attention_weights = torch.softmax(
    review_scaled_scores,
    dim=0
)
print(review_attention_weights)


# Step 4：与 Value 加权求和
review_attention_output = review_attention_weights @ review_values

print(review_attention_output)
print(review_attention_output.shape)






# 练习5：LLM Token Sampling

review_logits = torch.tensor([
    2.0, 4.0, 1.0, 3.0, 0.5
])

review_temperature = 0.7
review_sampling_k = 3


# Step 1：Temperature 调节
review_adjusted_logits = review_logits / review_temperature


# Step 2：Softmax 概率转换
review_sampling_probs = torch.softmax(
    review_adjusted_logits,
    dim=0
)
print(review_sampling_probs)


# Step 3：Top-K 筛选
review_candidate_probs, review_candidate_indices = torch.topk(
    review_sampling_probs,
    review_sampling_k
)
print(review_candidate_probs)
print(review_candidate_indices)


# Step 4：重新归一化
review_normalized_probs = review_candidate_probs / review_candidate_probs.sum()

print(review_normalized_probs)


# Step 5：随机采样
review_sampled_index = torch.multinomial(review_normalized_probs,num_samples=1)
print(review_sampled_index)


# Step 6：获取原始 Token ID
review_generated_token_id = review_candidate_indices[review_sampled_index]

print(review_generated_token_id.item())



# 练习6：本地 LLM 推理

from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

review_model_path = r"D:\AI-models\Qwen2.5-0.5B-Instruct"

# 加载 Tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    review_model_path,
    local_files_only=True
)

# 加载 Model
model = AutoModelForCausalLM.from_pretrained(
    review_model_path,
    dtype=torch.float16,
    local_files_only=True
)

# 将模型移动到 GPU
model = model.to("cuda")

# 切换到评估模式
model.eval()


# Step 2：构建对话消息
review_messages = [
    {
        "role":"system",
        "content" : "你是一名 Python 编程老师。"
    },
    {
        "role" : "user",
        "content" : "请解释什么是二叉树。"
    }
]

# 应用 Chat Template
review_prompt_text = tokenizer.     apply_chat_template(
        review_messages,
        tokenize=False,
        add_generation_prompt=True
    )

print(review_prompt_text)


# Step 3：Tokenizer 编码与设备转换
review_model_inputs = tokenizer(
    review_prompt_text,
    return_tensors="pt",
    add_special_tokens=False
).to(model.device)

print(review_model_inputs["input_ids"].shape)
print(review_model_inputs["input_ids"].device)


# Step 4：模型推理与文本生成
with torch.no_grad():
    review_generated_ids = model.generate(
        **review_model_inputs,
        max_new_tokens=256,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.9
    )
print(review_generated_ids)
print(review_generated_ids.shape)


# Step 5：提取新生成的 Token
# 获取原始输入长度
review_input_length = review_model_inputs["input_ids"].shape[1]
# 使用张量切片提取新 Token
review_new_token_ids = review_generated_ids[:,review_input_length:]

print(review_new_token_ids)
print(review_new_token_ids.shape)


# Step 6：Decode 解码输出
review_response_text = tokenizer.decode(
        review_new_token_ids[0],
        skip_special_tokens=True
    )

print("AI 回答：", review_response_text)
