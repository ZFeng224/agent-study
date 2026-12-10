from dataclasses import dataclass
import json

@dataclass
class Conversation:
    id: int
    question: str
    created_at:str
    
with open("conversations.json","r",encoding="utf-8") as f:
    rows = json.load(f)

conversations = []
for row in rows:
    c = Conversation(id=row["id"],question=row["question"],created_at=row["created_at"])
    conversations.append(c)

for c in conversations:
    print(c.id,c.question[:20])