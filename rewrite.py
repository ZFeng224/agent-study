from tool import tool_calculate,tool_get_recent
# from structured import clean_json_text
# import json

# def parse_answer(text):
#     data = json.loads(clean_json_text(text))
#     for key in ["answer","reason"]:
#         if key not in data:
#             raise ValueError(f"{key}缺失！")
#         if not isinstance(data[key],str):
#             raise ValueError(f"{key}不对,期望str,实际{type(data[key]).__name__}")
#     return data

# print(parse_answer('{"answer":123,"reason":"原因"}'))

def run_tool(text,args):
    if text == "tool_get_recent":
        return tool_get_recent(**args)
    elif text == "tool_calculate":
        return tool_calculate(**args)

    raise ValueError(f"未知工具{text}")
