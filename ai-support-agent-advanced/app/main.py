from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import agent
from app.metrics import metrics

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/chat")
def chat(q: Query):
    answer, source = agent.run(q.question)
    metrics.log(source)

    return {
        "answer": answer,
        "source": source
    }

@app.get("/metrics")
def get_metrics():
    return metrics.report()