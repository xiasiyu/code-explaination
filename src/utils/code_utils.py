import logging
import textwrap


def is_python_code(code):
    return "def " in code and "import" in code


def is_java_code(code):
    return "public class" in code or "private class" in code


def find_last_brace_position(java_code):
    brace_count = 0
    position = -1
    for i, char in enumerate(reversed(java_code)):
        if char == "}":
            brace_count -= 1
        elif char == "{":
            brace_count += 1

        if brace_count == -1:
            position = len(java_code) - i - 1
            break
    return position


def merge_code(previous, current):
    # Check for empty or None code
    if not previous or not current:
        raise ValueError("One or both of the code snippets are empty or None.")

    # Check for Python code
    if is_python_code(previous):
        return previous + "\n\n" + current

    # Check for Java code
    if is_java_code(previous):
        index = find_last_brace_position(previous)
        if index == -1:
            raise ValueError("Mismatched braces in the Java code.")

        # Maintain consistent indentation
        indented_code = textwrap.indent(current, "    ")
        return previous[:index] + "\n\n" + indented_code + "\n}"

    # If no specific language matched, append the code as it is
    return previous + "\n\n" + current


def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def write_file(file_path, content):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
    except FileNotFoundError:
        logging.warning(f"File {file_path} not found, create it.")
        # 如果文件不存在，创建文件
        with open(file_path, "w+", encoding="utf-8") as file:
            file.write(content)


def merge_and_save(file_path, new_code):
    # 读取现有的文件内容
    existing_code = read_file(file_path)

    # 合并现有代码和新的测试代码
    merged_code = merge_code(existing_code, new_code)

    # 将合并后的代码写回文件
    write_file(file_path, merged_code)
