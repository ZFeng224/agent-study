import os,requests
from tool import TOOLS,run_tool
import json

messages = [{"role":"user","content":"帮我算一下123乘456"}]
resp = requests.post(
    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['ZHIPU_API_KEY']}"},
    json={
        "model": "glm-4.7-flash",
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto",
    },
    timeout = 120
)

print(resp.status_code)
print(resp.text)
data = resp.json()
message = data["choices"][0]["message"]
print(message)
messages.append(message)
print(messages)

call = message["tool_calls"][0]
name = call["function"]["name"]
args = json.loads(call["function"]["arguments"])
result = run_tool(name,args)
print(name,args)
print(result)

messages.append({
    "role" : "tool",
    "tool_call_id" : call["id"],
    "content" : result
})

resp2 = requests.post(
    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
    headers={"Authorization": f"Bearer {os.environ.get('ZHIPU_API_KEY')}"},
    json = {"model": "glm-4.7-flash","messages": messages,"tools": TOOLS},
    timeout=120
)
print(resp2.status_code)
if resp2.status_code != 200:
    print(resp2.text)
else:
    print(resp2.json()["choices"][0]["message"]["content"])