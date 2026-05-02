from dotenv import load_dotenv
load_dotenv()

import anthropic
import os

load_dotenv(override=True)

print("读到的key:", os.environ.get("ANTHROPIC_API_KEY"))
print("读到的url:", os.environ.get("ANTHROPIC_BASE_URL"))

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

# 对话历史，手动维护
messages = []

print("开始对话（输入 quit 退出）\n")

while True:
    user_input = input("你：")
    if user_input == "quit":
        break

    # 把用户输入加进历史
    messages.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=messages,  # 每次把完整历史传进去
    )

    assistant_reply = response.content[0].text

    # 把模型回复也加进历史
    messages.append({"role": "assistant", "content": assistant_reply})

    print(f"AI：{assistant_reply}")
    print(f"（tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out）\n")