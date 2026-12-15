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


def safe_get(data,key,default=""):
    # 有小bug 当值为0或false会返回default
    # result = data.get(key)
    # if not result:
    #     return default
    # return result

    return data.get(key,default)

print(safe_get({"a": 1}, "a"))
print(safe_get({"a": 1}, "b", "无"))
print(safe_get({"a": 0}, "a", "无"))

def truncate(text:str,limit:int):
    if len(text) > limit:
        return text[:limit] + "..."
    return text

print(truncate("hello",10))
print(truncate("hello world",5))
