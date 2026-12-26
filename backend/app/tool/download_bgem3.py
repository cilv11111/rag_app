from modelscope.hub.snapshot_download import snapshot_download

# 下载模型到 D:/AI/model/bge-m3 文件夹（固定路径，便于 .env 直接引用）
model_dir = snapshot_download(
    model_id="BAAI/bge-m3",
    local_dir="D:/AI/model/bge-m3",
)
print(f"模型已下载到: {model_dir}")
