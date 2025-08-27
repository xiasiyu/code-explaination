from src.agent.java_gen_agent import load_prompt
from src.generator.java_code_generator import JavaCodeGenerator

from src.load.project_loader import ProjectLoader
from src.tools.java_tools import JavaTools


def test_generate():
    # path = test_dir / "testfiles/service"
    loader = ProjectLoader(
        "/Users/kid/Documents/automation_test_god/tests/testfiles/service"
    )
    program_files = loader.load()
    file_01 = program_files[0]
    generator = JavaCodeGenerator()
    prompt = load_prompt("java")
    code = generator.generate(file_01.content, prompt)
    print(code)
    with open(
        "/Users/kid/Documents/automation_test_god/benchmarks/java/Order/src/test/java/com/tw/darkhorse/generated"
        + code["name"],
        "w",
        encoding="utf-8",
    ) as f:
        f.write(code["code"])
    java_tools = JavaTools()
    try:
        java_tools._run(
            project_path="/Users/kid/Documents/automation_test_god/benchmarks/java/Order"
        )
    except Exception as e:
        code = generator.retry_generate(str(e))
        print(code)
        with open(
            "/Users/kid/Documents/automation_test_god/benchmarks/java/Order/src/test/java/com/tw/darkhorse"
            "/generated" + code["name"],
            "w",
            encoding="utf-8",
        ) as f:
            f.write(code["code"])
