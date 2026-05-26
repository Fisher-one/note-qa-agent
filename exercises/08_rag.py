import sys
sys.path.append(".")
import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from src.vector_store import VectorStore
from src.document_loader import load_notes

# 重置向量库
import shutil
if os.path.exists("./qdrant_data"):
    shutil.rmtree("./qdrant_data")
    print("已清空旧数据")

vs = VectorStore()

# 加载并写入笔记
print("\n加载笔记文件...")
chunks = load_notes("./data/notes")
print(f"共 {len(chunks)} 个块\n")

vs.add_texts(chunks)

# 测试搜索
print("\n--- 搜索测试 ---")
queries = ["RAG是什么", "Agent怎么工作", "什么是工具调用"]
for q in queries:
    results = vs.search(q, limit=2)
    print(f"\n查询：{q}")
    for r in results:
        print(f"  → {r[:80]}...")