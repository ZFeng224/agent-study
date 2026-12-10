import os
import mysql.connector
import json

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="agent_study",
    )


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

def export_conversations(path):
    recent_conversations = get_recent_conversations(20)
    with open(path,"w",encoding="utf-8") as f:
        json.dump(recent_conversations,f,ensure_ascii=False,indent=2,default=str)

if __name__ == "__main__":
    export_conversations("conversations.json")
    with open("conversations.json","r",encoding="utf-8") as f:
        data = json.load(f)
    print("读到",len(data),"条")
    print(data[0])