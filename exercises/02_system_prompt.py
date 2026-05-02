from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

messages = []

print("开始对话（输入 quit 退出）\n")

while True:
    user_input = input("你：")
    if user_input == "quit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="你是一个专门帮助 Go 开发者学习 AI 开发的助手。回答要简洁，多用代码举例。",
        messages=messages,
    )
    print(response) 

    assistant_reply = response.content[0].text
    messages.append({"role": "assistant", "content": assistant_reply})

    print(f"AI：{assistant_reply}\n")