import time
import requests
from core.llm_client import ask
from data.db import save_conversation


# 命令行入口：循环读入问题，输入 exit 退出，空输入不发送。
def main():
    print("输入问题，输入 exit 退出")
    while True:
        question = input("你： ").strip()
        if question.lower() == "exit":
            print("已退出")
            break
        if not question:
            continue

        # 先请求模型；如果遇到限流，就回到输入提示，不写入这次记录。
        try:
            start = time.time()
            answer = ask(question)
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 429:
                print("助手：现在限流了，等几分钟再问我一次，我先不存这条。")
                continue
            raise

        # 模型返回后计算耗时，再把问答写入数据库并显示记录 ID。
        duration_ms = int((time.time() - start) * 1000)
        print(f"助手：{answer}")
        new_id = save_conversation(question, answer, "glm-4.7-flash")
        print(f"（已存库，id = {new_id}，耗时 {duration_ms}ms）")


if __name__ == "__main__":
    main()