# ADR-0004 使用 Kafka 作为事件总线

## 状态

已采纳为长期优先方向。

## 背景

AI 教练系统存在多类异步和高吞吐场景：

- 设备高频数据削峰。
- 训练会话状态事件。
- 时序数据清洗和批量写入。
- 训练报告生成。
- AI 分析任务。
- SmartForm 同步。
- 通知发送。

这些链路不能全部依赖同步 HTTP 调用，否则会导致耦合高、失败传播快、扩展困难。

## 目标

- 解耦服务。
- 支持高吞吐设备数据。
- 支持消费组扩展。
- 支持事件重放。
- 支持异步任务和最终一致性。

## 候选方案

### 方案 A：同步 HTTP 调用

优点：

- 简单直接。
- 早期开发成本低。

缺点：

- 服务强耦合。
- 下游慢会拖垮上游。
- 不适合高频设备数据。
- 失败恢复和重放困难。

### 方案 B：Redis Stream

优点：

- 基础设施轻。
- 适合 MVP。
- 与 Redis 复用。

缺点：

- 大规模事件流、长期保留和复杂消费组治理弱于 Kafka。
- 事件重放和运维能力有限。
- 高频设备数据增长后可能成为瓶颈。

### 方案 C：Kafka

优点：

- 高吞吐。
- 消费组成熟。
- 支持分区和顺序控制。
- 支持事件重放。
- 适合设备数据、异步任务和服务解耦。

缺点：

- 部署和运维复杂度较高。
- 需要设计 Topic、分区键、幂等消费和死信策略。

## 最终决策

长期采用 Kafka 作为事件总线。MVP 阶段如果基础设施成本过高，可以用 Redis Stream 临时替代，但事件模型必须按 Kafka 可迁移方式设计。

## 影响范围

- Go Gateway 投递设备数据事件。
- Python Worker 消费事件并处理。
- Python API 发布训练状态和业务事件。
- AI Coach 消费报告请求事件。
- SmartForm 和 Notification 通过事件解耦。

## Topic 初步规划

```text
device.metric.received
device.status.changed
training.session.started
training.session.ended
metrics.normalized
metrics.session_summarized
ai.report.requested
ai.report.generated
rag.embedding_requested
rag.embedding_completed
smartform.submission.received
smartform.sync.requested
notification.requested
```

## 风险

| 风险 | 处理 |
| --- | --- |
| 消息重复消费 | `event_id` 幂等、唯一约束、消费记录 |
| 消息乱序 | 按 `device_id` 或 `session_id` 分区 |
| Topic 失控 | 统一命名规范和 Topic 生命周期管理 |
| 消费滞后 | 监控 Kafka lag，扩展 Consumer |
| 死信堆积 | 死信队列、人工重放、告警 |

## 验证方式

当前阶段：

- 定义事件模型和 Topic 规划。
- 在文档中说明幂等、乱序、重试和死信。

后续实现阶段：

- 模拟事件投递。
- 验证 Consumer 幂等。
- 验证失败重试和死信。
- 压测设备数据吞吐。

## 后续演进

- MVP：Redis Stream 或轻量消息机制。
- 增长期：Kafka 承载设备和业务事件。
- 规模期：按 Topic、消费组、分区键治理事件流。
