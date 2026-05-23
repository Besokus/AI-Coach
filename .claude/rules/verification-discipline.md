# Verification Discipline

## Before Declaring Done

All L1-L3 tasks require at least one verification action matching the change scope:

| Change Type | Verification |
|-------------|-------------|
| Python code | `python -m compileall backend/app` 或 `pytest` |
| Config / env | 检查 .env.example 同步 |
| Documentation | 检查路径、标题、目录结构、中文表达和技术一致性 |
| Docker / infra | `docker-compose config` 验证语法 |
| Go code | `go vet ./...` (如果存在 Go 代码) |

## Output Format

For any verification failure:
1. Show the error
2. Diagnose root cause
3. Fix and re-verify
4. Only then mark done

If environment constraints prevent verification, state explicitly: what was NOT verified, why, and how to verify manually.
