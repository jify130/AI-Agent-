
from .planner import planner
from .writer import writer

def run_workflow(topic):
    titles = planner(topic)
    title = titles.split("\n")[0]
    article = writer(title)
    return article
