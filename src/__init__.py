import logging
import os

from dotenv import load_dotenv

ABS_PATH = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(ABS_PATH, os.pardir))
logging.basicConfig(level=logging.INFO)
# 设置log存储路径
# 检查是否存在log目录
log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log")
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# 配置logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "project.log")),
        logging.StreamHandler(),  # 如果您还希望将日志输出到控制台，可以添加这个handler
    ],
)

dotenv_path = os.path.join(PROJECT_DIR, ".env")
print(dotenv_path)
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path)
