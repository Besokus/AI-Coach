# Workflow Classification (L0–L3)

## Level Definitions

| Level | Scope | Auto-Confirm | Examples |
|-------|-------|-------------|----------|
| **L0** | Read-only — docs, code reading, search, analysis | ✅ Auto | 阅读设计文档、搜索代码、分析架构、回答技术问题 |
| **L1** | Single-file changes, existing tests, simple bug fixes | ✅ Auto | 修改变量名、补充类型注解、修复单文件 bug、更新依赖版本 |
| **L2** | Multi-file changes, refactors, new features (within module) | ✅ Auto | 新增 API 端点、重构 service 层、跨 2-3 文件改动 |
| **L3** | Cross-module, breaking changes, dependency/intrastructure | ❌ Confirm | 新增数据库迁移、改模块间接口、引入新依赖、改部署配置 |

## DoD (Definition of Done)

Before marking any L1-L3 task complete:
- [ ] 改动后的代码可编译 / 通过已有测试
- [ ] 新代码不引入硬编码密钥
- [ ] 不引入未说明的新依赖
- [ ] 不留下 console.log / debug 语句
- [ ] 涉及数据变更时说明向后兼容性
