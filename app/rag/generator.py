from openai import OpenAI
from app.core.config import OPENAI_API_KEY

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

class Generator:
    def generate(self, query, docs):
        context = "\n\n".join([d["content"] for d in docs])

        prompt = f"""
基于以下内容回答问题：
{context}

问题：{query}
"""

        res = client.chat.completions.create(
            model="qwen-plus",
            messages=[{"role": "user", "content": prompt}]
        )

        return res.choices[0].message.content