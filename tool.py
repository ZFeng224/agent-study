from db import get_recent_conversations


def tool_get_recent(limit = 5):
    rows = get_recent_conversations(limit)
    lines = []
    for row in rows:
        lines.append(f"#{row['id']} {row['question']} {row['created_at']}")
    return "\n".join(lines)

def run_tool(name,args):
    if name == "tool_get_recent":
        return tool_get_recent(**args)
    raise ValueError(f"未知工具: {name}")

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
    }
]

if __name__=="__main__":
    print(tool_get_recent(3))
    print(run_tool("tool_get_recent", {"limit": 2}))
    print(run_tool("不存在的工具", {}))