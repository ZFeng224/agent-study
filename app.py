import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from db import save_conversation
from llm_client import ask

app = FastAPI()

MODEL = "glm-4.7-flash"

# 智谱还不通时，先用固定假回答跑通“接口 + 存库”；
# 模型通了再改回 False。改完要重启 uvicorn 才生效。
USE_FAKE_ANSWER = False
FAKE_ANSWER = "（测试回答）模型暂时不可用，这是用来跑通接口和存库的固定回答。"


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    id: int


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask_endpoint(req: AskRequest):
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question 不能为空")

    try:
        answer = FAKE_ANSWER if USE_FAKE_ANSWER else ask(question)
    except requests.exceptions.HTTPError as e:
        if e.response is not None and e.response.status_code == 429:
            raise HTTPException(
                status_code=429,
                detail="模型现在限流了，等几分钟再试一次，这条没有存库。",
            )
        raise HTTPException(status_code=502, detail=f"模型服务返回错误：{e}")
    except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError):
        raise HTTPException(
            status_code=504,
            detail="模型响应超时（120 秒没回来），等一会儿再试一次，这条没有存库。",
        )

    new_id = save_conversation(question, answer, MODEL)
    return {"answer": answer, "id": new_id}