from .retriever import Retriever
from .generator import Generator

class RAGPipeline:
    def __init__(self, docs):
        self.ret = Retriever(docs)
        self.gen = Generator()

    def run(self, query):
        docs = self.ret.retrieve(query)
        return self.gen.generate(query, docs)