import sys
sys.path.append(".")

from src.vector_store import VectorStore

vs = VectorStore()

# 只有第一次运行才写入
count = vs.client.count(collection_name="notes").count
if count == 0:
    print("首次运行，写入数据...")
    vs.add_texts([
        "RAG是检索增强生成技术，通过检索相关文档让模型回答更准确。",
        "向量数据库专门用于存储和检索高维向量数据。",
        "Embedding是将文本转换为数字向量的技术。",
        "Agent Loop是AI Agent的核心机制，通过while循环不断调用模型。",
        "Tool Use允许模型调用外部工具，通过stop_reason判断是否需要执行工具。",
        "FastAPI是Python的高性能Web框架，适合快速构建API服务。",
    ])
else:
    print(f"数据已存在，共 {count} 条，跳过写入")

# 搜索测试
queries = ["什么是RAG", "Agent怎么工作", "如何构建API"]
for q in queries:
    results = vs.search(q, limit=2)
    print(f"\n查询：{q}")
    for r in results:
        print(f"  → {r}")