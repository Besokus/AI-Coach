# REST 接口设计规范

## 1. 目标

本文档定义 AI 教练后端 REST API 的设计规范，用于约束 Python API 中的同步业务接口。当前阶段只做接口设计，不实现具体业务函数。

REST API 主要承载低频、明确事务边界的业务操作，例如用户、设备管理、训练计划、训练会话、报告查询、SmartForm 管理等。

## 2. 适用范围

适用：

- 用户与权限。
- 设备管理。
- 训练计划。
- 训练会话状态操作。
- 报告查询。
- SmartForm 管理接口。
- 知识库管理接口。
- 后台管理接口。

不适用：

- 高频设备指标上报。
- 大量实时训练点位传输。
- 长时间流式 AI 回答。
- Kafka 内部事件。

## 3. URL 设计

统一前缀：

```text
/api/v1
```

示例：

```text
/api/v1/auth/login
/api/v1/users/me
/api/v1/devices/{device_id}
/api/v1/training-sessions/{session_id}
/api/v1/reports/{report_id}
/api/v1/knowledge/documents
/api/v1/smartform/submissions
```

设计原则：

- 使用名词复数表示资源。
- 使用 HTTP Method 表达动作。
- 状态动作可使用子资源，例如 `/training-sessions/{id}/end`。
- 不在 URL 中暴露内部数据库表名。

## 4. HTTP Method 语义

```text
GET     查询资源
POST    创建资源或触发业务动作
PATCH   局部更新资源
PUT     幂等替换资源，谨慎使用
DELETE  删除或解绑资源，优先软删除
```

训练会话动作示例：

```text
POST /api/v1/training-sessions
POST /api/v1/training-sessions/{session_id}/start
POST /api/v1/training-sessions/{session_id}/pause
POST /api/v1/training-sessions/{session_id}/end
```

## 5. 请求头规范

通用请求头：

```text
Authorization: Bearer <token>
X-Request-Id: <uuid>
X-Idempotency-Key: <uuid>
X-Client-Version: <app-version>
X-Device-Id: <device-id>
```

说明：

- `X-Request-Id` 用于请求级追踪。
- `X-Idempotency-Key` 用于写操作幂等。
- `X-Device-Id` 只作为客户端上下文，不作为唯一鉴权依据。

## 6. 响应格式

统一响应建议：

```json
{
  "request_id": "uuid",
  "data": {},
  "error": null
}
```

错误响应：

```json
{
  "request_id": "uuid",
  "data": null,
  "error": {
    "code": "TRAINING_SESSION_INVALID_STATE",
    "message": "训练会话状态不允许执行该操作",
    "details": {}
  }
}
```

## 7. 错误码规范

错误码命名：

```text
<DOMAIN>_<REASON>
```

示例：

```text
AUTH_INVALID_TOKEN
AUTH_PERMISSION_DENIED
DEVICE_NOT_BOUND
TRAINING_SESSION_INVALID_STATE
METRIC_QUERY_RANGE_TOO_LARGE
AI_REPORT_GENERATING
SMARTFORM_SIGNATURE_INVALID
```

原则：

- 错误码稳定，不随文案变化。
- 错误文案可以本地化。
- 内部异常不能直接暴露给前端。

## 8. 分页规范

普通分页：

```text
page
page_size
```

大数据列表或时间线建议游标分页：

```text
cursor
limit
```

响应示例：

```json
{
  "items": [],
  "next_cursor": "opaque-cursor",
  "has_more": true
}
```

## 9. 幂等设计

需要幂等的接口：

- 用户注册。
- 设备绑定。
- 训练开始。
- 训练结束。
- 报告生成请求。
- SmartForm Webhook 接收。
- 通知发送请求。

策略：

```text
X-Idempotency-Key + user_id + operation
```

数据库层可使用唯一约束兜底。

## 10. 认证与授权

认证：

```text
Authorization: Bearer <JWT>
```

授权：

- 普通用户只能访问自己的数据。
- 教练只能访问绑定用户。
- 运营后台按 RBAC 检查权限。
- 系统服务调用需要内部凭证或签名。

## 11. 长耗时任务

长耗时任务不能同步阻塞。

示例：

```text
POST /api/v1/training-sessions/{id}/reports
```

返回：

```json
{
  "report_id": "report-001",
  "status": "generating"
}
```

后续通过：

```text
GET /api/v1/reports/{report_id}
```

查询结果。

## 12. 限流策略

需要限流：

- 登录。
- 验证码。
- AI 问答。
- 报告生成。
- SmartForm Webhook。
- 设备管理写操作。

维度：

```text
user_id
ip
device_id
api_key
operation
```

## 13. 审计日志

需要审计：

- 权限变更。
- 设备绑定和解绑。
- 训练计划变更。
- 报告删除。
- SmartForm 配置变更。
- 知识库文档上传和删除。

审计字段：

```text
actor_id
actor_type
operation
resource_type
resource_id
request_id
trace_id
created_at
```

## 14. 当前阶段不做

- 不实现真实 REST 接口。
- 不改动现有路由行为。
- 不新增生产中间件。
- 不写真实权限逻辑。

## 15. 后续验证方式

- OpenAPI 文档能表达接口契约。
- 写接口都有幂等策略。
- 长耗时接口返回任务状态。
- 错误响应格式统一。
