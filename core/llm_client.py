import os
import time
import requests
import json

# 同步模型客户端：读取环境变量，发送问题，返回第一条候选消息的正文。
def ask(question: str) -> str:
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        raise ValueError("没读到 ZHIPU_API_KEY，请先设置环境变量")

    # 最多尝试三次；只有限流、读取超时或连接错误会进入等待重试。
    for attempt in range(3):
        try:
            resp = requests.post(
                "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "glm-4.7-flash",
                    "messages": [{"role": "user", "content": question}],
                },
                timeout=60,
            )
            # 先检查 HTTP 状态；错误由下方的异常分支处理。
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]
        except (requests.exceptions.HTTPError, requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError) as e:
            is_429 = isinstance(e, requests.exceptions.HTTPError) and e.response is not None and e.response.status_code == 429
            is_timeout = isinstance(e, (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError))
            if (is_429 or is_timeout) and attempt < 2:
                wait = 10 * (attempt + 1)
                print(f"遇到限流/超时，等 {wait} 秒再试一次...")
                time.sleep(wait)
                continue
            raise

def stream_answer(question):
    resp = requests.post(
        " https://open.bigmodel.cn/api/paas/v4/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['ZHIPU_API_KEY']}"},
        json={
            "model": "glm-4.7-flash",
            "messages": [{"role": "user","content": question}],
            "stream": True,
        },
        stream=True,
        timeout=120
    )
    if resp.status_code != 200:
        yield f"模型请求失败：{resp.status_code}"
        return 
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
        if piece:
            yield piece

if __name__ == "__main__":
    print(ask("用一句话解释什么是 Agent"))