def chunk_text(text,size=100):
    chunks = []
    for i in range(0,len(text),size):
        chunks.append(text[i:i+size])
    return chunks

def retrieve(chunks,keyword):
    return [c for c in chunks if keyword in c]

def build_prompt(question,chunks):
    context = "\n".join(chunks)
    return f"根据以下资料回答问题,资料里没有就说不知道。\n资料: \n{context}\n问题: {question}"

if __name__ == "__main__":
    text = "Agent开发需要Python.RAG是检索增强生成.流式输出用yield." * 10
    chunks = chunk_text(text,50)
    print(len(chunks))
    print(retrieve(chunks,"RAG"))
    hits = retrieve(chunks,"RAG")
    print(build_prompt("RAG是干啥的",hits[:2]))