import faiss
import numpy as np
import dashscope
from app.core.config import OPENAI_API_KEY

dashscope.api_key = OPENAI_API_KEY


class VectorStore:
    def __init__(self):
        self.model = "text-embedding-v2"   # 阿里云 embedding
        self.dim = 1536                #
        self.index = faiss.IndexFlatL2(self.dim)
        self.docs = []
        self.cache = {}                   # ⭐ 简单缓存（强烈建议）

    def _embed(self, texts):
        if isinstance(texts, str):
            texts = [texts]

        results = []

        for t in texts:
            if t in self.cache:
                results.append(self.cache[t])
            else:
                resp = dashscope.TextEmbedding.call(
                    model=self.model,
                    input=[t]
                )
                vec = resp["output"]["embeddings"][0]["embedding"]
                self.cache[t] = vec
                results.append(vec)

        return results

    def add(self, docs):
        texts = [d["content"] for d in docs]
        emb = self._embed(texts)

        self.index.add(np.array(emb).astype("float32"))
        self.docs = docs

    def search(self, query, k=5):
        q = self._embed(query)[0]   # ⭐ 注意取[0]

        _, I = self.index.search(
            np.array([q]).astype("float32"),
            k
        )

        return [self.docs[i] for i in I[0]]