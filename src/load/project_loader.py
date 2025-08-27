import os
from typing import List

from src.schema import ProgramFile


class ProjectLoader:
    """
    This class is used to load a project.
    Given a folder path, it will load all the files in the folder and return a list of ProgramFile objects.
    """

    def __init__(
        self,
        folder_path,
        excluded_files: List[str] = None,
        excluded_folder: List[str] = None,
        program_file_extension: List[str] = None,
    ):
        self.folder_path = os.path.abspath(folder_path)
        self.program_file_extension = program_file_extension
        if program_file_extension is None:
            self.program_file_extension = [".java"]
        self.excluded_files = excluded_files
        if excluded_files is None:
            self.excluded_files = []
        self.excluded_folder = excluded_folder
        if excluded_folder is None:
            self.excluded_folder = []

    def load(self) -> List[ProgramFile]:
        """
        Load all the files in the folder.
        :return: a list of ProgramFile objects
        """
        program_files = []
        for dirpath, _, filenames in os.walk(self.folder_path):
            last_folder_name = os.path.basename(dirpath)
            if last_folder_name in self.excluded_folder:
                continue
            for filename in filenames:
                if (
                    filename.endswith(tuple(self.program_file_extension))
                    and filename not in self.excluded_files
                ):
                    program_file_path = os.path.join(dirpath, filename)
                    program_file = ProgramFile(
                        filename=filename,
                        path=program_file_path,
                        language="java",
                        file_content="",
                    )
                    program_files.append(program_file)
        return program_files
