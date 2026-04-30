
from .llm import call_llm

def writer(title):
    return call_llm(f"Write article about {title}")
