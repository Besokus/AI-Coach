from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db
from app.routers import auth

# 创建 FastAPI 应用
app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
    description="IntelliCore Tech 后台管理平台 API",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# ============ CORS 中间件 ============
# 配置跨域资源共享，允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",      # 本地开发
        "http://localhost:5173",      # Vite 默认端口
        "https://admin.intellicoretech.cn",  # 生产环境
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============ 应用启动和关闭事件 ============

@app.on_event("startup")
async def startup_event():
    """应用启动时初始化数据库"""
    print("应用启动中...")
    await init_db()
    print("数据库表已初始化")


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时清理资源"""
    print("应用关闭中...")


# ============ 注册路由 ============

app.include_router(auth.router)

# 其他路由待添加：
# app.include_router(users.router)
# app.include_router(files.router)
# app.include_router(admin.router)
# app.include_router(ws.router)


# ============ 根路由 ============

@app.get("/", tags=["Health"])
async def root():
    """
    根路由（健康检查）。
    
    返回：
        dict: API 基本信息
    """
    return {
        "message": "IntelliCore Tech API",
        "version": settings.APP_VERSION,
        "docs": "/docs",  # Swagger UI
        "redoc": "/redoc"  # ReDoc
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """
    健康检查端点。
    
    返回：
        dict: 状态信息
    """
    return {
        "status": "ok",
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
