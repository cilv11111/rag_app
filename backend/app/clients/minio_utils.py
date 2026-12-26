# 导入Python内置模块
import os
import json
# 导入MinIO官方Python SDK核心类
from minio import Minio
from minio.error import S3Error, MinioException
import urllib3
from urllib3.util import Retry, Timeout
# 项目内部配置与日志
from app.conf.minio_config import minio_config
from app.core.logger import logger

# 配置参数导入到 .env
# 本次要获取minio的客户端，并且创建好桶和设置桶的访问权限（备用）
#1. 相当于你登录了minio
# 短超时 + 少量重试：MinIO 不可达时不要在导入期长时间阻塞（默认会等 36s 以上）
minio_client = Minio(
    # 端点
    endpoint=minio_config.endpoint,
    # 账号
    access_key=minio_config.access_key,
    # 密码
    secret_key=minio_config.secret_key,
    secure=False, # 使用http协议  True https协议
    http_client=urllib3.PoolManager(
        timeout=Timeout(connect=2, read=5),
        retries=Retry(total=1, backoff_factor=0.2),
    )
)

# 2. 创建一个桶
# 没有才创建桶
bucket_name = minio_config.bucket_name

# 导入期初始化桶：只吞掉「连接/服务」类错误，让配置类错误（缺端点、缺密钥、
# 桶名非法等 ValueError/TypeError）照常冒泡，避免把配置错误伪装成"不可达"
try:
    if not minio_client.bucket_exists(bucket_name):
        # 不存在桶，创建，并设置访问权限
        minio_client.make_bucket(bucket_name)
        # 设置桶的访问权限
        bucket_policy = {
            "Version": "2012-10-17",
            "Statement": [{
                "Effect": "Allow",
                "Principal": {"AWS": ["*"]},  # *表示所有匿名用户（S3兼容标识）
                "Action": ["s3:GetObject"],  # 仅授权文件获取/访问操作
                "Resource": [f"arn:aws:s3:::{bucket_name}/*"]
            }]
        }
        minio_client.set_bucket_policy(bucket_name,json.dumps(bucket_policy))
except (urllib3.exceptions.HTTPError, S3Error, MinioException, OSError) as e:
    logger.warning(
        f"MinIO 导入期初始化失败（端点 {minio_config.endpoint}）："
        f"{type(e).__name__}: {str(e)[:200]}。服务仍可启动，"
        f"上传功能将在调用时报告该错误。"
    )

def get_minio_client():
    return minio_client