from sentence_transformers import CrossEncoder

class Reranker:
    def __init__(self):
        self.model = CrossEncoder("BAAI/bge-reranker-base")

    def rerank(self, query, docs, top_k=5):
        pairs = [[query, d["content"]] for d in docs]
        scores = self.model.predict(pairs)

        for d, s in zip(docs, scores):
            d["score"] = float(s)

        docs.sort(key=lambda x: x["score"], reverse=True)
        return docs[:top_k]