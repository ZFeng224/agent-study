import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from core.llm_client import ask
from data.db import get_recent_conversations,save_conversation
# 日志
import logging
import time

from core.agent import ask_agent

from fastapi.responses import StreamingResponse
from core.llm_client import stream_answer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI()

MODEL = "glm-4.7-flash"

# 智谱还不通时，先用固定假回答跑通“接口 + 存库”；
# 模型通了再改回 False。改完要重启 uvicorn 才生效。
USE_FAKE_ANSWER = False
FAKE_ANSWER = "（测试回答）模型暂时不可用，这是用来跑通接口和存库的固定回答。"


# 两个模型分别声明请求正文和成功响应的字段。
class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    id: int


# 健康检查只返回固定状态，不调用模型或数据库。
@app.get("/")
def health():
    return {"status": "ok"}


# POST 处理问答入口；先清理首尾空白，再拦截空问题。
@app.post("/ask", response_model=AskResponse)
def ask_endpoint(req: AskRequest):
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question 不能为空")
    
    start = time.perf_counter()
    logger.info("收到问题: %s",question[:50])

    # 测试开关只决定回答来源；异常分支把上游错误转换成 HTTP 响应。
    try:
        answer = FAKE_ANSWER if USE_FAKE_ANSWER else ask(question)
    except requests.exceptions.HTTPError as e:
        if e.response is not None and e.response.status_code == 429:
            logger.warning("模型限流429,耗时 %.2fs",time.perf_counter() - start)
            raise HTTPException(
                status_code=429,
                detail="模型现在限流了，等几分钟再试一次，这条没有存库。",
            )
        logger.error("模型服务错误: %s",e)
        raise HTTPException(status_code=502, detail=f"模型服务返回错误：{e}")
    except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError):
        raise HTTPException(
            status_code=504,
            detail="模型响应超时（120 秒没回来），等一会儿再试一次，这条没有存库。",
        )
    new_id = save_conversation(req.question, answer, MODEL)
    logger.info("回答成功 id=%s 耗时 %.2fs", new_id, time.perf_counter() - start)
    return {"answer": answer, "id": new_id}

# GET 读取最近的会话摘要，limit 控制条数。
@app.get("/conversations")
def get_result(limit: int = 5):
    return get_recent_conversations(limit)

@app.post("/agent")
def agent_ask(req:AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400,detail="问题不能为空")
    answer = ask_agent(req.question)
    return {"answer":answer}

@app.post("/ask/stream")
def ask_stream(req: AskRequest):
    return StreamingResponse(stream_answer(req.question),media_type="text/plain; charset=utf-8")