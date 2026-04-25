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
- `backend/app/modules/*/README.md`：Python 业务模块骨架说明。
- `services/go-realtime-gateway/README.md`：Go 实时网关预留说明。

## 后续需要补充的发现

- 现有 FastAPI 代码的真实可运行状态。
- 当前依赖管理方式和 Python 版本约束。
- 是否继续使用 MySQL 作为 MVP 业务库，还是规划迁移 PostgreSQL。
- SmartForm 的具体接口协议、鉴权方式和字段模型。
- 设备数据上报频率、数据格式、连接协议和实时反馈目标延迟。
- 是否存在算法团队已经定义的动作识别结果格式。

