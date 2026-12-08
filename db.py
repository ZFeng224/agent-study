import os
import mysql.connector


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


if __name__ == "__main__":
    new_id = save_conversation("什么是 Agent？", "测试回答", "glm-4.7-flash")
    print("插入成功，id =", new_id)
    for row in get_recent(5):
        print(row["id"], row["question"], row["created_at"])