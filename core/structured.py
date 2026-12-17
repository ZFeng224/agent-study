import json
from core.llm_client import ask

# 先清理模型文本，再解析 JSON，并检查 answer 和 reason 是否存在、是否为字符串。
def parse_answer(text):
    data = json.loads(clean_json_text(text))          # 字符串 -> dict
    for field in ["answer", "reason"]:
        if field not in data:
            raise ValueError(f"缺少字段: {field}")
        if not isinstance(data[field],str):
            raise ValueError(f"{field} 类型错误，期望 str，实际 {type(data[field]).__name__}")
    return data

# 去掉首尾空白；如果以代码围栏开头，当前实现保留中间的行。
def clean_json_text(text):
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        lines = lines[1:-1]
        text = "\n".join(lines)
    return text

# 下方用固定字符串练习字段检查，不需要请求模型。
if __name__ == "__main__":
    # prompt = '只返回JSON，不要其他文字，格式：{"answer":"...","reason":"..."}。问题：Python 里 list 和 tuple 有什么区别？用一句话回答放进 answer，理由放进 reason。'
    # text = ask(prompt)
    # print("模型原始返回",text)
    # print("解析结果：",parse_answer(text))
    # print(clean_json_text("```json\n{\"answer\": \"B\"}\n```"))
    # print(clean_json_text('{"answer": "B"}'))
    # print(parse_answer('{"answer": "B", "reason": "因为"}'))
    # print(parse_answer('{"answer": "B"}'))
    print(parse_answer('{"answer": 123, "reason": "因为"}'))