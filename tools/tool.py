from data.db import get_recent_conversations


# 把数据库返回的记录整理成逐行文本，作为工具结果。
def tool_get_recent(limit = 5):
    rows = get_recent_conversations(limit)
    lines = []
    for row in rows:
        lines.append(f"#{row['id']} {row['question']} {row['created_at']}")
    return "\n".join(lines)

# 根据 op 进入对应的计算分支；返回值是供模型读取的文本。
def tool_calculate(a,b,op):
    if op == "+":
        return str(a + b)
    elif op == "-":
        return str(a - b)
    elif op == "*":
        return str(a * b)
    elif op == "/":
        if b == 0:
            return "错误:除数不能为0"
        return str(a / b)
    return f"错误：不支持的运算符{op}"

# 只分发到这里明确列出的工具；**args 把模型给出的字典拆成具名参数。
def run_tool(name,args):
    if name == "tool_get_recent":
        return tool_get_recent(**args)
    elif name == "tool_calculate":
        return tool_calculate(**args)
    raise ValueError(f"未知工具: {name}")

# 发给模型的工具目录：说明工具名称、用途、参数类型和必填项，不执行函数。
TOOLS = [
    {
        "type" : "function",
        "function" : {
            "name" : "tool_get_recent",
            "description" : "这是一个方法，能够从数据库获得最近的问答内容,当用户问之前聊过什么时候使用",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "limit" : {
                        "type" : "integer",
                        "description" : "调用该工具时需要传入的参数，决定从数据库中取得多少行数据",
                    }
                },
                "required" : [],
            },
        } ,
    },

    {
        "type" : "function",
        "function" : {
            "name" : "tool_calculate",
            "description" : "这是一个方法，能够计算加减乘除,需要计算的时候调用",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "a" : {
                        "type" : "number",
                        "description" : "算式前一个数字",
                    },
                    "b" : {
                        "type" : "number",
                        "description" : "算式后一个数字",
                    },
                    "op" : {
                        "type" : "string",
                        "description" : "'+','-','*','/'"
                    },
                },
                "required" : ["a","b","op"],
            },
        } ,
    },
]

if __name__=="__main__":
    print(run_tool("tool_calculate", {"a": 123, "b": 456, "op": "*"}))
    print(run_tool("tool_calculate", {"a": 1, "b": 0, "op": "/"}))