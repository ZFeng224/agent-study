import math
import os,requests
import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(
    name="knowledge",
    metadata={"hnsw:space":"cosine"},
)

# def chunk_text(text,size=100):
#     chunks = []
#     for i in range(0,len(text),size):
#         chunks.append(text[i:i+size])
#     return chunks

# def retrieve(chunks,keyword):
#     return [c for c in chunks if keyword in c]

# def build_prompt(question,chunks):
#     context = "\n".join(chunks)
#     return f"根据以下资料回答问题,资料里没有就说不知道。\n资料: \n{context}\n问题: {question}"

def cosine(a,b):
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    return dot / (na * nb)

def retrieve_by_vector(chunks,chunk_vectors,query_vector,k=2):
    scored = [(cosine(query_vector,v),c) for c,v in zip(chunks,chunk_vectors)]
    scored.sort(reverse=True)
    return [ c for score,c in scored[:k]]

def embed(texts):
    resp = requests.post(
        "https://open.bigmodel.cn/api/paas/v4/embeddings",
        headers={"Authorization":f"Bearer {os.environ['ZHIPU_API_KEY']}"},
        json={"model": "embedding-3","input":texts},
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()["data"]
    return [item["embedding"] for item in data]

def answer_with_rag(question,chunks,chunk_vectors):
    q = embed([question])[0]
    hits = retrieve_by_vector(chunks,chunk_vectors,q,k=2)
    prompt = build_prompt(question,hits)
    resp = requests.post(
        "https://open.bigmodel.cn/api/paas/v4/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['ZHIPU_API_KEY']}"},
        json={"model":"glm-4.7-flash","messages":[{"role":"user","content":prompt}]},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]

def ingest(chunks):
    if collection.count() > 0:
        print("已经入库,跳过")
        return
    vecs = embed(chunks)
    collection.add(
        ids=[f"chunk-{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=vecs,
    )
    print("入库",collection.count(),"块")

def search_knowledge(question,k=2):
    q = embed([question])[0]
    results = collection.query(query_embeddings=[q],n_results=k)
    print (results["distances"][0])
    return results["documents"][0]

if __name__ == "__main__":
    chunks = [
    "RAG检索增强生成的工作流程是先把文档切块转向量存入知识库，提问时检索最相关的片段拼进提示词让大模型基于资料回答",
    "流式输出通过yield逐字返回回答，用户不用等待全部生成完就能看到内容",
    "红烧肉的做法是五花肉先焯水去腥，再加冰糖酱油小火慢炖四十分钟收汁",
    ]
    print(search_knowledge("知识库问答系统是怎么检索资料的"))
    # vecs = embed(chunks)
    # print(answer_with_rag("知识库问答是怎么工作的", chunks, vecs))
    # q = embed(["知识库问答系统是怎么检索资料的"])[0]
    # print(retrieve_by_vector(chunks, vecs, q, k=1))
    # print(len(vecs[0]))
    # for c,v in zip(chunks,vecs):
    #     print(cosine(q,v),c)
    # text = "Agent开发需要Python.RAG是检索增强生成.流式输出用yield." * 10
    # chunks = chunk_text(text,50)
    # print(len(chunks))
    # print(retrieve(chunks,"RAG"))
    # hits = retrieve(chunks,"RAG")
    # print(build_prompt("RAG是干啥的",hits[:2]))
    # chunks = ["讲RAG的","讲流式的","讲做饭的"]
    # vecs = [[1,0],[0.8,0.2],[0,1]]
    # print(retrieve_by_vector(chunks,vecs,[1,0],k=2))