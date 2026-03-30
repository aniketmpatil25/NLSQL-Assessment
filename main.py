from fastapi import FastAPI
from pydantic import BaseModel
from vanna_setup import ask_agent

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/chat")
def chat(q: Query):
    return ask_agent(q.question)

@app.get("/health")
def health():
    return {"status": "ok"}