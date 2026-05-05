class RAGTool:
    name = "rag_search"
    description = "查询文档知识"

    def __init__(self, pipeline):
        self.pipeline = pipeline

    def run(self, query):
        return self.pipeline.run(query)