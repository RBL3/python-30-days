import os


class Settings:
    def __init__(self):
        self.model_id = os.getenv("LLM_MODEL_ID")
        self.api_key = os.getenv("LLM_API_KEY")
        self.base_url = os.getenv("LLM_BASE_URL")

    def validate(self) -> None:
        if not self.model_id:
            raise ValueError("LLM_MODEL_ID 不能为空")
        if not self.api_key:
            raise ValueError("LLM_API_KEY 不能为空")
        if not self.base_url:
            raise ValueError("LLM_BASE_URL 不能为空")
