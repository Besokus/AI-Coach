# 后端设计进展记录

## 2026-04-25

### 已完成

- 确认用户当前目标：只做后端框架、架构设计、技术选型、业务设计、并发和分布式方案沉淀，不进入具体业务函数实现。
- 新增后端项目级 `AGENTS.md`。
- 新增 `docs/后端整体框架与分布式设计.md`。
- 新增 `docs/后端实施计划.md`。
- 新增 Python 业务模块骨架目录 `backend/app/modules`。
- 新增 Go 实时网关预留目录 `services/go-realtime-gateway`。
- 将长期维护技术文档、架构决策记录和中文文档要求写入 `AGENTS.md`。
- 启用 `planning-with-files` 工作流。
- 创建 `task_plan.md`、`findings.md`、`progress.md`。

### 当前阶段

阶段二：文件化计划流程。

### 验证

- 已确认新增设计文件和模块骨架均位于后端项目目录下。
- 未能执行 Python 编译检查，因为当前环境无 `python` / `py` 命令。
- 未能执行 git 提交，因为当前目录不是 git 仓库。

### 下一步

- 更新 `AGENTS.md`，明确 `planning-with-files` 是后端长期开发流程的一部分。
- 创建 `docs/architecture/`、`docs/decisions/` 等文档目录。
- 优先补充 ADR 决策记录和架构拆分文档。

### 补充进展

- 已将 `planning-with-files` 工作流写入 `AGENTS.md`。
- 后续复杂后端任务需要先读取 `task_plan.md`、`findings.md`、`progress.md`。
- 后续架构、选型、业务、并发和分布式设计发现需要持续写入文件，不只保留在对话中。

### 提交记录

- 已创建 git 提交，提交信息为：`docs: 补充后端架构设计与流程记录`。
- 提交范围仅包含本次后端架构设计文档、模块骨架、Go 网关说明和文件化计划记录。
- 未提交移动端目录、旧后端代码、虚拟环境、根文档目录等未跟踪内容。

### 补充提交准备

- 用户已清理 `03_移动端App/`。
- 本次准备提交当前仓库剩余后端基线文件和 `06_文档资料/` 中的既有架构文档。
- 已检查暂存清单，未包含 `venv/`、`.env`、`__pycache__/` 或 `.pyc` 文件。
- 已创建 git 提交，提交信息为：`chore: 提交当前后端项目基线`。
- 提交正文使用中文详细说明提交范围、用途和排除项。

### 当前开发进度分析

- 当前仓库已经完成两类基线提交：后端架构设计与流程记录、现有后端项目基线。
- 当前开发阶段不是业务功能实现阶段，而是架构设计和技术文档沉淀阶段。
- 阶段一“框架和设计固化”已完成主体，包括总体架构、实施计划、模块骨架和 Go 网关说明。
- 阶段二“文件化计划流程”已完成，包括 `task_plan.md`、`findings.md`、`progress.md` 和 `AGENTS.md` 流程约束。
- 当前进入阶段三“架构设计文档体系拆分”，下一步应补充 `docs/architecture/`、`docs/decisions/`、`docs/modules/` 等文档体系。
- 已在 `AGENTS.md` 中补充当前阶段实现边界：不做具体业务实现，但允许用代码骨架、接口契约、DTO、事件模型、抽象接口和注释化示例表达架构设计、技术选型和方案。

### 阶段三执行记录

- 创建 `docs/architecture/后端服务拆分设计.md`，明确四个核心服务边界：Go 实时网关、Python API、Python Worker、Python AI Coach。
- 创建 `docs/architecture/核心业务数据流设计.md`，沉淀设备实时数据流、训练会话流、报告生成流、AI 问答流、RAG 知识库流、SmartForm 集成流和通知流。
- 创建 `docs/architecture/本地部署与后续演进设计.md`，明确当前非 Kubernetes 阶段的本地部署、配置、健康检查、日志策略和基础设施演进触发条件。
- 更新 `task_plan.md`，将阶段三标记为已完成。
- 更新 `findings.md`，记录阶段三形成的架构发现。

### 阶段四执行记录

- 创建 `docs/decisions/ADR-0001-使用-Go-作为实时接入层.md`，记录 Go 实时入口的背景、候选方案、决策、风险和验证方式。
- 创建 `docs/decisions/ADR-0002-使用-Python-承载业务与AI中台.md`，记录 Python 承载业务与 AI 中台的取舍。
- 创建 `docs/decisions/ADR-0003-使用-TimescaleDB-存储运动时序数据.md`，记录 TimescaleDB 作为长期时序数据选型的原因。
- 创建 `docs/decisions/ADR-0004-使用-Kafka-作为事件总线.md`，记录 Kafka 作为长期事件总线的决策和 Redis Stream 过渡策略。
- 更新 `task_plan.md`，将阶段四标记为已完成。
- 更新 `findings.md`，记录阶段四形成的技术决策发现。

### 阶段五执行记录

- 创建 `docs/modules/用户与权限模块设计.md`，明确用户、认证、RBAC、用户画像和审计边界。
- 创建 `docs/modules/设备接入与设备管理模块设计.md`，明确设备管理和 Go 实时入口的分工。
- 创建 `docs/modules/训练计划与训练会话模块设计.md`，明确训练状态机、核心实体和训练事件。
- 创建 `docs/modules/运动指标与时序数据模块设计.md`，明确指标类型、数据分层、写入链路和查询链路。
- 创建 `docs/modules/AI教练与RAG模块设计.md`，明确 AI Coach、RAG、报告生成和安全边界。
- 创建 `docs/modules/SmartForm集成模块设计.md`，明确 SmartForm 防腐层、Webhook、同步任务和字段映射版本化。
- 更新 `task_plan.md`，将阶段五标记为已完成。
- 更新 `findings.md`，记录阶段五形成的业务域发现。

### 阶段三到阶段五提交记录

- 已创建 git 提交，提交信息为：`docs: 沉淀后端架构决策与业务域设计`。
- 提交范围包括架构文档、ADR 决策记录、业务域设计文档、当前阶段实现边界和文件化计划记录。
- 本轮没有进入具体业务实现，没有改动后端运行逻辑。

### 阶段六执行记录

- 创建 `docs/data-design/业务数据库设计.md`，明确业务主库领域划分、核心表方向、事务边界、索引策略和幂等约束。
- 创建 `docs/data-design/时序数据库设计.md`，明确 TimescaleDB 选型、时序数据分层、写入链路、查询链路、聚合和保留策略。
- 创建 `docs/data-design/向量知识库设计.md`，明确 RAG 知识来源、文档入库流程、chunk 结构、Embedding 任务状态和检索约束。
- 创建 `docs/data-design/数据冷热分层与保留策略.md`，明确热/温/冷数据分类、保留周期、降采样、归档、成本控制和隐私风险。
- 更新 `task_plan.md`，将阶段六标记为已完成。
- 更新 `findings.md`，记录阶段六形成的数据设计发现。

### 阶段七执行记录

- 创建 `docs/api-events/REST接口设计规范.md`，明确 REST URL、HTTP Method、请求头、响应格式、错误码、分页、幂等、限流和审计规范。
- 创建 `docs/api-events/实时通信接口设计.md`，明确 MQTT、WebSocket、SSE、设备上报、训练反馈、心跳、限流、背压和降级策略。
- 创建 `docs/api-events/内部事件与Topic设计.md`，明确 Event Envelope、Topic 规划、分区键、幂等消费、重试、死信、事件版本和 Outbox 模式。
- 更新 `task_plan.md`，将阶段七标记为已完成。
- 更新 `findings.md`，记录阶段七形成的接口与事件设计发现。

### 阶段八执行记录

- 创建 `docs/reliability/并发接入与削峰设计.md`，明确设备上报、WebSocket、报告生成、AI 问答和 SmartForm Webhook 的削峰与限流策略。
- 创建 `docs/reliability/幂等重试与死信设计.md`，明确幂等键、Redis 短期幂等、数据库唯一约束、消费记录、重试、死信、补偿和 Outbox 模式。
- 创建 `docs/reliability/熔断降级与超时设计.md`，明确 LLM、Embedding、SmartForm、对象存储、通知等依赖的超时、熔断、降级和舱壁隔离策略。
- 创建 `docs/reliability/可观测性与故障排查设计.md`，明确结构化日志、指标、链路追踪、告警和典型故障排查路径。
- 更新 `task_plan.md`，将阶段八标记为已完成。
- 更新 `findings.md`，记录阶段八形成的可靠性设计发现。

### 阶段九执行记录

- 创建 `docs/后端架构学习路线与面试讲解指南.md`，用于从整体上理解和讲清楚 AI 教练后端项目。
- 文档按阅读顺序串联总体架构、服务拆分、ADR、业务模块、数据设计、接口事件和可靠性设计。
- 补充三分钟项目讲解模板，帮助从业务目标、技术选型、架构边界、数据层和可靠性角度完整表达项目。
- 补充面试官常见追问和回答方向，包括为什么不是纯 Python、为什么不是纯 Go、Kafka 价值、TimescaleDB 价值、实时反馈为什么不依赖 LLM、报告链路、重复消息、消息乱序、SmartForm 防腐层、RAG 和可观测性。
- 补充业务到技术的推导关系，将设备实时反馈、训练报告、个性化 AI 教练、SmartForm 对接和后续扩展映射到具体技术方案。
- 补充当前项目实现状态的准确表达，避免把架构设计阶段误说成已经完成生产级实现。
- 更新 `task_plan.md`，将阶段九标记为已完成，并新增阶段十“接口契约与架构骨架设计”作为下一步方向。
- 更新 `findings.md`，记录阶段九形成的项目理解和面试讲解发现。

### 当前推荐下一步

- 不直接进入完整业务实现。
- 优先补充事件模型、DTO、Command、Query 和抽象接口骨架。
- 让代码骨架只表达架构边界、技术选型和分布式处理策略，不改变现有业务运行行为。

### 面试材料补充记录

- 根据币安 Java 后端岗位关注点，补充 AI 教练 Agent 项目的面试包装材料。
- 新增 `06_文档资料/币安Java后端面试-AI教练Agent项目包装与问答.md`。
- 文档明确推荐将项目表达为“后端骨架和核心链路落地阶段”，避免只说架构设计，也避免夸大为生产上线。
- 文档整理了 Agent、RAG、异步任务、Kafka/RabbitMQ、Redis、MySQL、幂等、死信、降级、QA 排查、CS 问题分类和 Java/Spring Boot 迁移表达等高频追问与回答。

### 上下文管理规则固化记录

- 根据用户要求，检查并选择适合当前长期 AI Agent 后端项目的上下文管理 skills。
- 确认默认使用 `planning-with-files`、`filesystem-context`、`context-compression`、`context-optimization`。
- 确认 `context-degradation`、`memory-systems`、`dispatching-parallel-agents` 为按需启用，不作为默认每轮必用。
- 在 `AGENTS.md` 新增 `Skills 与上下文管理规则`，明确 skills 触发方式、上下文恢复规则、上下文持久化规则、压缩保护清单和读取策略。
- 更新 `task_plan.md`，新增“阶段十前置：上下文管理规则固化”记录。
- 更新 `findings.md`，记录长期上下文管理发现。

### 市场与产品可行性分析记录

- 根据用户要求，使用 `validate-idea`、`minimalist-review`、`mvp` 分析 AI 教练项目是否有市场、是否值得做成产品。
- 结合公开市场信息和当前项目设计，新增 `06_文档资料/AI教练项目市场与产品可行性分析.md`。
- 结论：AI 教练方向有市场但竞争强，不建议优先做泛 C 端 AI 健身聊天 App，更建议切入教练/机构侧的训练报告、数据分析和工作流提效场景。
- MVP 建议：先做“训练数据录入或上传 -> 训练摘要 -> RAG 检索 -> AI 报告初稿 -> 教练修改发送”的最小闭环，用真实教练付费意愿验证。

### 面试表达串联补充记录

- 根据用户要求，补充“我负责的部分如何串起来”的面试表达。
- 更新 `06_文档资料/币安Java后端面试-AI教练Agent项目包装与问答.md`。
- 新增按业务场景串联的回答：训练结束后生成个性化报告 -> 后端模块拆分 -> 事件驱动异步链路 -> RAG 和 Agent 上下文 -> LLM 报告生成 -> 幂等、重试、降级、可观测性。
- 同时补充更短版本和个人贡献四点表达，方便面试时按时间长短选择。

### 最小闭环阶段口径补充记录

- 根据用户要求，将面试材料中的项目阶段统一调整为“后端骨架已完成，核心训练报告链路已完成最小闭环原型”。
- 更新 `06_文档资料/币安Java后端面试-AI教练Agent项目包装与问答.md`，避免继续使用“只是接口契约和服务抽象”的弱表达。
- 新增围绕最小闭环原型的追问回答：具体跑通什么、数据结构、报告状态机、幂等、MessageBus 到 Kafka 的迁移、LLM 降级、RAG 抽象、如何证明不是简单 Demo。
- 明确边界：当前可表达为链路级原型，不夸大为生产级真实 Kafka、TimescaleDB、向量库和 LLM 全量集成。
