import os
import chromadb
from groq import Groq
from dotenv import load_dotenv

BASE = os.path.dirname(__file__)
load_dotenv(os.path.join(BASE, ".env"))

client = chromadb.PersistentClient(path=os.path.join(BASE, "chroma_db"))
collection = client.get_or_create_collection("schemes")
llm = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-20b"  # use the same model name you used in your Symptom Checker

def retrieve(question, k=4):
    res = collection.query(query_texts=[question], n_results=k)
    return [
        {"text": d, "source": m["source"], "page": m["page"]}
        for d, m in zip(res["documents"][0], res["metadatas"][0])
    ]

def answer(question):
    passages = retrieve(question)
    context = "\n\n".join(
        f"[{p['source']}, page {p['page']}]\n{p['text']}" for p in passages
    )
    prompt = f"""You answer questions about Indian government schemes.
Use ONLY the context below. If the answer is not in the context, reply exactly:
"I couldn't find this in the available documents."
Mention the source document and page you used. This is not official advice.

Context:
{context}

Question: {question}"""
    resp = llm.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    text = resp.choices[0].message.content
    if "couldn't find this in the available documents" in text.lower():
        return {"answer": text, "sources": []}

    sources = []
    seen = set()
    for p in passages:
        key = (p["source"], p["page"])
        if key not in seen:
            seen.add(key)
            sources.append({"source": p["source"], "page": p["page"]})

    return {"answer": text, "sources": sources}