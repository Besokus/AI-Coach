# smartform 模块

## 职责

- SmartForm Webhook 接收。
- SmartForm API 调用。
- 签名校验。
- 字段映射。
- 用户身份映射。
- 表单模板同步。
- 表单结果同步。
- 失败重试和补偿。

## 技术选型

- FastAPI Router：接收 Webhook 和提供管理接口。
- SQLAlchemy Async：保存映射和同步日志。
- Kafka / Redis Stream：异步同步和失败重试。
- Redis：幂等键和短期状态。

## 为什么这样选

SmartForm 是外部系统，接口字段、稳定性和业务语义都可能变化。必须通过防腐层隔离，不能让外部字段直接进入核心业务模型。

## 核心数据

- `external_platforms`
- `external_user_mappings`
- `smartform_templates`
- `smartform_submissions`
- `integration_event_logs`
- `sync_jobs`

## 事件

- `smartform.submission.received`
- `smartform.sync.requested`
- `smartform.sync.completed`
- `smartform.sync.failed`

## 分布式注意事项

- Webhook 必须校验签名。
- Webhook 必须幂等。
- 外部字段映射需要版本化。
- 同步失败进入重试队列。
- 多次失败进入死信并支持人工重放。
