from dotenv import load_dotenv
load_dotenv(override=True)

import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
    base_url = os.environ.get("ANTHROPIC_BASE_URL"),
)

# 定义工具
tools = [{
    "name": "the_number",           # 模型用这个识别调哪个工具
    "description": "获取这个数字的平方",  # 模型靠这个判断什么时候该用
    "input_schema": {          # 告诉模型要传什么参数
        "type": "object",
        "properties": { 
            "number":{
                "type":"number",
                "description":"获取数字",
            },
        },
        "required":["number"],
    },
}]

# 定义请求方法
def run_agent(user_message):
    messages = [{"role":"user","content":user_message}]
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            system="请只返回纯文本，不要使用 Markdown 格式",
            messages=messages,
        )
        if response.stop_reason == "end_turn":
            find_reply = response.content[0].text
            print(f"\nAI:{find_reply}")
            break

        if response.stop_reason == "tool_use":
             # 第一步：把模型回复加入 messages

            # 各种调用
            messages.append({"role":"assistant","content":response.content})

            tool_block = next(b for b in response.content if b.type == "tool_use")
            tool_name = tool_block.name
            tool_input = tool_block.input


            # 第三步：执行工具
            number = tool_input["number"]
            result = number ** 2

            # 第四步：把工具结果加入 messages

            messages.append({
                "role":"user",
                "content":[{
                    "type":"tool_result",
                    "tool_use_id":tool_block.id,
                    "content":str(result)
                }]
            })

run_agent("帮我计算 5 的平方")        
