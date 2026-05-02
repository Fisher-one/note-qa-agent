from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import os
from src.tools import TOOLS, execute_tool
from src.prompts import SYSTEM_PROMPT

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

def run_agent(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            for block in response.content:
                if block.type == "text":
                    return block.text

        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"[Agent] 调用工具：{block.name}，参数：{block.input}")
                    result = execute_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages.append({"role": "user", "content": tool_results})

if __name__ == "__main__":
    print("笔记问答助手启动（输入 quit 退出）\n")
    while True:
        user_input = input("你：")
        if user_input == "quit":
            break
        reply = run_agent(user_input)
        print(f"AI：{reply}\n")