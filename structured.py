import json
from llm_client import ask

def parse_answer(text):
    data = json.loads(text)          # 字符串 -> dict
    for field in ["answer", "reason"]:
        if field not in data:
            raise ValueError(f"缺少字段: {field}")
    return data

if __name__ == "__main__":
    prompt = '只返回JSON，不要其他文字，格式：{"answer":"...","reason":"..."}。问题：Python 里 list 和 tuple 有什么区别？用一句话回答放进 answer，理由放进 reason。'
    text = ask(prompt)
    print("模型原始返回",text)
    print("解析结果：",parse_answer(text))