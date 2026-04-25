# AI 教练与 RAG 模块设计

## 1. 目标

AI 教练与 RAG 模块负责用户问答、训练报告、知识检索、Prompt 编排、LLM 调用和输出安全治理。它是智能体验的核心，但不能成为实时反馈链路的强依赖。

## 2. 模块边界

AI Coach 负责：

- AI 问答。
- 训练报告生成。
- 用户上下文聚合。
- Prompt 模板管理。
- LLM Gateway。
- 输出安全过滤。

RAG 负责：

- 文档上传。
- 文档解析。
- 切片。
- Embedding。
- 向量检索。
- 引用来源管理。

不负责：

- 高频设备数据接入。
- 原始时序数据扫描。
- 用户注册权限。
- 训练会话状态机。

## 3. 核心实体

```text
CoachConversation
CoachMessage
CoachReport
PromptTemplate
LLMCallLog
KnowledgeDocument
KnowledgeChunk
EmbeddingJob
RagQueryLog
```

## 4. 报告生成链路

```text
ai.report.requested
 -> 查询训练摘要
 -> 查询用户画像
 -> RAG 检索知识
 -> 构造 Prompt
 -> LLM 生成
 -> 安全过滤
 -> 保存报告
 -> notification.requested
```

## 5. 问答链路

```text
用户提问
 -> 鉴权
 -> 意图识别
 -> 上下文聚合
 -> RAG 检索
 -> LLM 流式输出
 -> 保存问答记录
```

## 6. 安全边界

- 不做医疗诊断。
- 高风险伤病建议必须保守。
- RAG 片段必须记录来源。
- Prompt 和模型版本必须记录。
- LLM 超时必须降级。
- 用户隐私不能进入不可信日志。

## 7. 分布式注意事项

- LLM 调用必须限流。
- 报告生成必须幂等。
- Embedding 任务必须幂等。
- 大模型失败不影响基础报告。
- AI 服务应独立熔断，避免影响核心业务 API。

## 8. 当前阶段允许的代码骨架

- `LLMGateway` 抽象接口。
- `VectorStore` 抽象接口。
- `CoachContext` DTO。
- `ReportGenerationCommand` 事件模型。
- Prompt 模板目录结构说明。

不实现真实大模型调用、真实向量库写入和真实文档解析。
