# rag_app_v2 — 售后客服辅助台

把产品手册变成客服能直接查的工具：登录 → 提问 → 拿到手册原文答案和配图 → 点反馈 →
差评进主管的标注台 → 转成评测样本 → 量化验证检索效果有没有变好。

## 与 v1 的关系

本项目与 `../rag_app/`（v1）**并存运行，数据完全隔离**。

| 资源 | v1 | v2 |
|---|---|---|
| 后端端口 | 8000（导入）、8001（查询） | **8002**（单服务） |
| 前端端口 | — | **5174** |
| Mongo 库 | `kb002` | **`kb002_v2`** |
| Milvus 集合 | `kb_chunks`、`kb_item_names` | **`kb_chunks_v2`**、**`kb_item_names_v2`** |
| MinIO 桶 | `knowledge-base-files` | **`knowledge-base-files-v2`** |

Docker 数据库容器与 v1 **共用一套**（Milvus / Mongo / MinIO / etcd），只是命名空间不同。

## 目录

```
rag_app_v2/
├── backend/
│   ├── app/            FastAPI 服务与 RAG 链路
│   ├── prompts/        提示词模板
│   ├── tests/          后端测试（pytest）
│   └── pyproject.toml
├── frontend/           Vue 3 + Element Plus（Task 10 起）
├── doc/                手册语料（85 个 PDF）
└── .env                配置（不入库）
```

## 启动

见 `启动.md`（Task 17 完成后补全）。
