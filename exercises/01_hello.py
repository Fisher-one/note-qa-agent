from dotenv import load_dotenv
load_dotenv()  # 加在文件最顶部

import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "用一句话解释什么是向量数据库。"}
    ]
)

# 打印回复文本
print(message.content[0].text)

# 打印完整结构，今天必须亲眼看一次
print("\n--- response 结构 ---")
print("model:", message.model)
print("stop_reason:", message.stop_reason)
print("input_tokens:", message.usage.input_tokens)
print("output_tokens:", message.usage.output_tokens)