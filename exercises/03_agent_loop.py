from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

# 定义一个假工具：查天气
tools = [
    {
        "name": "get_weather",
        "description": "获取指定城市的天气",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "城市名称"
                }
            },
            "required": ["city"]
        }
    }
]

# 模拟工具执行（假数据）
def execute_tool(name, inputs):
    if name == "get_weather":
        return f"{inputs['city']}今天晴天，气温 25°C"

# Agent Loop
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
        
        # 模型说完了，退出循环
        if response.stop_reason == "end_turn":
            final_reply = response.content[0].text
            print(f"\nAI：{final_reply}")
            break
        
        # 模型要用工具
        if response.stop_reason == "tool_use":
            # 把模型回复加进历史
            messages.append({"role": "assistant", "content": response.content})
            
            # 找到工具调用块
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"调用工具：{block.name}，参数：{block.input}")
                    result = execute_tool(block.name, block.input)
                    print(f"工具返回：{result}\n")
                    
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            
            # 把工具结果加进历史
            messages.append({"role": "user", "content": tool_results})

run_agent("北京今天天气怎么样？")