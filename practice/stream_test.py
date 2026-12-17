import os,requests
import json

resp = requests.post(
    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
    headers={"Authorization":f"Bearer {os.environ['ZHIPU_API_KEY']}"},
    json={
        "model": "glm-4.7-flash",
        "messages": [{"role": "user", "content": "用一句话介绍你自己"}],
        "stream": True,
    },
    stream=True,
    timeout=120,
)

print(resp.status_code)
for line in resp.iter_lines():
    if not line:
        continue
    text = line.decode("utf-8")
    if not text.startswith("data:"):
        continue
    payload = text[5:].strip()
    if payload == "[DONE]":
        break
    data = json.loads(payload)
    delta = data["choices"][0]["delta"]
    piece = delta.get("content","")
    print(piece,end="",flush=True)
print()