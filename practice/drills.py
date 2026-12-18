# 字符串练习：用 repr 看清空格和换行，再观察拆分与拼接。
# s = "  hello agent   \n"

# print(s)
# # repr把真实字符串输出
# print(repr(s))

# # strip不会改变原字符串 相当于生成了一个新的
# print(repr(s.strip()))

# print(repr(s))

# s = "answer,reason,score"

# # split按照传递的参数把字符串改成数组
# parts = s.split(",")

# print(parts)

# # join按照传递参数合成字符串
# print("-".join(parts))

# text = "```json\n{\"answer\": \"B\"}\n```"

# # 判断是否以某段开头
# print(text.startswith("```"))
# # 结尾
# print(text.endswith("```"))
# # 把一段文字换成另一段 replace原字符串还是不变
# print(text.replace("json","JSON"))
# print(repr(text))

# 字典练习：区分键不存在和键存在但值为 0 的情况。
# data = {"answer":"B","reason":"因为"}
# 安全取值,键不在会给默认值(和data["..."]取值的优势),不报错--(键,默认值)
# print(data.get("answer"))
# print(data.get("answer",""))
# print(data.get("score",""))
# 键不在会报错
# print[data["score"]]

# # 分别打印键、值、键值对
# print(list(data.keys()))
# print(list(data.values()))
# print(list(data.items()))

# # 数个数
# print(len(data))

# # 判断类型 返回T or F
# print(isinstance(data["answer"],str))
# print(isinstance(123,str))


# def safe_get(data,key,default=""):
#     # 有小bug 当值为0或false会返回default
#     # result = data.get(key)
#     # if not result:
#     #     return default
#     # return result

#     return data.get(key,default)

# print(safe_get({"a": 1}, "a"))
# print(safe_get({"a": 1}, "b", "无"))
# print(safe_get({"a": 0}, "a", "无"))

# def truncate(text:str,limit:int):
#     if len(text) > limit:
#         return text[:limit] + "..."
#     return text

# print(truncate("hello",10))
# print(truncate("hello world",5))

# # 以下是当前启用的练习：环境变量、文件路径和 HTTP 请求。
# import os
# import requests

# # environ 不是函数，是一个类 dict 的东西，装着所有环境变量
# print(os.environ.get("ZHIPU_API_KEY") is not None)
# print(os.environ.get("不存在的变量","默认值"))

# # 输出当前工作目录路径，就是终端现在所在的那个文件夹
# print(os.getcwd())

# # 判断文件或文件夹存不存在
# print(os.path.exists("tool.py"))

# # 把几段路径拼成完整路径，自动加分隔符
# print(os.path.join("notes","day9.md"))

# # get是获取传递来的数据 post是把数据推到服务器上
# resp = requests.get("https://httpbin.org/get",timeout=10)

# # 状态码：服务器返回的数字结果。200 成功，400 你请求写错了，429 限流，500 服务器自己出错
# print(resp.status_code)

# # 服务器返回的是 JSON 字符串，.json() 把它解析成 Python 的 dict，
# # 和 json.loads 干的是同一件事
# print(resp.json())

# # 是原始字符串：resp.text 是服务器返回的没解析的文字
# print(resp.text[:100])

# tools = ["tool_get_recent","tool_calculate"]
# for i,name in enumerate(tools):
#     print(i,name)
# print(len(tools))
# print("tool_calculate" in tools)
# print([t for t in tools if t.startswith("tool_c")])

# def count_up(n):
#     for i in range(n):
#         yield i

# def words():
#     yield "你"
#     yield "好"
#     yield "吗"


# for x in count_up(3):
#     print(x)

# for w in words():
#     print(w,end="")

# print()
# print(count_up(3))
# print(list(count_up(3)))

# import time
# def words():
#     for w in ["你","好","吗"]:
#         time.sleep(1)
#         yield w

# for w in words():
#     print(w,flush=True)

# import math
# def cosine(a,b):
#     dot = sum(x*y for x,y in zip(a,b))
#     na = math.sqrt(sum(x*x for x in a))
#     nb = math.sqrt(sum(y*y for y in b))
#     return dot / (na * nb)

# print(cosine([1,0],[1,0]))
# print(cosine([1,0],[0,1]))
# print(cosine([1,1],[1,0]))

# l = [1,2,3,4,5]
# print([n*n for n in l if n > 2])

results = {"documents": [["块1", "块2"]], "distances": [[0.38, 0.55]]}
print (results["documents"][0][0],end=" ")
print(results["distances"][0][0])

chunks = ["a","b","c"]
print([f"chunk-{n}" for n in range(len(chunks))])