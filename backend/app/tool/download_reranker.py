from modelscope.hub.snapshot_download import snapshot_download

# 下载重排序模型到 D:/AI/model/bge-reranker-large 文件夹（固定路径，便于 .env 直接引用）
model_dir = snapshot_download(
    model_id="BAAI/bge-reranker-large",
    local_dir="D:/AI/model/bge-reranker-large",
)
print(f"模型已下载到: {model_dir}")
