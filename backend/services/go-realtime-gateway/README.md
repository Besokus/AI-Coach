# Go Realtime Gateway 骨架说明

## 定位

`go-realtime-gateway` 是后续 Go 实时接入服务的预留目录。当前阶段只定义职责和边界，不实现具体 Go 代码。

## 职责

- 设备高并发接入。
- WebSocket / MQTT 长连接。
- 设备轻量鉴权。
- 高频运动数据接收。
- 数据格式基础校验。
- 标准化事件生成。
- 投递 Kafka / Redis Stream。
- 接收实时分析结果并推送给 App。

## 不负责

- 用户注册和登录。
- 训练计划管理。
- AI Coach 问答。
- RAG 检索。
- 训练报告生成。
- SmartForm 业务映射。

## 推荐技术选型

- Go 1.22+。
- Kafka：`segmentio/kafka-go` 或 `confluent-kafka-go`。
- WebSocket：`gorilla/websocket` 或标准替代。
- MQTT：优先接入 EMQX，Go 服务消费或桥接消息。
- 配置：环境变量 + 配置文件。
- 日志：结构化 JSON 日志。

## 为什么使用 Go

设备接入层的核心指标是连接数、吞吐、延迟和稳定性。Go 的 Goroutine 和网络 IO 模型更适合大量长连接和高频数据入口。该服务保持职责简单，可以做到无状态横向扩展。

## 与 Python 服务的关系

Go 服务不直接同步调用 Python 处理每条数据，而是通过事件总线解耦：

```text
Go Gateway
 -> Kafka / Redis Stream
 -> Python Worker
 -> TimescaleDB / AI 分析 / 通知
```

这样 Python Worker 变慢时，不会直接拖垮设备入口。

## 分布式注意事项

- 同一设备或同一训练会话应使用稳定 partition key。
- 设备事件必须包含 `device_id`、`session_id`、`sequence_no`、`event_time`。
- 入口层必须限流，防止异常设备刷爆后端。
- Kafka 投递失败时需要本地短暂重试，超过阈值记录错误并告警。
- 不在入口层做大模型调用。
