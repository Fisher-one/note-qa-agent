from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import os

COLLECTION_NAME = "notes"
VECTOR_SIZE = 384

class VectorStore:
    def __init__(self, path: str = "./qdrant_data"):
        # 磁盘持久化，程序重启数据不丢
        self.client = QdrantClient(path=path)
        # 加载 embedding 模型到内存里。
        self.model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
        self._ensure_collection()

    def _ensure_collection(self):
        # 集合不存在才创建，避免重复创建报错
        existing = [c.name for c in self.client.get_collections().collections]
        if COLLECTION_NAME not in existing:
            self.client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
            )
            print(f"集合 '{COLLECTION_NAME}' 创建成功")
        else:
            print(f"集合 '{COLLECTION_NAME}' 已存在，跳过创建")

    def add_texts(self, texts: list[str]):
        # 获取当前最大 id，避免覆盖已有数据
        count = self.client.count(collection_name=COLLECTION_NAME).count
        vectors = self.model.encode(texts)
        points = [
            PointStruct(
                id=count + i,
                vector=vectors[i].tolist(),
                payload={"text": texts[i]}
            )
            for i in range(len(texts))
        ]
        self.client.upsert(collection_name=COLLECTION_NAME, points=points)
        print(f"写入 {len(points)} 条，当前总量：{count + len(points)}")

    def search(self, query: str, limit: int = 3) -> list[str]:
        query_vector = self.model.encode(query).tolist()
        results = self.client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=limit,
        ).points
        return [r.payload["text"] for r in results]