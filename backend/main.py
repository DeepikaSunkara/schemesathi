from fastapi import FastAPI
from pydantic import BaseModel
from rag import answer

app = FastAPI(title="SchemeSathi")

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question):
    return answer(q.question)