# app/api/routes.py

from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.pipeline import RAGPipeline
from app.agent.react_agent import ReActAgent
from app.agent.tools.rag_tool import RAGTool
from app.agent.tools.compare_tool import CompareTool

router = APIRouter()

# mock数据
docs = [
    {"content": "RAG是检索增强生成", "id": "1"},
    {"content": "Agent可以调用工具", "id": "2"},
]

pipeline = RAGPipeline(docs)

rag_tool = RAGTool(pipeline)
compare_tool = CompareTool(rag_tool)

agent = ReActAgent([rag_tool, compare_tool])
#使用 Pydantic 定义请求模型，让接口接收 JSON body，从而保证接口的规范性和可扩展性。
class QueryRequest(BaseModel):
    query: str
@router.post("/agent")
def run_agent(req: QueryRequest):
    return agent.run(req.query)