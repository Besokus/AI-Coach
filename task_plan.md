# 后端架构设计与文档沉淀任务计划

## 目标

当前阶段只进行后端框架、架构设计、技术选型、业务设计、并发设计、分布式设计和长期技术文档沉淀，不进入具体业务函数实现。

所有计划、发现和进展记录都限定在后端项目目录：

```text
04_后端API/monorepo-main算法业务api库
```

## 当前状态

```text
当前阶段：阶段九 - 项目理解与面试讲解指南
总体状态：阶段一到阶段九已完成，当前已经形成后端架构、技术选型、业务设计、数据设计、接口事件、可靠性和讲解路线文档体系；下一步可进入接口契约、DTO、事件模型和抽象接口骨架设计，不进入完整业务函数实现
```

## 阶段规划

### 阶段一：框架和设计固化

状态：已完成主体

已完成内容：

- 后端项目级 `AGENTS.md`。
- `docs/后端整体框架与分布式设计.md`。
- `docs/后端实施计划.md`。
- Python 后端模块骨架说明。
- Go 实时接入服务预留说明。

### 阶段二：文件化计划流程

状态：已完成

目标：

- 创建 `task_plan.md`。
- 创建 `findings.md`。
- 创建 `progress.md`。
- 将 planning-with-files 工作流写入 `AGENTS.md`。
- 后续所有架构工作通过文件持续记录。
- 将“当前阶段不做具体业务实现，但允许用代码骨架表达架构设计”的约束写入 `AGENTS.md`。

验收标准：

- 三个计划文件存在于后端项目根目录。
- `AGENTS.md` 明确要求维护这些文件。
- `progress.md` 记录本次初始化过程。

### 阶段三：架构设计文档体系拆分

状态：已完成

目标：

- 创建 `docs/architecture/`。
- 拆分服务边界、模块边界、数据流和部署演进文档。
- 说明 Go、Python、消息队列、数据库在整体架构中的边界。

建议产物：

- `docs/architecture/后端服务拆分设计.md`
- `docs/architecture/核心业务数据流设计.md`
- `docs/architecture/本地部署与后续演进设计.md`

已完成产物：

- `docs/architecture/后端服务拆分设计.md`
- `docs/architecture/核心业务数据流设计.md`
- `docs/architecture/本地部署与后续演进设计.md`

### 阶段四：技术选型和 ADR 决策记录

状态：已完成

目标：

- 创建 `docs/decisions/`。
- 使用 ADR 记录关键技术决策。
- 每个决策说明背景、候选方案、取舍、结论、风险和验证方式。

建议产物：

- `docs/decisions/ADR-0001-使用-Go-作为实时接入层.md`
- `docs/decisions/ADR-0002-使用-Python-承载业务与AI中台.md`
- `docs/decisions/ADR-0003-使用-TimescaleDB-存储运动时序数据.md`
- `docs/decisions/ADR-0004-使用-Kafka-作为事件总线.md`

已完成产物：

- `docs/decisions/ADR-0001-使用-Go-作为实时接入层.md`
- `docs/decisions/ADR-0002-使用-Python-承载业务与AI中台.md`
- `docs/decisions/ADR-0003-使用-TimescaleDB-存储运动时序数据.md`
- `docs/decisions/ADR-0004-使用-Kafka-作为事件总线.md`

### 阶段五：业务域设计文档

状态：已完成

目标：

- 创建 `docs/modules/`。
- 按业务域沉淀模块设计。
- 明确每个模块的职责、边界、核心实体、状态机、接口和事件。

建议产物：

- `docs/modules/用户与权限模块设计.md`
- `docs/modules/设备接入与设备管理模块设计.md`
- `docs/modules/训练计划与训练会话模块设计.md`
- `docs/modules/运动指标与时序数据模块设计.md`
- `docs/modules/AI教练与RAG模块设计.md`
- `docs/modules/SmartForm集成模块设计.md`

已完成产物：

- `docs/modules/用户与权限模块设计.md`
- `docs/modules/设备接入与设备管理模块设计.md`
- `docs/modules/训练计划与训练会话模块设计.md`
- `docs/modules/运动指标与时序数据模块设计.md`
- `docs/modules/AI教练与RAG模块设计.md`
- `docs/modules/SmartForm集成模块设计.md`

### 阶段六：数据设计文档

状态：已完成

目标：

- 创建 `docs/data-design/`。
- 设计业务库、时序库、向量库、对象存储和数据生命周期。

建议产物：

- `docs/data-design/业务数据库设计.md`
- `docs/data-design/时序数据库设计.md`
- `docs/data-design/向量知识库设计.md`
- `docs/data-design/数据冷热分层与保留策略.md`

已完成产物：

- `docs/data-design/业务数据库设计.md`
- `docs/data-design/时序数据库设计.md`
- `docs/data-design/向量知识库设计.md`
- `docs/data-design/数据冷热分层与保留策略.md`

### 阶段七：接口与事件设计文档

状态：已完成

目标：

- 创建 `docs/api-events/`。
- 设计 REST API、WebSocket、MQTT、内部事件和 Topic。

建议产物：

- `docs/api-events/REST接口设计规范.md`
- `docs/api-events/实时通信接口设计.md`
- `docs/api-events/内部事件与Topic设计.md`

已完成产物：

- `docs/api-events/REST接口设计规范.md`
- `docs/api-events/实时通信接口设计.md`
- `docs/api-events/内部事件与Topic设计.md`

### 阶段八：并发与分布式可靠性设计

状态：已完成

目标：

- 创建 `docs/reliability/`。
- 系统化设计并发、削峰、限流、幂等、重试、死信、补偿、降级和可观测性。

建议产物：

- `docs/reliability/并发接入与削峰设计.md`
- `docs/reliability/幂等重试与死信设计.md`
- `docs/reliability/熔断降级与超时设计.md`
- `docs/reliability/可观测性与故障排查设计.md`

已完成产物：

- `docs/reliability/并发接入与削峰设计.md`
- `docs/reliability/幂等重试与死信设计.md`
- `docs/reliability/熔断降级与超时设计.md`
- `docs/reliability/可观测性与故障排查设计.md`

### 阶段九：项目理解与面试讲解指南

状态：已完成

目标：

- 创建一份总览文档，帮助完整理解 AI 教练后端项目。
- 将业务背景、技术选型、架构设计、数据设计、接口事件、可靠性和常见追问串成一条可讲述路线。
- 明确面试官细问时应如何从业务约束推导技术方案。

建议产物：

- `docs/后端架构学习路线与面试讲解指南.md`

已完成产物：

- `docs/后端架构学习路线与面试讲解指南.md`

### 阶段十：接口契约与架构骨架设计

状态：待开始

目标：

- 在不实现完整业务函数的前提下，用代码骨架表达后端设计。
- 补充 REST DTO、内部命令、查询对象、事件模型和依赖抽象。
- 让架构文档能映射到具体目录、类、接口和调用边界。

建议产物：

- `backend/app/shared/events/`：统一事件信封和事件类型骨架。
- `backend/app/shared/contracts/`：MessageBus、TimeSeriesWriter、VectorStore、LLMGateway、SmartFormClient 等抽象接口。
- `backend/app/modules/*/schemas.py` 或等价目录：模块 DTO / Command / Query 骨架。
- `services/go-realtime-gateway/`：Go 实时网关接口契约说明或占位骨架。

### 阶段十前置：上下文管理规则固化

状态：已完成

目标：

- 明确本项目作为长期执行的 AI Agent 后端项目时应使用哪些 skills 管理上下文。
- 避免上下文压缩、会话中断或长任务切换导致项目阶段、设计边界、文件路径和面试口径丢失。
- 将 skills 触发规则、上下文恢复规则、压缩保护清单和读取策略写入 `AGENTS.md`。

已完成产物：

- `AGENTS.md`：新增 `Skills 与上下文管理规则` 章节。

## 当前决策

- 后端设计沉淀优先，不进入具体业务函数实现。
- 所有新增后端文档放在后端项目目录内。
- 后端文档、提交信息、变更说明默认使用中文。
- 通过 `task_plan.md`、`findings.md`、`progress.md` 记录后端开发和设计流程。
- 长期任务默认使用 `planning-with-files`、`filesystem-context`、`context-compression`、`context-optimization` 管理上下文。

## 错误记录

| 时间 | 错误 | 影响 | 处理 |
| --- | --- | --- | --- |
| 2026-04-25 | 当前目录不是 git 仓库 | 无法执行 git 提交 | 记录限制，后续若初始化 git 再提交 |
| 2026-04-25 | 当前环境无 `python` / `py` 命令 | 无法运行 Python 编译检查 | 记录限制，后续在有 Python 环境执行 |
