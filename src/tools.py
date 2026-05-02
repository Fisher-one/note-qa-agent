TOOLS = [
    {
        "name":"search_notes",
        "description": "在用户的笔记库中搜索与问题相关的内容，当用户询问任何知识性问题时使用",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "搜索关键词，尽量简洁精准"
                }
            },
            "required": ["query"]
        }
    }
]

# 工具执行（现在先用假数据，Day 8 换成真实 RAG）
def execute_tool(name, inputs):
    if name == "search_notes":
        return search_notes(inputs["query"])

def search_notes(query):
    # 占位函数，后面替换成真实向量搜索
    return f"[占位] 搜索'{query}'，Day 8 接入真实 RAG 后替换"