import os,requests
from tool import TOOLS,run_tool
import json

resp = requests.post(
    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['ZHIPU_API_KEY']}"},
    json={
        "model": "glm-4.7-flash",
        "messages": [{"role": "user", "content": "我最近问过哪 2 个问题？"}],
        "tools": TOOLS,
        "tool_choice": "auto",
    },
    timeout = 120
)

print(resp.status_code)
print(resp.text)

# message = {
#     "role": "assistant",
#     "content": None,
#     "tool_calls": [
#         {
#             "id": "call_123",
#             "type": "function",
#             "function": {
#                 "name": "tool_get_recent",
#                 "arguments": '{"limit": 2}',
#             },
#         }
#     ],
# }
data = resp.json()
message = data["choices"][0]["message"]
print(message)

call = message["tool_calls"][0]
name = call["function"]["name"]
args = json.loads(call["function"]["arguments"])
result = run_tool(name,args)
print(name,args)
print(result)