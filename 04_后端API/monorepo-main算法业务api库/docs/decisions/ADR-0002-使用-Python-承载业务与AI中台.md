# ADR-0002 使用 Python 承载业务与 AI 中台

## 状态

已采纳。

## 背景

AI 教练系统不仅需要常规业务 API，还需要大模型、RAG、训练报告、数据分析、SmartForm 适配和异步任务。该类工作对开发效率、AI 生态、数据处理工具链和快速迭代能力要求较高。

Python 在 FastAPI、Pydantic、LangChain、LlamaIndex、Pandas、Polars、PyTorch、向量库客户端等方面生态成熟，适合承载业务和 AI 中台能力。

## 目标

- 用较高开发效率搭建业务 API 和 AI 能力。
- 方便对接大模型和向量检索。
- 支持训练报告、数据分析和异步任务。
- 与 Go 实时入口形成职责互补。

## 候选方案

### 方案 A：Python 承载业务 API、AI Coach、RAG 和 Worker

优点：

- AI/RAG 生态成熟。
- FastAPI 适合接口契约表达。
- 数据分析工具丰富。
- 适合快速迭代业务模型和报告逻辑。

缺点：

- 不适合独立承担大量设备长连接和高频入口。
- CPU 密集型实时计算需要谨慎处理。
- 需要通过 Worker、队列和数据库减轻同步 API 压力。

### 方案 B：Go 承载全部后端能力

优点：

- 性能和部署稳定性好。
- 单语言技术栈。

缺点：

- AI/RAG 和数据分析生态弱于 Python。
- Prompt、模型、知识库编排效率低。
- 业务探索阶段迭代成本更高。

### 方案 C：Java / Kotlin 承载业务，Python 单独承载 AI

优点：

- 企业级业务能力成熟。
- AI 与业务隔离。

缺点：

- 当前项目复杂度和团队成本上升。
- 多语言数量进一步增加。
- 对当前阶段不是最小合理方案。

## 最终决策

采用方案 A：使用 Python 承载业务 API、AI Coach、RAG、报告生成、SmartForm 适配和异步任务。

Python 服务主要拆为：

```text
python-api
python-worker
python-ai-coach
```

## 影响范围

- Python API 负责业务同步入口。
- Python Worker 负责异步处理和批量写入。
- Python AI Coach 负责 LLM、RAG、Prompt 和报告。
- 高频设备入口由 Go 承载，不由 Python API 承载。

## 风险

| 风险 | 处理 |
| --- | --- |
| Python 同步 API 被慢任务阻塞 | 报告生成、数据处理、外部同步全部异步化 |
| AI 调用慢或失败 | 超时、熔断、降级、基础报告兜底 |
| 数据分析拉取过多原始数据 | 先生成结构化摘要和聚合指标 |
| 单体膨胀 | 用模块边界、README 和后续服务拆分约束 |

## 验证方式

当前阶段：

- 检查 `backend/app/modules` 是否按业务域拆分。
- 检查文档是否定义 Python 和 Go 的职责边界。

后续实现阶段：

- API 编译检查。
- Worker 消费模拟事件。
- AI Coach 超时和兜底测试。
- 报告生成链路异步验证。

## 后续演进

- 当前先保留 Python 模块化边界。
- 当 AI 调用、RAG、报告生成压力变大时，独立部署 `python-ai-coach`。
- 当 Worker 消费压力变大时，独立扩展 Worker 消费组。
