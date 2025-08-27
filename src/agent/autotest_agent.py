import logging
import time
from typing import List

from retrying import retry

from src.config import Config, CONFIG
from src.load.project_loader import ProjectLoader
from src.prompts.generate_java_code import (
    CODE_INTERPRETER_SYSTEM_PROMPT,
    CODE_INTERPRETER_CONTENT_PROMPT,
    GENERATE_TEST_CASE_SYSTEM_PROMPT,
    GENERATE_TEST_CASE_CONTENT_PROMPT,
    GENERATE_CODE_SYSTEM_PROMPT,
    INITIAL_GENERATE_CODE_CONTENT_PROMPT,
    INCREMENT_GENERATE_CODE_CONTENT_PROMPT,
)
from src.provider import DEFAULT_LLM
from src.provider.gpt_api import BaseLLM
from src.schema import Message, TestCases, GeneratedCode
from src.utils.code_utils import write_file, merge_and_save
from src.utils.output_utils import (
    extract_content_with_function_calling,
    extract_test_from_content,
)
from src.utils.token_counter import get_max_completion_tokens


class AutotestAgent:
    def __init__(self, config: Config = CONFIG, llm: BaseLLM = DEFAULT_LLM):
        # 加载配置，如果没有传入配置，则使用默认配置
        self.config = config
        self.project_loader = ProjectLoader(
            self.config.workspace,
            excluded_files=self.config.exclude_file,
            excluded_folder=self.config.exclude_folder,
        )
        self.llm = llm

    def explain(self, code, function_name) -> str:
        """解释代码的意图是什么"""
        system_msg = Message(
            role="system",
            name="code_interpreter_assistant",
            content=CODE_INTERPRETER_SYSTEM_PROMPT,
        )
        code_interpreter_content = CODE_INTERPRETER_CONTENT_PROMPT.format(
            code=code, function_name=function_name
        )
        content_msg = Message(
            role="user",
            name="code_interpreter_content",
            content=code_interpreter_content,
        )
        messages = [system_msg, content_msg]
        answer = self.llm.ask_batch(messages)
        return answer

    def generate_case(self, code, description) -> List[str]:
        """生成测试用例"""
        system_msg = Message(
            role="system",
            name="test_case_design_assistant",
            content=GENERATE_TEST_CASE_SYSTEM_PROMPT,
        )
        test_case_content = GENERATE_TEST_CASE_CONTENT_PROMPT.format(
            code=code, description=description
        )
        test_case_msg = Message(
            role="user", name="test_case_design_content", content=test_case_content
        )
        messages = [system_msg, test_case_msg]
        answer = self.llm.ask_batch(messages)
        # extract test case with function calling
        functions = [
            {
                "name": "get_test_cases",
                "description": "get test cases for a given code",
                "parameters": TestCases.schema_json(),
            },
        ]
        logging.info("start to extract test cases with function calling")
        res = extract_content_with_function_calling(
            functions, answer, target_field="cases"
        )
        return res if res else []

    def generate_code(
        self,
        test_cases: List[str],
        code: str,
        function_name: str,
        is_increment: bool = False,
    ) -> str:
        """生成代码"""
        system_msg = Message(
            role="system",
            name="test_code_generate_assistant",
            content=GENERATE_CODE_SYSTEM_PROMPT,
        )
        if is_increment:
            logging.info("generate code with increment mode")
            prompt = INCREMENT_GENERATE_CODE_CONTENT_PROMPT.format(
                code=code,
                function_name=function_name,
                test_cases=" ".join([str(case) for case in test_cases]),
            )
        else:
            logging.info("generate code with initial mode")
            prompt = INITIAL_GENERATE_CODE_CONTENT_PROMPT.format(
                code=code,
                function_name=function_name,
                test_cases=" ".join([str(case) for case in test_cases]),
            )
        content_msg = Message(
            role="user", name="test_code_generate_content", content=prompt
        )
        if (
            get_max_completion_tokens(
                [system_msg.raw(), content_msg.raw()], model=self.config.model_name
            )
            < 10
        ):
            logging.warning("file too long skip it")
            return ""
        messages = [system_msg, content_msg]
        answer = self.llm.ask_batch(messages)
        functions = [
            {
                "name": "get_test_code",
                "description": "get generated code and file name",
                "parameters": GeneratedCode.schema_json(),
            },
        ]
        logging.info("start to extract test code with function calling")
        res = extract_content_with_function_calling(
            functions, answer, target_field="res"
        )
        return res

    def evaluate(self):
        raise NotImplementedError

    def run(self):
        """编排整个流程"""
        start = time.time()
        # 1. 从workspace中加载项目
        program_files = self.project_loader.load()
        print(f"Loaded {len(program_files)} files.")
        # TODO: 并行化
        for file in program_files:
            logging.info(f"start to generate test code for {file.filename}")
            if file.structured():
                self.run_for_single_file(file)
            else:
                logging.warning(f"file {file.filename} cannot be structured, skip it")
            print("========================================")
        end = time.time()
        CONFIG.total_cost_time = end - start

    @retry(
        stop_max_attempt_number=3,
        wait_fixed=1000,
        retry_on_exception=lambda e: isinstance(e, KeyError),
    )
    def run_for_single_file(self, file):
        """
        为单个文件生成测试用例和测试代码
        当出现KeyError时，重试

        KeyError: function calling 返回的结果中没有res字段 或者部分信息没抽取到时进行重试
        """
        functions = file.load_functions()
        file_path = ""
        for index, func in enumerate(functions):
            function_name = func.function_name
            logging.info(f"start to generate test code for {function_name}")
            function_ast = func.structured()
            description = self.explain(file.file_content, function_name)
            test_cases = self.generate_case(str(function_ast), description)
            if index == 0:
                test_code = self.generate_code(
                    test_cases, file.file_content, function_name
                )
                file_path = self.config.target_folder / test_code["name"]
                logging.info(f"save test code to {file_path}")
                write_file(
                    file_path,
                    test_code["code"],
                )
            else:
                test_code = self.generate_code(
                    test_cases,
                    str(function_ast),
                    function_name,
                    is_increment=True,
                )
                tests = extract_test_from_content(test_code["code"])
                assert file_path != ""
                logging.info(f"save test code to {file_path} with increment mode")
                merge_and_save(
                    file_path,
                    "\n\n".join(tests),
                )


if __name__ == "__main__":
    agent = AutotestAgent(config=CONFIG)
    agent.run()
