# Getting the absolute path of the current file's directory
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

ABS_PATH = os.path.dirname(os.path.abspath(__file__))

# Getting the absolute path of the project's root directory
PROJECT_DIR = os.path.abspath(os.path.join(ABS_PATH, os.pardir, os.pardir))

dotenv_path = os.path.join(PROJECT_DIR, "tests", "integration_test", ".env")


def _load_env() -> None:
    if os.path.exists(dotenv_path):
        load_dotenv(dotenv_path)


_load_env()


@pytest.fixture(scope="session")
def test_dir() -> Path:
    return Path(os.path.join(PROJECT_DIR, "tests"))

