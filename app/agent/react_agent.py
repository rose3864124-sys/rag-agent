# app/agent/react_agent.py

from openai import OpenAI
from app.core.config import OPENAI_API_KEY
from .parser import parse
from .memory import Memory

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

class ReActAgent:
    def __init__(self, tools):
        self.tools = {t.name: t for t in tools}
        self.memory = Memory()

    def run(self, query):
        trace = []

        for step in range(3):
            prompt = f"""
    你是一个智能Agent，可以调用工具解决问题。

    工具：
    {list(self.tools.keys())}

    历史：
    {self.memory.get_context()}

    当前问题：
    {query}

    规则：
    1. 如果问题可以直接回答，不需要工具，请使用：
       Thought: ...
       Action: finish

    2. 如果需要工具：
       Thought: ...
       Action: 工具名

    请严格按格式输出：
    Thought: xxx
    Action: xxx
    """

            res = client.chat.completions.create(
                model="qwen-plus",
                timeout=60,
                messages=[{"role": "user", "content": prompt}]
            )

            output = res.choices[0].message.content
            thought, action = parse(output)

            # ⭐ 记录 Thought
            trace.append({
                "type": "thought",
                "content": thought.strip()
            })

            # ⭐ 如果是 finish，直接返回
            if action == "finish":
                trace.append({
                    "type": "action",
                    "content": "finish"
                })
                return {
                    "answer": thought.strip(),
                    "trace": trace
                }

            # ⭐ 工具兜底（防止模型乱写）
            if action not in self.tools:
                trace.append({
                    "type": "action",
                    "content": f"未知工具({action})，改用 rag_search"
                })
                action = "rag_search"
            else:
                trace.append({
                    "type": "action",
                    "content": action
                })

            # ⭐ 执行工具
            result = self.tools[action].run(query)

            # ⭐ 记录 Observation
            trace.append({
                "type": "observation",
                "content": str(result)[:200]
            })

            # 写入 memory（注意转字符串）
            self.memory.add("assistant", output)
            self.memory.add("tool", str(result))

        # ⭐⭐⭐ 关键：fallback机制（解决“你是谁”问题）
        fallback_res = client.chat.completions.create(
            model="qwen-plus",
            timeout=60,
            messages=[{"role": "user", "content": query}]
        )

        fallback_answer = fallback_res.choices[0].message.content

        trace.append({
            "type": "fallback",
            "content": "工具无法解决，使用模型直接回答"
        })

        return {
            "answer": fallback_answer,
            "trace": trace
        }