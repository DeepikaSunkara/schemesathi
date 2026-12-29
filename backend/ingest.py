import os
import pymupdf
import chromadb

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "data")
client = chromadb.PersistentClient(path=os.path.join(BASE, "chroma_db"))
collection = client.get_or_create_collection("schemes")


def chunk_text(text, size=800, overlap=150):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


for file in sorted(os.listdir(DATA_DIR)):
    if not file.lower().endswith(".pdf"):
        continue
    doc = pymupdf.open(os.path.join(DATA_DIR, file))
    ids, docs, metas = [], [], []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text().strip()
        if not text:
            continue
        for i, chunk in enumerate(chunk_text(text)):
            ids.append(f"{file}-p{page_num}-c{i}")
            docs.append(chunk)
            metas.append({"source": file, "page": page_num})
    for s in range(0, len(ids), 100):
        collection.upsert(
            ids=ids[s:s + 100],
            documents=docs[s:s + 100],
            metadatas=metas[s:s + 100],
        )
    print("Done:", file, "-", len(ids), "chunks")

print("Total chunks stored:", collection.count())
