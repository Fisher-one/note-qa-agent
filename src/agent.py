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

MAX_MESSAGES = 10  # 超过这个数量触发压缩

def compress_history(messages: list) -> list:
    if len(messages) <= MAX_MESSAGES:
        return messages

    # 保留最近6条，把更早的压缩成摘要
    old_messages = messages[:-6]
    recent_messages = messages[-6:]

    print(f"[context] 压缩 {len(old_messages)} 条历史消息...")

    summary_response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": f"用3句话总结以下对话的关键信息，只保留重要事实：\n\n{str(old_messages)}"
            }
        ]
    )
    summary = ""
    for block in summary_response.content:
        if block.type == "text":
            summary = block.text
            break

    # 用摘要替换旧消息
    compressed = [
        {"role": "user", "content": f"[对话摘要] {summary}"},
        {"role": "assistant", "content": "好的，我已了解之前的对话内容。"},
    ] + recent_messages

    print(f"[context] 压缩完成，消息数：{len(messages)} → {len(compressed)}")
    return compressed

def run_agent(user_message: str, messages: list) -> tuple[str, list]:
    messages.append({"role": "user", "content": user_message})
    messages = compress_history(messages)

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        print(f"[token] input: {response.usage.input_tokens}, output: {response.usage.output_tokens}")

        if response.stop_reason == "end_turn":
            reply_text = ""
            for block in response.content:
                if block.type == "text":
                    reply_text = block.text
                    break 
            messages.append({"role": "assistant", "content": reply_text})
            return reply_text, messages
        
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
    conversation_history = []
    while True:
        user_input = input("你：")
        if user_input == "quit":
            break
        reply, conversation_history = run_agent(user_input, conversation_history)
        print(f"AI：{reply}\n")