import os,requests
from tools.tool import TOOLS,run_tool
import json

def ask_agent(question, max_steps=5):
    messages = [{"role": "user", "content": question}]
    for step in range(max_steps):
        resp = requests.post(
            "https://open.bigmodel.cn/api/paas/v4/chat/completions",
            headers={"Authorization": f"Bearer {os.environ['ZHIPU_API_KEY']}"},
            json={"model": "glm-4.7-flash", "messages": messages, "tools": TOOLS},
            timeout=120,
        )
        if resp.status_code != 200:
            return f"模型请求失败: {resp.status_code}"
        message = resp.json()["choices"][0]["message"]
        messages.append(message)
        if not message.get("tool_calls"):
            return message["content"]
        for call in message["tool_calls"]:
            name = call["function"]["name"]
            args = json.loads(call["function"]["arguments"])
            result = run_tool(name, args)
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    return "超过最大步数，还没得出答案"

if __name__ == "__main__":
    print(ask_agent("帮我算一下 25 乘 4"))
    print(ask_agent("什么是 Agent？"))
