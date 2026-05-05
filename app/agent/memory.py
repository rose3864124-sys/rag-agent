# app/agent/memory.py

class Memory:
    def __init__(self):
        self.history = []

    def add(self, role, content):
        self.history.append({"role": role, "content": content})

    def get_context(self):
        return "\n".join([f"{h['role']}: {h['content']}" for h in self.history])