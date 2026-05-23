# device 模块

## 职责

- 设备注册。
- 设备绑定和解绑。
- 设备凭证管理。
- 设备状态查询。
- 设备元数据维护。
- 与 Go Realtime Gateway 共享设备鉴权和状态模型。

## 技术选型

- Python API：设备管理和后台配置。
- Go Realtime Gateway：高并发设备接入和实时上报。
- Redis：设备在线状态、短期心跳、限流。
- PostgreSQL / MySQL：设备元数据和绑定关系。

## 为什么这样选

设备元数据是低频业务数据，适合关系数据库。设备在线状态变化频繁，适合 Redis。设备高频连接和上报交给 Go，避免 Python API 承担实时入口压力。

## 核心数据

- `devices`
- `device_bindings`
- `device_credentials`
- `device_status_logs`

## 事件

- `device.status.changed`
- `device.metric.received`
- `device.bound`
- `device.unbound`

## 分布式注意事项

- 设备上报必须带设备凭证、时间戳和序列号。
- 同一设备数据进入 Kafka 时应以 `device_id` 作为 partition key。
- 设备绑定接口需要防重复绑定。
- 设备离线状态不能只依赖单次断连，应结合心跳 TTL 判断。
