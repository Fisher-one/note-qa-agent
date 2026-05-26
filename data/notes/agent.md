# AI Agent

AI Agent是一种能够自主完成任务的AI系统，它可以感知环境、做出决策并采取行动。

## Agent Loop
Agent的核心是一个循环机制。模型接收输入后判断是否需要使用工具，如果需要就调用工具并获取结果，然后继续思考，直到任务完成为止。这个循环通过stop_reason来控制，当stop_reason是tool_use时继续循环，当是end_turn时退出。

## Tool Use
工具调用是Agent的核心能力。通过定义工具的名称、描述和参数schema，模型可以自主判断何时调用哪个工具。工具的description质量直接决定模型调用的准确率。

## Multi-Agent
多Agent系统由多个Agent协作完成复杂任务。通常有一个Orchestrator负责任务规划和分发，多个Worker Agent负责执行具体任务。