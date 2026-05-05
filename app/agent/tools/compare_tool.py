class CompareTool:
    name = "compare"
    description = "对比两个对象"

    def __init__(self, rag_tool):
        self.rag = rag_tool

    def run(self, query):
        parts = query.split("和")
        if len(parts) < 2:
            return "无法解析对比对象"

        a = self.rag.run(parts[0])
        b = self.rag.run(parts[1])

        return f"A:\n{a}\n\nB:\n{b}"