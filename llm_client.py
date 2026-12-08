import os
import time
import requests


def ask(question: str) -> str:
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        raise ValueError("没读到 ZHIPU_API_KEY，请先设置环境变量")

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

if __name__ == "__main__":
    print(ask("用一句话解释什么是 Agent"))