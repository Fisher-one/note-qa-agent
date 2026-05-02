# Note QA Agent

基于 Claude API 构建的智能笔记问答工具，输入问题自动检索笔记库并回答。

## 技术栈
- Claude API (claude-sonnet-4-6)
- RAG (Retrieval-Augmented Generation)
- Qdrant 向量数据库
- FastAPI
- Python

## 进度
- [x] Agent Loop
- [x] Tool Use
- [ ] Embedding + 向量搜索 (Day 6-7)
- [ ] RAG 接入 (Day 8)
- [ ] FastAPI 服务化 (Day 14)

## Quick Start
```bash
git clone https://github.com/你的用户名/note-qa-agent
cd note-qa-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # 填入你的 API Key
python -m src.agent
```
