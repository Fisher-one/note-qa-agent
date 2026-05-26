from dotenv import load_dotenv
load_dotenv(override=True)

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# 1. 加载本地 embedding 模型（第一次运行会自动下载，约 100MB）
print("加载 embedding 模型...")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# 2. 准备笔记数据
notes = [
    "RAG是检索增强生成技术，通过在回答问题前先检索相关文档，让模型回答更准确。",
    "向量数据库专门用于存储和检索高维向量数据，常用于语义搜索场景。",
    "Embedding是将文本转换为数字向量的技术，语义相似的文本向量距离更近。",
    "Agent Loop是AI Agent的核心机制，通过while循环不断调用模型直到任务完成。",
    "Tool Use允许模型调用外部工具，通过stop_reason判断是否需要执行工具。",
    "Python的venv是虚拟环境工具，用于隔离不同项目的依赖包。",
    "FastAPI是Python的高性能Web框架，适合快速构建API服务。",
]

# 3. 把笔记转成向量
print("生成 embedding 向量...")
vectors = model.encode(notes)
print(f"向量维度：{vectors.shape}")  # 应该是 (7, 384)

# 4. 启动内存版 Qdrant（不需要安装服务，直接用）
client = QdrantClient(":memory:")

# 5. 创建集合
client.create_collection(
    collection_name="notes",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

# 6. 写入向量
points = [
    PointStruct(id=i, vector=vectors[i].tolist(), payload={"text": notes[i]})
    for i in range(len(notes))
]
client.upsert(collection_name="notes", points=points)
print(f"已写入 {len(points)} 条笔记\n")

# 7. 搜索测试
queries = ["什么是RAG？", "怎么存储向量？", "Agent怎么工作的？"]

for query in queries:
    query_vector = model.encode(query).tolist()
    results = client.query_points(
        collection_name="notes",
        query=query_vector,
        limit=2,
    ).points
    print(f"查询：{query}")
    for r in results:
        print(f"  相似度：{r.score:.3f} | {r.payload['text']}")
    print()