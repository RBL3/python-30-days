from ..llm.client import LLMClient


class AgentExecutor:
    def __init__(self, llm_client: LLMClient) -> None:
        # 接收客户端，由入口负责创建和组装对象。
        self.llm_client = llm_client

    def run(self, task: str) -> str:
        # 拒绝空任务，再交给客户端生成回复。
        if not task.strip():
            raise ValueError("task 不能为空")
        # 调用 LLMClient.generate() 并返回结果
        return self.llm_client.generate(task)
