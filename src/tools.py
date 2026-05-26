import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from src.vector_store import VectorStore

_vs = VectorStore()

TOOLS = [
    {
        "name": "search_notes",
        "description": "在笔记库中语义搜索相关内容，用于回答知识性问题。当不确定笔记里有没有相关内容时使用。",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "搜索关键词，尽量简洁精准，2-6个词最佳"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "search_notes_precise",
        "description": "在笔记库中精确搜索，返回更多结果。当第一次搜索结果不够充分，需要更多相关内容时使用。",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "搜索关键词"
                },
                "limit": {
                    "type": "integer",
                    "description": "返回结果数量，默认5，最多10",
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
    elif name == "search_notes_precise":
        limit = inputs.get("limit", 5)
        return search_notes(inputs["query"], limit=limit)

def search_notes(query, limit=3):
    results = _vs.search(query, limit=limit)
    if not results:
        return "笔记中没有找到相关内容"
    formatted = []
    for i, text in enumerate(results, 1):
        formatted.append(f"第{i}条笔记：\n{text}")
    return "\n\n---\n\n".join(formatted)