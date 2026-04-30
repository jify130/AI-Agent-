
from .llm import call_llm

def planner(topic):
    return call_llm(f"Generate 3 titles about {topic}")
