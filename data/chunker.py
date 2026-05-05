import re

def chunk(docs, size=300, overlap=50, min_len=50):
    assert size > overlap, "size 必须大于 overlap"

    chunks = []

    for doc in docs:
        text = doc.get("content", "").strip()
        source = doc.get("source", "unknown")

        if not text:
            continue  # ⭐ 跳过空文档

        start = 0
        idx = 0

        while start < len(text):
            end = start + size
            chunk_text = text[start:end]

            # ⭐ 多标点语义截断（升级点）
            if end < len(text):
                matches = list(re.finditer(r"[。！？.!?]", chunk_text))
                if matches:
                    last = matches[-1].start()
                    if last > size * 0.5:
                        chunk_text = chunk_text[:last + 1]
                        end = start + last + 1

            chunk_text = chunk_text.strip()

            # ⭐ 过滤过短chunk（关键）
            if len(chunk_text) < min_len:
                start += size - overlap
                continue

            chunks.append({
                "content": chunk_text,
                "source": source,
                "chunk_id": f"{source}_{idx}",
                "chunk_index": idx,
                "length": len(chunk_text)  # ⭐ 面试加分
            })

            idx += 1
            start = end - overlap

    return chunks