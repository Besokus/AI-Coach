# training 模块

## 职责

- 动作库管理。
- 动作标准管理。
- 训练计划模板。
- 用户训练计划。
- 训练会话开始、结束和状态流转。
- 训练结果摘要。

## 技术选型

- FastAPI Router：训练计划和训练会话 API。
- SQLAlchemy Async：业务数据持久化。
- Kafka / Redis Stream：训练状态事件。
- Redis：训练中的短期状态缓存。

## 为什么这样选

训练计划和动作库属于结构化业务数据，适合关系数据库。训练开始、结束、报告生成等动作会触发多个模块协作，适合通过事件解耦。

## 核心数据

- `exercise_library`
- `exercise_standards`
- `training_plans`
- `training_plan_items`
- `training_sessions`
- `training_session_results`

## 事件

- `training.session.started`
- `training.session.ended`
- `training.plan.assigned`
- `training.result.updated`

## 分布式注意事项

- 训练会话状态建议使用状态机，避免非法状态跳转。
- `training.session.ended` 事件可能重复消费，报告生成必须幂等。
- 训练结束后先保存基础摘要，再异步生成 AI 报告。
- 不在训练结束接口中同步等待大模型完成。
