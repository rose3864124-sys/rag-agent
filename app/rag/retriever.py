from .vector_store import VectorStore

class Retriever:
    def __init__(self, docs):
        self.vs = VectorStore()
        self.vs.add(docs)

    def retrieve(self, query):
        return self.vs.search(query)