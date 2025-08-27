import ast
import json
import logging
from typing import List, Union, Any

from pydantic import BaseModel, Field

from src.parser.java_parser import convert_java_code_to_ast_json, parse


class Message(BaseModel):
    role: str = Field(default="user")
    name: str = Field(default="")
    content: str = Field(default="")

    def raw(self):
        return {
            "role": self.role,
            "name": self.name,
            "content": self.content,
        }


class TestCase(BaseModel):
    name: str = Field(..., description="The name of the test case.")
    description: str = Field(
        ..., description="A detailed description of the test case."
    )

    @classmethod
    def schema(cls, by_alias=True):
        schema = super().schema(by_alias)
        schema.pop("title", None)
        return schema

    @classmethod
    def schema_json(cls, by_alias=True, **dumps_kwargs):
        schema_str = json.dumps(cls.schema(by_alias), **dumps_kwargs)
        return json.loads(schema_str)


class TestCode(BaseModel):
    code: str = Field(..., description="generated code")
    name: str = Field(..., description="name of test file")

    @classmethod
    def schema(cls, by_alias=True):
        schema = super().schema(by_alias)
        schema.pop("title", None)
        return schema

    @classmethod
    def schema_json(cls, by_alias=True, **dumps_kwargs):
        schema_str = json.dumps(cls.schema(by_alias), **dumps_kwargs)
        return json.loads(schema_str)


class GeneratedCode(BaseModel):
    res: TestCode = Field(
        ..., description="generated result for test code and filename"
    )

    @classmethod
    def schema(cls, by_alias=True):
        schema = super().schema(by_alias)
        schema.pop("title", None)
        return schema

    @classmethod
    def schema_json(cls, by_alias=True, **dumps_kwargs):
        schema_str = json.dumps(cls.schema(by_alias), **dumps_kwargs)
        return json.loads(schema_str)


class TestCases(BaseModel):
    cases: List[TestCase] = Field(
        ...,
        title="test cases",
        description="descriptions of cases needs to be tested",
        property="case",
    )

    @classmethod
    def schema(cls, by_alias=True):
        schema = super().schema(by_alias)
        schema.pop("title", None)
        return schema

    @classmethod
    def schema_json(cls, by_alias=True, **dumps_kwargs):
        schema_str = json.dumps(cls.schema(by_alias), **dumps_kwargs)
        return json.loads(schema_str)


class Program(BaseModel):
    filename: str
    path: str
    language: str

    def structured(self):
        pass

    def load_content(self):
        with open(self.path, "r", encoding="utf-8") as f:
            file_content = f.read()
            return file_content


class ProgramFunction(Program):
    class_content: Union[str, None]
    function_name: str
    function_content: str
    ast_json: str

    def structured(self):
        return self.ast_json


class ProgramFile(Program):
    file_content: str

    def __init__(self, **data: Any):
        super().__init__(**data)
        with open(self.path, "r", encoding="utf-8") as f:
            self.file_content = f.read()

    def raw(self):
        return self.file_content

    def structured(self) -> dict:
        if self.language == "python":
            parsed_ast = ast.parse(self.file_content)
            ast_json = python_to_json(parsed_ast)
            return ast_json
        if self.language == "java":
            logging.debug(f"parsing {self.filename}")
            structured = (
                convert_java_code_to_ast_json(parse(self.file_content))
                if self.file_content
                else None
            )
            return structured if structured else None

    def load_functions(self) -> List[ProgramFunction]:
        if self.language == "python":
            raise NotImplementedError
        elif self.language == "java":
            functions = []
            ast_json = self.structured()
            if ast_json is None:
                return functions
            assert isinstance(ast_json, dict)
            assert "class" in ast_json
            methods = ast_json["class"]["methods"]
            for method in methods:
                program_function = ProgramFunction(
                    filename=self.filename,
                    path=self.path,
                    language=self.language,
                    class_content=self.file_content,
                    function_name=method["name"],
                    function_content=str(method["body"]),
                    ast_json=json.dumps(method),
                )
                functions.append(program_function)
            return functions


def python_to_json(node):
    if isinstance(node, ast.AST):
        node_json = {"_type": node.__class__.__name__}
        for key in node._fields:
            node_json[key] = python_to_json(getattr(node, key))
        return node_json
    elif isinstance(node, list):
        return [python_to_json(item) for item in node]
    else:
        return node


if __name__ == "__main__":
    file = "/Users/kid/Documents/automation_test_god/workspace/Order/src/main/java/com/tw/darkhorse/repository/TicketOrderRepository.java"
    program_file = ProgramFile(
        filename="OrderServiceImpl.java", path=file, language="java", file_content=""
    )
    functions = program_file.load_functions()
    print(functions)
