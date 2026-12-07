import os
import requests


def ask(question: str) -> str:
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        raise ValueError("没读到 ZHIPU_API_KEY，请先设置环境变量")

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


if __name__ == "__main__":
    print(ask("什么是RAG"))