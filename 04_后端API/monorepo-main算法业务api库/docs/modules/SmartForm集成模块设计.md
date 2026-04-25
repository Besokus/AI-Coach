# SmartForm 集成模块设计

## 1. 目标

SmartForm 模块负责外部 SmartForm 平台与 AI 教练核心系统之间的对接。该模块必须作为防腐层，隔离外部字段、接口稳定性和重试策略，避免外部平台变化污染核心业务模型。

## 2. 模块边界

负责：

- SmartForm Webhook 接收。
- SmartForm 签名校验。
- 字段映射。
- 用户身份映射。
- 表单模板同步。
- 表单提交记录。
- 同步任务和失败补偿。

不负责：

- 核心训练状态机。
- 用户认证主流程。
- AI 报告生成。
- 设备数据入口。

## 3. 核心实体

```text
ExternalPlatform
ExternalUserMapping
SmartFormTemplate
SmartFormSubmission
IntegrationEventLog
SyncJob
FieldMappingVersion
```

## 4. Webhook 流程

```text
SmartForm Webhook
 -> 签名校验
 -> 幂等检查
 -> 保存原始事件
 -> 字段映射
 -> 发布 smartform.submission.received
 -> 核心业务消费内部事件
```

## 5. 主动同步流程

```text
业务事件
 -> smartform.sync.requested
 -> Worker 调用 SmartForm API
 -> 记录响应
 -> 成功标记 completed
 -> 失败重试
 -> 超过阈值进入死信
```

## 6. 字段映射策略

外部字段不要直接写入核心业务表。推荐：

```text
external_payload
mapping_version
internal_command
validation_result
```

字段映射需要版本化，避免外部平台升级导致历史数据不可解释。

## 7. 分布式注意事项

- Webhook 必须幂等。
- 外部调用必须超时。
- 失败必须可重试。
- 多次失败进入死信。
- 所有外部请求和响应摘要必须记录。
- 不能在同步接口中执行长耗时核心业务流程。

## 8. 当前阶段允许的代码骨架

- `SmartFormWebhookEvent` DTO。
- `FieldMapper` 抽象接口。
- `SmartFormClient` 抽象接口。
- `SyncJobState` 状态枚举。

不实现真实 SmartForm 调用、真实签名算法和真实字段映射逻辑。
