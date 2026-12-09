from ..config import Settings


class LLMClient:
    def __init__(self, settings: Settings) -> None:
        # 使用调用方传入的配置，不在客户端加载 .env。
        self.settings = settings

    def generate(self, prompt: str) -> str:
        # 拒绝空提示词，只返回模拟回复，不调用真实 API。
        if not prompt.strip():
            raise ValueError("prompt 不能为空")
        return f"模拟模型回复：{prompt}"
