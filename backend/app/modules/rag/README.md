# rag 模块

## 职责

- 知识文档上传。
- 文档解析。
- 文档切片。
- Embedding 任务。
- 向量入库。
- 向量检索。
- 检索日志和引用来源管理。

## 技术选型

- pgvector：MVP 阶段优先，减少基础设施复杂度。
- Qdrant：中期向量库选择。
- LangChain / LlamaIndex：文档加载、切片和检索编排。
- Object Storage：保存原始文档和附件。

## 为什么这样选

RAG 早期不宜引入过重基础设施。pgvector 可以和 PostgreSQL 共用数据库。规模扩大后，再迁移到 Qdrant 或 Milvus。

## 核心数据

- `knowledge_documents`
- `knowledge_chunks`
- `embedding_jobs`
- `rag_query_logs`

## 事件

- `rag.document_uploaded`
- `rag.embedding_requested`
- `rag.embedding_completed`
- `rag.embedding_failed`

## 分布式注意事项

- 文档上传和 Embedding 必须异步化。
- Embedding 任务需要幂等，避免重复计费和重复入库。
- 文档切片算法和 embedding 模型需要记录版本。
- 删除文档时需要同步删除 chunk 和向量。
