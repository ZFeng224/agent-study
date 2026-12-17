import os
import mysql.connector
import json

# 统一建立 MySQL 连接；密码来自进程环境变量，不写在源码中。
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="agent_study",
    )


# 写入一条问答：SQL 参数单独传入，提交后取出新记录的 ID。
def save_conversation(question: str, answer: str, model: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO conversations (question, answer, model) VALUES (%s, %s, %s)",
        (question, answer, model),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


# 完整查询：包含回答正文和模型名。字典游标支持用列名取值。
def get_recent(limit: int = 5):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, question, answer, model, created_at "
        "FROM conversations ORDER BY id DESC LIMIT %s",
        (limit,),
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

# 摘要查询：只取 ID、问题和时间；finally 负责关闭当前查询的资源。
def get_recent_conversations(limit: int = 5) -> list[dict]:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, question, created_at FROM conversations ORDER BY id DESC LIMIT %s",
            (limit,),
        )
        results = cursor.fetchall()
        return results
    finally:
        cursor.close()
        conn.close()

# 把最近记录写到 JSON；default=str 用于处理时间等不能直接编码的值。
def export_conversations(path):
    recent_conversations = get_recent_conversations(20)
    with open(path,"w",encoding="utf-8") as f:
        json.dump(recent_conversations,f,ensure_ascii=False,indent=2,default=str)

if __name__ == "__main__":
    export_conversations("data/conversations.json")
    with open("data/conversations.json","r",encoding="utf-8") as f:
        data = json.load(f)
    print("读到",len(data),"条")
    print(data[0])