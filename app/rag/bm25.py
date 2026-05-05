from rank_bm25 import BM25Okapi

class BM25Retriever:
    def __init__(self):
        self.docs = []
        self.bm25 = None

    def add_documents(self, docs):
        self.docs = docs
        tokenized = [d["content"].split() for d in docs]
        self.bm25 = BM25Okapi(tokenized)

    def search(self, query, k=5):
        scores = self.bm25.get_scores(query.split())
        top_k = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [self.docs[i] for i in top_k]