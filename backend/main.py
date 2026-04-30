
from fastapi import FastAPI
from pydantic import BaseModel
from agents.workflow import run_workflow

app = FastAPI()

class Task(BaseModel):
    topic: str

@app.post("/run")
def run(task: Task):
    result = run_workflow(task.topic)
    return {"result": result}
