import os
import re

def load_notes(notes_dir: str = "./data/notes") -> list[str]:
    chunks = []
    for filename in os.listdir(notes_dir):
        if filename.endswith(".md") or filename.endswith(".txt"):
            filepath = os.path.join(notes_dir, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
            file_chunks = chunk_text(text, chunk_size=200, overlap=50)
            chunks.extend(file_chunks)
            print(f"  {filename}: {len(file_chunks)} 块")
    return chunks

def chunk_text(text: str, chunk_size: int = 200, overlap: int = 50) -> list[str]:
    # 先按段落切分
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    
    chunks = []
    current_chunk = ""
    
    for para in paragraphs:
        # 如果加上这段还没超过 chunk_size，继续拼
        if len(current_chunk) + len(para) <= chunk_size:
            current_chunk += para + "\n"
        else:
            # 超了，保存当前块
            if current_chunk:
                chunks.append(current_chunk.strip())
            # 新块从 overlap 字符前开始
            current_chunk = current_chunk[-overlap:] + para + "\n"
    
    if current_chunk.strip():
        chunks.append(current_chunk.strip())
    
    return chunks