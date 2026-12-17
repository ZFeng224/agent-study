# agent-study 阅读指南

按想弄清楚的问题选一条路线，不需要一口气读完所有文件。

| 想看什么 | 建议顺序 |
| --- | --- |
| 模型怎样调用 Python 工具 | `agent.py` → `tool.py` → `agent.py` 的第二次请求 |
| 问答接口和数据库怎么接起来 | `app.py` → `llm_client.py` / `db.py` |
| 如何把模型文字变成可检查的数据 | `structured.py` → `drills.py` 里的字符串和字典练习 |
| 如何用命令行或异步方式请求模型 | `chat.py` / `async_llm_client.py` |
| 如何把导出的记录转成对象 | `db.py` 的导出函数 → `model.py` |

## 先看工具调用的消息顺序

1. 用户给出问题；第一次请求顺带告诉模型有哪些工具。
2. 模型返回调用请求。Python 把 `arguments` 从 JSON 字符串转成字典，再交给 `run_tool`。
3. Python 把结果添加为 `role: tool` 的消息，并把 `tool_call_id` 对应到模型给出的那次调用。
4. 第二次请求带上这些消息，模型才能根据工具返回的内容作答。

记住：`TOOLS` 是给模型看的工具说明，`run_tool` 是本地实际调用函数的入口。
`rewrite.py` 是分发逻辑的练习，不是 `agent.py` 使用的分发入口。
