# reporting 模块

## 职责

- 单次训练报告查询。
- 周报、月报。
- 用户能力画像。
- 趋势分析。
- 教练看板。
- 运营统计。

## 技术选型

- PostgreSQL / MySQL：报告元数据和快照。
- TimescaleDB：指标聚合查询。
- Redis：热点报告缓存。
- ClickHouse：后期大规模 OLAP 选型。

## 为什么这样选

报告查询应该优先读取聚合和快照，不应每次扫描原始高频数据。早期可以用 TimescaleDB 和业务库完成，后期数据规模扩大再引入 ClickHouse。

## 核心数据

- `training_reports`
- `user_performance_profiles`
- `analytics_snapshots`
- `coach_dashboard_metrics`

## 事件

- `report.snapshot.requested`
- `report.snapshot.generated`
- `report.dashboard.refreshed`

## 分布式注意事项

- 报告生成必须幂等。
- 报告内容需要记录生成来源、模型版本和数据时间范围。
- 长耗时分析任务不能阻塞 API。
- 统计结果需要区分实时值和离线快照。
