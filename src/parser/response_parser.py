import json
import re


# TODO: replace with function calling
def extract_json_from_md(md_text):
    # 查找包含在 ```json 和 ``` 之间的文本
    match = re.search("```json(.+?)```", md_text, re.DOTALL)
    if match:
        json_str = match.group(1).strip()
        # 尝试解析json字符串
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            print("找到的文本无法被解析为json")
            return None
    else:
        print("没有找到json对象")
        return None


def extract_code_from_response_json(data):
    data_str = str(data)
    start_token = "{'res': {'code': '"
    end_token = "', 'name':"

    start_index = data_str.find(start_token) + len(start_token)
    end_index = data_str.find(end_token)

    code = data_str[start_index:end_index]
    return code
