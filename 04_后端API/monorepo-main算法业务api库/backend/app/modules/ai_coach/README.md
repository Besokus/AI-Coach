# ai_coach 模块

## 职责

- AI 教练问答。
- 单次训练报告生成。
- 周报和月报生成。
- 大模型网关。
- Prompt 模板管理。
- 用户训练上下文聚合。
- 输出安全过滤。

## 技术选型

- Python：AI 应用生态成熟。
- FastAPI / Worker：支持同步 API 和异步报告任务。
- LangChain / LlamaIndex：RAG 和 Agent 编排。
- Redis：上下文缓存、限流和结果缓存。
- SSE / WebSocket：流式输出。

## 为什么这样选

AI Coach 的核心复杂度在上下文构造、RAG、Prompt、模型调用和输出治理。Python 生态更成熟，能降低实现成本，提高迭代速度。

## 核心数据

- `coach_conversations`
- `coach_messages`
- `coach_reports`
- `prompt_templates`
- `llm_call_logs`

## 事件

- `ai.report.requested`
- `ai.report.generated`
- `ai.report.failed`
- `ai.chat.requested`

## 分布式注意事项

- 大模型调用必须设置超时。
- LLM 失败时返回基础模板报告或结构化摘要。
- 实时训练反馈不能强依赖 LLM。
- Prompt 模板需要版本化。
- RAG 回答应记录引用来源。
- 高风险健康建议必须走安全过滤。
