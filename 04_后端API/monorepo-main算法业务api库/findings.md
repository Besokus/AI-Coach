# 后端架构设计发现记录

## 项目上下文

- 当前只负责后端范围。
- 后端目录为 `04_后端API/monorepo-main算法业务api库`。
- 现有后端是 FastAPI 雏形，已有 `backend/app/main.py`、`config.py`、`database.py`、`models.py`、`schemas.py`、`routers/`、`services/`。
- 当前项目目录不是 git 仓库，无法直接提交。
- 当前环境中未找到 `python` 和 `py` 命令，无法执行 Python 编译检查。

## 已确认的架构方向

- 采用 Go + Python 混合后端架构。
- Go 负责高并发入口、实时接入、WebSocket/MQTT、设备数据上报、消息投递。
- Python 负责业务 API、AI Coach、RAG、报告生成、SmartForm 适配和异步任务。
- 消息队列用于削峰、异步解耦和事件重放。
- 实时反馈链路不强依赖大模型。
- 训练报告和 AI 问答可使用大模型，但必须支持超时、降级和安全过滤。
- 当前阶段不做具体业务实现；允许使用代码骨架、接口契约、DTO、事件模型、抽象接口和中文注释化示例来表达架构设计和技术方案。

## 技术选型发现

- Python 适合业务 API、AI、RAG、数据分析和报告生成。
- Go 适合大量设备连接、高频数据入口、实时链路和协议处理。
- PostgreSQL 是长期业务主库优先选型。
- TimescaleDB 是运动时序数据优先选型。
- Redis 用于缓存、限流、短期状态、幂等键和分布式锁。
- Kafka 是长期事件总线优先选型；MVP 可考虑 Redis Stream。
- pgvector 适合早期 RAG 向量检索；规模增长后可迁移 Qdrant 或 Milvus。

## 已创建的设计资产

- `AGENTS.md`：后端协作约束、中文文档和提交规则、长期文档维护要求。
- `docs/后端整体框架与分布式设计.md`：总体架构、技术选型、分布式问题处理。
- `docs/后端实施计划.md`：阶段化推进计划。
- `docs/architecture/后端服务拆分设计.md`：明确 Go 实时网关、Python API、Python Worker、Python AI Coach 的职责和边界。
- `docs/architecture/核心业务数据流设计.md`：沉淀设备实时数据流、训练会话流、报告生成流、AI 问答流、RAG 流和 SmartForm 流。
- `docs/architecture/本地部署与后续演进设计.md`：明确当前非 Kubernetes 阶段的本地部署方式和后续演进触发条件。
- `docs/decisions/ADR-0001-使用-Go-作为实时接入层.md`：记录 Go 承载设备实时入口的决策。
- `docs/decisions/ADR-0002-使用-Python-承载业务与AI中台.md`：记录 Python 承载业务 API、AI Coach、RAG 和 Worker 的决策。
- `docs/decisions/ADR-0003-使用-TimescaleDB-存储运动时序数据.md`：记录 TimescaleDB 作为长期时序数据选型的决策。
- `docs/decisions/ADR-0004-使用-Kafka-作为事件总线.md`：记录 Kafka 作为长期事件总线的决策。
- `docs/modules/用户与权限模块设计.md`：沉淀用户、认证、RBAC、用户画像和审计边界。
- `docs/modules/设备接入与设备管理模块设计.md`：沉淀设备管理与 Go 实时入口的边界。
- `docs/modules/训练计划与训练会话模块设计.md`：沉淀训练计划、训练会话状态机和训练事件。
- `docs/modules/运动指标与时序数据模块设计.md`：沉淀指标类型、数据分层、写入链路和查询链路。
- `docs/modules/AI教练与RAG模块设计.md`：沉淀 AI Coach、RAG、报告生成和安全边界。
- `docs/modules/SmartForm集成模块设计.md`：沉淀 SmartForm 防腐层、Webhook、同步和字段映射策略。
- `docs/data-design/业务数据库设计.md`：沉淀业务主库领域划分、核心表方向、事务边界和索引策略。
- `docs/data-design/时序数据库设计.md`：沉淀 TimescaleDB 分层、写入链路、查询链路和保留策略。
- `docs/data-design/向量知识库设计.md`：沉淀 RAG 知识来源、文档入库、chunk、embedding 和检索策略。
- `docs/data-design/数据冷热分层与保留策略.md`：沉淀热/温/冷数据分类、保留周期、降采样和隐私风险。
- `docs/api-events/REST接口设计规范.md`：沉淀 REST URL、请求头、响应格式、错误码、幂等和审计规范。
- `docs/api-events/实时通信接口设计.md`：沉淀 MQTT、WebSocket、SSE、心跳、限流和背压设计。
- `docs/api-events/内部事件与Topic设计.md`：沉淀 Event Envelope、Topic、分区键、幂等消费、重试、死信和版本策略。
- `docs/reliability/并发接入与削峰设计.md`：沉淀设备上报、实时连接、报告生成、AI 问答和 Webhook 的削峰策略。
- `docs/reliability/幂等重试与死信设计.md`：沉淀幂等键、重试策略、死信、补偿任务和 Outbox 模式。
- `docs/reliability/熔断降级与超时设计.md`：沉淀外部依赖、LLM、SmartForm、通知和实时链路的超时、熔断、降级策略。
- `docs/reliability/可观测性与故障排查设计.md`：沉淀日志、指标、链路追踪、告警和故障排查路径。
- `docs/后端架构学习路线与面试讲解指南.md`：将业务背景、技术选型、架构设计、核心链路、分布式问题和面试追问串成可讲述路线。
- `backend/app/modules/*/README.md`：Python 业务模块骨架说明。
- `services/go-realtime-gateway/README.md`：Go 实时网关预留说明。

## 阶段三架构发现

- 当前阶段最合适的服务边界是 `go-realtime-gateway`、`python-api`、`python-worker`、`python-ai-coach` 四类能力，而不是立即拆成大量微服务。
- 高频实时链路必须和 AI 大模型链路分离，避免 LLM 延迟和失败影响训练实时体验。
- 训练结束接口应该同步确认状态，异步触发摘要和报告生成。
- LLM 不应该直接扫描原始高频数据，应先消费结构化训练洞察。
- 本地阶段不引入 Kubernetes，但需要提前定义健康检查、日志字段、配置策略和基础设施演进触发条件。

## 阶段四技术决策发现

- Go 实时入口的价值在于隔离连接数、吞吐和实时延迟压力，不应承载复杂业务。
- Python 的核心价值在于业务编排、AI/RAG 生态和数据分析效率，不应硬扛设备高频入口。
- TimescaleDB 是长期优先方向，但当前阶段不强制改造现有 MySQL 基线。
- Kafka 是长期事件总线方向，MVP 可用 Redis Stream 过渡，但事件模型必须保持可迁移。

## 阶段五业务域发现

- 用户与权限模块是强一致业务域，应优先保证审计、限流和权限缓存一致性。
- 设备管理和设备实时接入需要分离：Python 管理设备元数据，Go 承接连接和上报。
- 训练会话应通过状态机约束，训练结束后异步生成摘要和报告。
- 运动指标模块需要从一开始区分原始数据、清洗数据、聚合数据和 session 摘要。
- AI Coach 和 RAG 必须有输出安全边界，不能把 LLM 作为实时反馈的强依赖。
- SmartForm 必须作为防腐层，外部字段映射要版本化。

## 阶段六数据设计发现

- 业务主库应优先表达强一致关系和状态，不承载高频时序点。
- 当前 MySQL 可作为已有基线保留，长期数据设计应面向 PostgreSQL / TimescaleDB 生态。
- 时序数据必须从 raw、normalized、aggregated、summary 四层开始设计，否则后期存储成本和查询性能会失控。
- RAG 知识库要记录文档版本、切片版本、embedding 模型版本和来源，避免知识不可追溯。
- 冷热分层不仅是性能问题，也是成本、隐私和合规问题。

## 阶段七接口与事件发现

- REST API 应只承载低频业务操作，不承接高频设备指标和长时间流式响应。
- 高频设备上报更适合 MQTT / Go Gateway，App 训练反馈更适合 WebSocket，AI 问答可优先 SSE。
- 所有写接口都要考虑 `X-Idempotency-Key`，特别是训练结束、设备绑定、报告生成和 SmartForm Webhook。
- 内部事件必须统一 Event Envelope，包含 `event_id`、`trace_id`、`idempotency_key`、`partition_key` 和版本字段。
- Kafka 消费端必须按至少一次投递设计，重复、乱序、延迟都属于正常情况。

## 阶段八可靠性发现

- 削峰不能只依赖数据库扩容，必须从入口限流、消息队列、Worker 消费和批量写入整条链路设计。
- 幂等需要多层兜底：请求头、事件 ID、业务唯一键、消费记录和数据库唯一约束。
- LLM、SmartForm、通知、向量库等外部依赖都必须有超时、熔断和降级；实时链路不能依赖这些慢依赖。
- 可观测性需要贯穿 REST、WebSocket、设备事件、Kafka、Worker、LLM 和外部调用，核心字段是 `trace_id`、`request_id`、`event_id`、`session_id`。

## 阶段九项目理解与讲解发现

- 项目讲解不能从技术栈开始，应先从业务压力开始：设备实时数据、训练会话、AI 报告、SmartForm 集成和后续扩展性。
- 技术选型需要按压力类型解释：Go 解决高并发入口和实时连接，Python 解决业务编排、AI/RAG 和数据分析，Kafka 解决削峰解耦，TimescaleDB 解决时序数据存储和聚合。
- 面试中要明确当前真实状态：项目处于后端架构设计和框架沉淀阶段，尚未接入真实 Kafka、TimescaleDB、LLM、SmartForm 或生产设备链路。
- 回答细节问题时建议使用固定结构：业务场景、技术压力、候选方案、当前选择、风险、兜底、验证和后续演进。
- 后续进入代码骨架时，应优先补事件模型、DTO、命令/查询对象和抽象接口，让文档设计能映射到可维护的代码结构。

## 上下文管理发现

- 本项目属于长期执行的 AI Agent 后端项目，不能只依赖聊天记录承载上下文。
- 默认应使用 `planning-with-files` 维护阶段计划、发现和进展，用 `filesystem-context` 将重要材料落盘，用 `context-compression` 保护压缩摘要质量，用 `context-optimization` 控制读取范围。
- `context-degradation` 只在出现忘记阶段、重复探索、忽略约束或答非所问时启用，用于诊断上下文退化。
- 上下文压缩时必须显式保留项目阶段、技术方向、核心业务链路、可靠性要求、不可夸大的项目边界和关键文件路径。
- 面试材料和后端架构材料要分层存储：后端技术设计沉淀在 `04_后端API/monorepo-main算法业务api库/docs/`，面试包装材料沉淀在 `06_文档资料/`。

## 后续需要补充的发现

- 现有 FastAPI 代码的真实可运行状态。
- 当前依赖管理方式和 Python 版本约束。
- 是否继续使用 MySQL 作为 MVP 业务库，还是规划迁移 PostgreSQL。
- SmartForm 的具体接口协议、鉴权方式和字段模型。
- 设备数据上报频率、数据格式、连接协议和实时反馈目标延迟。
- 是否存在算法团队已经定义的动作识别结果格式。
