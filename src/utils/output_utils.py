import logging
import re

import openai
from retrying import retry


@retry(stop_max_attempt_number=3, wait_fixed=1000)
def extract_content_with_function_calling(functions, content, target_field):
    result = openai.ChatCompletion.create(
        model="gpt-3.5-turbo-0613",
        messages=[{"role": "user", "content": content}],
        functions=functions,
        function_call="auto",
    )
    message = result["choices"][0]["message"]
    try:
        return eval(message["function_call"]["arguments"])[target_field]
    except Exception as exp:
        logging.error(f"extract content with function calling error: {exp}")
        return {}


def extract_test_from_content(content) -> list[str]:
    # 定义一个正则表达式来匹配 @Test 下面的方法
    pattern = r"(@Test\s*(?:[^\{]*\{[^@]*?\}))"

    # 使用re.findall()来查找所有匹配的字符串
    matches = re.findall(pattern, content, re.DOTALL)

    return [adjust_indentation_correctly(test) for test in matches]


def adjust_indentation_correctly(test_str: str) -> str:
    # Split the test string into lines
    lines = test_str.split("\n")

    # Determine the initial indentation (assuming the second line contains the method signature)
    initial_indent = len(lines[1]) - len(lines[1].lstrip())

    # Adjust the indentation for each line
    adjusted_lines = [
        line[initial_indent:] if line.startswith(" " * initial_indent) else line
        for line in lines
    ]

    return "\n".join(adjusted_lines)
