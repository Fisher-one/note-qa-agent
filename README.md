# Note QA Agent

基于 Claude API 构建的智能笔记问答工具，输入问题自动检索笔记库并回答。

# AI × Web3 权限边界练习助手

基于 Claude API 构建的 AI × Web3 概念学习工具。用户描述一个操作场景，助手分析「这步该谁做、为什么、用什么账户类型」，帮助训练对 AI × Web3 权限边界的判断力。

## 它解决什么学习问题

AI × Web3 新手容易搞混「哪些操作必须人工确认，哪些可以 Agent 自动执行」。光看定义记不住，需要反复用具体场景练习判断。这个工具就是用来做这个练习的。

## 用户如何交互

启动程序后，用自然语言描述一个操作场景，助手分析权限归属：

**输入示例：**

Agent 帮我把钱包里的 ETH 换成 USDC

**输出示例：**

该谁做：步骤一（路由决策）AI 辅助 + 用户确认；步骤二（签名）用户；步骤三（链上执行）合约自动
原因：私钥签名是资产控制核心，不能交给 AI；Session Key 可限定 Agent 只在授权范围内操作
推荐账户类型：智能账户（配置 Session Key，限定 DEX + 金额上限）

来源：通用知识

## AI 生成 vs 人工设计
| 部分 | 负责方 |
|------|--------|
| System prompt 设计（角色定位、回答格式） | 人工设计 |
| 回答内容（场景分析、风险判断） | Claude AI 生成 |
| RAG 检索策略（search_notes 调用逻辑） | 人工设计 |
| 知识库内容（后续导入的学习笔记） | 人工撰写后导入 |
## 限制与下一步
- 知识库目前为空，回答基于 Claude 通用知识，后续导入课程笔记后会更准确
- 暂不支持多轮追问同一场景
- 下一步：接入 Qdrant 向量搜索，把 AI × Web3 课程笔记导入知识库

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

## Quick Startv
```bash
git clone https://github.com/你的用户名/note-qa-agent
cd note-qa-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # 填入你的 API Key
python -m src.agent
```
