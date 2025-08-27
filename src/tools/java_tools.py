import os
import subprocess

from langchain.tools.base import ToolException


def validate_java_tool(project_path: str):
    try:
        code, output = run_gradle_test_in_docker("gradle", project_path)
        if code != 0:
            raise ToolException("Failed to run gradle test {}".format(output))
    except Exception as e:
        raise ToolException("Failed to run gradle test {}".format(e))


def run_gradle_test_in_docker(image_name: str, project_dir: str) -> (int, str):
    """
    Start a Docker container with the given image, mount the project directory,
    and run gradle test in that directory.

    Args:
    - image_name (str): Name of the docker image to run.
    - project_dir (str): Path to the project directory on the host.

    Returns:
    - int: Return code from the gradle test command.
    - str: Output (including errors) from the gradle test command.
    """
    gradle_cache_dir = os.path.join(os.path.expanduser("~"), ".gradle")

    # Start the Docker container, mount the project directory, and run `gradle test`
    cmd = f"docker run --rm -v {gradle_cache_dir}:/root/.gradle  -v {project_dir}:/app -w /app {image_name} test"

    # Capture the output of the command
    result = subprocess.run(
        cmd, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )

    # Return the exit code and combined stdout + stderr
    return result.returncode, result.stdout


def extract_error_info(gradle_output):
    # TODO: 优化提取错误信息的正则表达式
    # 定义一个正则表达式模式，用于匹配错误信息
    # 在这个例子中，我们假设错误信息始于一个文件路径（以冒号和一个数字结尾），然后跟随任意数量的非空白行，最后以一行以"error"或"错误"开头的行结束
    error_pattern = (
        r"(/[^:]+:\d+: (error|错误):[^\n]+\n(?:[^\n]*\n)*?)(?=\d+ (个错误|error))"
    )

    # 使用 re.findall 函数找到所有匹配的错误信息
    errors = re.findall(error_pattern, gradle_output, re.MULTILINE)

    if errors:
        return errors
    else:
        return gradle_output
