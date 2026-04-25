# shared 模块

## 职责

- 公共 DTO 基类。
- 事件模型。
- 错误码。
- 请求追踪字段。
- 幂等工具。
- 日志规范。
- 配置读取。
- 通用异常处理。

## 技术选型

- Pydantic：DTO 和事件模型。
- structlog / logging：结构化日志。
- Redis：幂等键、分布式锁、限流。
- OpenTelemetry：后续链路追踪。

## 为什么这样选

分布式系统需要统一的事件字段、错误码、日志字段和追踪字段。公共能力集中在 shared，可以避免每个模块重复定义。

## 通用字段

```text
request_id
trace_id
event_id
idempotency_key
user_id
device_id
session_id
occurred_at
```

## 分布式注意事项

- 所有跨服务事件必须携带 `event_id` 和 `trace_id`。
- 所有外部写入接口必须考虑 `idempotency_key`。
- 日志中不要输出密码、Token、验证码等敏感信息。
- 错误码需要稳定，不能随意复用语义。
