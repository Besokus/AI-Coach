# 内部事件与 Topic 设计

## 1. 目标

本文档定义 AI 教练后端内部事件模型、Topic 命名、事件字段、幂等消费、重试和死信策略。当前阶段只做事件设计，不接入真实 Kafka 或 Redis Stream。

内部事件用于：

- 服务解耦。
- 设备数据削峰。
- 异步任务触发。
- 最终一致性。
- 故障重试和事件重放。

## 2. 事件总线选型

长期：

```text
Kafka
```

MVP 过渡：

```text
Redis Stream
```

要求：

- 事件模型必须保持可迁移。
- 不把事件设计绑定到某个客户端库。
- 消费端按至少一次投递设计。

## 3. 事件命名规范

格式：

```text
<domain>.<entity_or_capability>.<action>
```

示例：

```text
device.metric.received
training.session.ended
ai.report.requested
smartform.sync.failed
notification.requested
```

命名原则：

- 使用过去式表示已发生事实。
- 使用 requested 表示任务请求。
- 使用 failed 表示失败事实。
- 不使用过于宽泛的 `common.event`。

## 4. Event Envelope

统一事件信封：

```json
{
  "event_id": "uuid",
  "event_type": "training.session.ended",
  "event_version": "v1",
  "occurred_at": "2026-04-25T10:00:00Z",
  "published_at": "2026-04-25T10:00:01Z",
  "source": "python-api",
  "trace_id": "uuid",
  "request_id": "uuid",
  "idempotency_key": "training-end:user-001:session-001",
  "partition_key": "session-001",
  "payload": {}
}
```

字段说明：

- `event_id`：全局唯一，用于幂等。
- `event_type`：事件类型。
- `event_version`：事件版本。
- `occurred_at`：业务发生时间。
- `published_at`：事件发布时间。
- `source`：发布服务。
- `trace_id`：链路追踪。
- `request_id`：请求追踪。
- `idempotency_key`：业务幂等键。
- `partition_key`：分区键。
- `payload`：业务载荷。

## 5. Topic 规划

### 5.1 设备域

```text
device.metric.received
device.status.changed
device.bound
device.unbound
```

分区键：

```text
device_id
```

### 5.2 训练域

```text
training.session.started
training.session.paused
training.session.ended
training.session.cancelled
training.result.updated
```

分区键：

```text
session_id
```

### 5.3 指标域

```text
metrics.normalized
metrics.session_summarized
metrics.aggregation.failed
```

分区键：

```text
session_id
```

### 5.4 AI 域

```text
ai.report.requested
ai.report.generated
ai.report.failed
ai.chat.requested
```

分区键：

```text
user_id 或 session_id
```

### 5.5 RAG 域

```text
rag.document_uploaded
rag.embedding_requested
rag.embedding_completed
rag.embedding_failed
```

分区键：

```text
document_id
```

### 5.6 SmartForm 域

```text
smartform.submission.received
smartform.sync.requested
smartform.sync.completed
smartform.sync.failed
```

分区键：

```text
external_submission_id 或 sync_job_id
```

### 5.7 通知域

```text
notification.requested
notification.sent
notification.failed
```

分区键：

```text
user_id
```

## 6. 幂等消费

消费端必须假设：

```text
事件可能重复
事件可能乱序
事件可能延迟
```

幂等策略：

- 使用 `event_id` 建消费记录。
- 业务唯一键兜底，例如 `session_id + report_type`。
- 写操作使用 upsert 或状态机保护。
- 重复事件直接返回成功。

## 7. 重试策略

建议：

```text
第一次失败：立即重试
第二次失败：延迟 30 秒
第三次失败：延迟 2 分钟
后续失败：指数退避
超过阈值：进入死信
```

可重试错误：

- 外部系统超时。
- 临时网络错误。
- 数据库短暂不可用。
- LLM 限流。

不可重试错误：

- schema 不兼容。
- 权限不允许。
- 资源不存在且不可恢复。
- 数据校验失败。

## 8. 死信队列

命名：

```text
<topic>.dlq
```

死信载荷：

```json
{
  "original_event": {},
  "failed_at": "2026-04-25T10:00:00Z",
  "consumer": "python-worker",
  "error_code": "SMARTFORM_TIMEOUT",
  "error_message": "调用 SmartForm 超时",
  "retry_count": 5
}
```

死信处理：

- 告警。
- 人工查看。
- 修正数据后重放。
- 不允许静默丢弃。

## 9. 事件版本策略

原则：

- 增加字段兼容旧消费者。
- 删除字段或改变语义需要升级 `event_version`。
- 消费者忽略未知字段。
- 事件 schema 需要文档化。

## 10. Outbox 模式

对于业务状态和事件必须一致的场景，推荐：

```text
业务表写入
 -> 同事务写 outbox_events
 -> 后台投递事件
 -> 标记已发布
```

适用：

- 训练会话状态变更。
- 设备绑定。
- SmartForm 提交接收。
- 报告生成完成。

当前阶段只做设计，不创建 outbox 表。

## 11. 监控指标

必须监控：

```text
topic lag
publish rate
consume rate
handler latency
retry count
dlq count
event age
consumer error rate
```

## 12. 当前阶段不做

- 不创建 Kafka Topic。
- 不写 Producer / Consumer。
- 不引入 Kafka 客户端依赖。
- 不实现 Outbox。

## 13. 后续验证方式

- 模拟重复事件。
- 模拟乱序事件。
- 模拟消费者失败。
- 验证死信载荷完整。
- 验证事件版本兼容。
