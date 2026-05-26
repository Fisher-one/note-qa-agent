import sys
sys.path.append(".")
import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import json

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

# 测试结构化输出：让模型返回 JSON
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system="你是笔记问答助手，必须用 JSON 格式回答，不要输出任何其他内容。",
    messages=[
        {
            "role": "user",
            "content": """根据以下笔记回答问题，用JSON格式返回。

            笔记内容：
            RAG是检索增强生成技术，主要由索引、检索、生成三个部分组成。

            问题：RAG由哪几部分组成？

            返回格式：
            {
                "answer": "直接回答",
                "source": "来源说明",
                "confidence": "high/medium/low"
            }"""
        }
    ]
)

# 解析 JSON
text = response.content[0].text
print("原始输出：", text)

try:
    text = response.content[0].text
    # 去掉 ```json 和 ``` 标记
    text = text.strip().removeprefix("```json").removesuffix("```").strip()
    result = json.loads(text)
    print("\n解析成功：")
    print("回答：", result["answer"])
    print("来源：", result["source"])
    print("置信度：", result["confidence"])
except json.JSONDecodeError:
    print("JSON 解析失败，模型没有严格按格式输出")