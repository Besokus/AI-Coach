# identity 模块

## 职责

- 用户注册、登录、注销。
- JWT 和刷新令牌。
- 角色、权限、后台管理权限。
- 用户基础档案。
- 教练和用户绑定关系。

## 技术选型

- FastAPI Router：对外提供认证和用户接口。
- SQLAlchemy Async：访问业务主库。
- Redis：验证码、短期登录状态、限流、幂等。
- JWT：无状态身份凭证。

## 为什么这样选

用户和权限属于强业务一致性模块，适合放在 PostgreSQL 或当前 MySQL 业务库中。验证码和短期状态生命周期短，适合 Redis。

## 核心数据

- `users`
- `roles`
- `permissions`
- `user_roles`
- `user_profiles`
- `coach_user_relations`

## 分布式注意事项

- 登录、注册、验证码接口需要限流。
- 注册接口需要幂等，避免重复创建用户。
- 权限变更后需要刷新缓存或设置较短缓存 TTL。
- 后台敏感操作必须记录审计日志。
