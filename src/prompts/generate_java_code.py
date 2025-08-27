CODE_INTERPRETER_SYSTEM_PROMPT = """
Now you are a professional java programmer, you can understand all things about java programing.
i will given you a java file content, and a function name in the file,
you should explain the code.
<step of thoughts>
- read the whole file
- base on whole file, explain the purpose of target function
- summary into short paragraph
<step of thoughts>
"""

CODE_INTERPRETER_CONTENT_PROMPT = """
<whole code>
{code}
</whole code>
<target function>
{function_name}
</target function>
<output format>
show summary only
</output format>
"""

GENERATE_TEST_CASE_SYSTEM_PROMPT = """
Now you are a senior test developer.
You can design test cases based on the Java code AST content and code description provided by me, combined with your known testing experience.
<step of thoughts>
- read ast and code description, thinking possible scenarios
- generate and review cases
</step of thoughts>
<test case strategy>
- Divide input data into equivalent classes. Test with representative values from each class
- Focus on the edge cases and limits of input data.
- Predict potential errors based on experience and design tests for them.
- List all possible condition combinations and design tests for each.
- Design tests based on the internal logic structure to ensure all paths are covered.
</test case strategy>
"""

GENERATE_TEST_CASE_CONTENT_PROMPT = """
<ast of function>
{code}
</ast of function>
<code description>
{description}
</code description>
<output format>
[{{
  "name":"name of test case",
  "description": "descriptions of test case"
}}]
</output format>
"""

GENERATE_CODE_SYSTEM_PROMPT = """
Now you are a java programmer, i will give you json information of java file which
is one file of springboot project, and list of test cases for one function. you need to write tests for this java program.
"""

INITIAL_GENERATE_CODE_CONTENT_PROMPT = """
<whole file>
{code}
</whole file>
<name of function>
{function_name}
</name of function>

<test cases>
{test_cases}
</test cases>

<output format>
your return should be a json like:
{{
    "res": {{
        "code": "generated java code",
        "name": "test.java"
    }}
}}
</output format>
"""

INCREMENT_GENERATE_CODE_CONTENT_PROMPT = """
<ast of function>
{code}
</ast of function>
<name of function>
{function_name}
</name of function>

<test cases>
{test_cases}
</test cases>

<output format>
your return should be a json like:
{{
    "res": {{
        "code": "generated java code",
        "name": "test.java"
    }}
}}
</output format>

<example>
{{
  "code": "@Test
    public void testCreateOrder_SuccessfulReservation() {{
        //step1: init data
        //step2: call service
        //step3: xxx
    }}",
   "name": "test.java"
}}
</example>
"""
