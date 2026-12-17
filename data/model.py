from dataclasses import dataclass
import json

# 每条导出的记录转成一个 Conversation；summary 负责生成显示用的一行文本。
@dataclass
class Conversation:
    id: int
    question: str
    created_at:str
    
    def summary(self) -> str:
        return f"#{self.id} {self.question} ({self.created_at})"
    
# 读取本地 JSON，再逐条构造对象；这里不查询数据库。
with open("data/conversations.json","r",encoding="utf-8") as f:
    rows = json.load(f)

conversations = []
for row in rows:
    c = Conversation(id=row["id"],question=row["question"],created_at=row["created_at"])
    conversations.append(c)

for c in conversations:
    print(c.summary())