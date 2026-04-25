# metrics 模块

## 职责

- 定义统一运动指标模型。
- 接收清洗任务结果。
- 批量写入时序数据库。
- 降采样和连续聚合。
- 训练 session 摘要指标。
- 数据冷热分层和保留策略。

## 技术选型

- TimescaleDB：优先时序数据库。
- Kafka Consumer：消费设备数据和清洗事件。
- Polars / Pandas：离线或批量分析。
- Redis：训练中实时窗口缓存。

## 为什么这样选

运动数据天然按时间查询，TimescaleDB 支持 hypertable、压缩、连续聚合和 SQL 分析，适合当前业务数据与时序数据有关联查询的场景。

## 核心数据

- `raw_metrics`
- `normalized_metrics`
- `aggregated_metrics_1m`
- `aggregated_metrics_1h`
- `session_summary_metrics`

## 事件

- `metrics.raw_received`
- `metrics.normalized`
- `metrics.session_summarized`

## 分布式注意事项

- 禁止业务 API 逐条同步写入高频时序点。
- Consumer 应批量写入 TimescaleDB。
- 原始数据设置短期保留策略。
- 查询报表优先读聚合数据，不扫描全部原始数据。
- 消费端必须处理重复事件和乱序事件。
