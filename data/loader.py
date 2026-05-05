import os

def load_docs(path):
    docs = []
    for file in os.listdir(path):
        with open(os.path.join(path, file), "r", encoding="utf-8") as f:
            docs.append({
                "content": f.read(),
                "source": file
            })
    return docs