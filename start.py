import os
import sys

# 添加项目根目录到sys.path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.append(project_root)

# 导入并运行src/run.py
from src import run


def main():
    run.main()


if __name__ == "__main__":
    main()
