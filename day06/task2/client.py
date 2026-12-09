from config import Settings


class LLMClient:
    def __init__(self, settings: Settings):
        self.settings = settings

    def get_config(self) -> dict:
        return {
            "model_id": self.settings.model_id,
            "base_url": self.settings.base_url,
        }
