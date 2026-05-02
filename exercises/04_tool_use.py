from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

# 定义多个工具
tools = [
    {
        "name": "get_weather",
        "description": "获取指定城市的实时天气信息",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名称，如：北京、上海"}
            },
            "required": ["city"]
        }
    },
    {
        "name": "calculate",
        "description": "执行数学计算，支持加减乘除",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {"type": "string", "description": "数学表达式，如：1 + 2 * 3"}
            },
            "required": ["expression"]
        }
    },
    {
        "name": "search_note",
        "description": "在用户的笔记库中搜索相关内容",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "搜索关键词"}
            },
            "required": ["query"]
        }
    }
]

# 模拟工具执行
def execute_tool(name, inputs):
    if name == "get_weather":
        return f"{inputs['city']}今天晴天，气温 25°C"
    elif name == "calculate":
        try:
            result = eval(inputs["expression"])
            return f"计算结果：{result}"
        except:
            return "计算失败，请检查表达式"
    elif name == "search_note":
        return f"找到相关笔记：'{inputs['query']}' 相关内容 - RAG是检索增强生成技术"

# 健壮的 Agent Loop
def run_agent(user_message):
    messages = [{"role": "user", "content": user_message}]
    print(f"用户：{user_message}\n")

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        print(f"stop_reason: {response.stop_reason}")

        if response.stop_reason == "end_turn":
            for block in response.content:
                if block.type == "text":
                    print(f"\nAI：{block.text}")
            break

        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"调用工具：{block.name}，参数：{block.input}")
                    result = execute_tool(block.name, block.input)
                    print(f"工具返回：{result}")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages.append({"role": "user", "content": tool_results})

# 分别测试三个问题
print("=" * 40)
run_agent("上海天气怎么样？")

print("=" * 40)
run_agent("1234 * 5678 等于多少？")

print("=" * 40)
run_agent("我的笔记里有关于RAG的内容吗？")
