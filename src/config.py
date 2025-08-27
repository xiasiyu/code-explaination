import abc
import os
from pathlib import Path


def get_project_root():
    """逐级向上寻找项目根目录"""
    current_path = Path.cwd()
    while True:
        if (
            (current_path / ".git").exists()
            or (current_path / ".project_root").exists()
            or (current_path / ".gitignore").exists()
        ):
            return current_path
        parent_path = current_path.parent
        if parent_path == current_path:
            raise Exception("Project root not found.")
        current_path = parent_path


PROJECT_ROOT = get_project_root()


class Singleton(abc.ABCMeta, type):
    """
    Singleton metaclass for ensuring only one instance of a class.
    """

    _instances = {}

    def __call__(cls, *args, **kwargs):
        """Call method for the singleton metaclass."""
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class Config(metaclass=Singleton):
    def __init__(self):
        self.model_name = os.getenv("MODEL_NAME", "gpt-4-0613")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.openai_api_type = os.getenv("OPENAI_API_TYPE", "open_ai")
        self.workspace = os.getenv("WORKSPACE")
        self.target_folder = os.getenv("TARGET_FOLDER")
        self.calc_usage = os.getenv("CALC_USAGE", True)
        self.exclude_file = os.getenv(
            "EXCLUDE_FILE",
            [
                "DarkhorseApplication.java",
                "BaseJpaRepositoryImpl.java",
                "OrderEventSender.java",
            ],
        )
        self.exclude_folder = os.getenv(
            "EXCLUDE_FOLDER",
            [
                "target",
                "build",
                "out",
                "generated",
                "common",
                "config",
                "dto",
                "entity",
                "enums",
                "exception",
                "mapper",
            ],
        )
        if not self.workspace:
            self.workspace = PROJECT_ROOT / "workspace"
        if not self.target_folder:
            self.target_folder = self.workspace / "tests"
            if not self.target_folder.exists():
                self.target_folder.mkdir()
        self.max_tokens_rsp = os.getenv("MAX_TOKEN")
        self.total_cost = 0
        self.total_cost_time = 0
        self.max_budget = os.getenv("MAX_BUDGET", 100.0)


CONFIG = Config()
