from src.load.project_loader import ProjectLoader


def test_project_load_for_java():
    loader = ProjectLoader("tests/testfiles/service")
    program_files = loader.load()
    assert len(program_files) == 4
