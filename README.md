# agent-study

这是一个 Agent 求职者的起点，是他的第一个项目，希望对你有作用。
功能：调用大模型回答问题，问答存入 MySQL，可以查询最近记录。


## 环境安装
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

环境变量
- ZHIPU_API_KEY：你的大模型 API Key
- MYSQL_PASSWORD：你的 MySQL 密码
- 在 MySQL 里先建 agent_study 库和 conversations 表

启动
bash
python -m uvicorn api.app:app --reload
打开 http://127.0.0.1:8000/docs
POST /ask 提问存库
POST /agent 工具调用问答
GET /conversations 查最近记录