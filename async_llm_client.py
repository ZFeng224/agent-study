import asyncio
import os

import httpx


async def ask_async(question: str) -> str:
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        raise ValueError("没读到 ZHIPU_API_KEY，请先设置环境变量")

    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(
            "https://open.bigmodel.cn/api/paas/v4/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "glm-4.7-flash",
                "messages": [{"role": "user", "content": question}],
            },
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]


async def main():
    answer = await ask_async("用一句话解释什么是 Agent")
    print(answer)


if __name__ == "__main__":
    asyncio.run(main())