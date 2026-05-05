# app/agent/planner.py

def simple_plan(query):
    if "对比" in query:
        return ["rag_search", "rag_search", "compare"]
    return ["rag_search"]