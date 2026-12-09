from client import LLMClient
from config import Settings

if __name__ == "__main__":
    settings = Settings()
    settings.validate()
    llm_client = LLMClient(settings)
    print(llm_client.get_config())
