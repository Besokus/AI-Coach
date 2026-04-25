# notification 模块

## 职责

- App 推送。
- 邮件通知。
- 短信通知。
- WebSocket 实时消息。
- 通知模板。
- 用户通知偏好。

## 技术选型

- Kafka / Redis Stream：通知异步化。
- Redis：短期投递状态和限流。
- WebSocket Gateway：实时消息推送。
- 第三方短信和邮件服务：外部适配。

## 为什么这样选

通知是典型异步场景，不能阻塞核心业务。不同通知通道稳定性不同，需要统一任务状态、重试和失败记录。

## 核心数据

- `notification_templates`
- `notification_messages`
- `user_notification_settings`

## 事件

- `notification.requested`
- `notification.sent`
- `notification.failed`

## 分布式注意事项

- 通知发送需要幂等，避免重复推送。
- 第三方通道失败需要重试和降级。
- 高频实时反馈和普通通知分开处理。
- 用户关闭通知后必须立即生效。
