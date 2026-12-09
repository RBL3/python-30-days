import os
from pathlib import Path


class Settings:
    def __init__(self) -> None:
        # 从 task3/.env 读取配置，忽略空行和注释。
        env_path = Path(__file__).resolve().parents[2] / ".env"
        values = {}
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip().strip("'\"")

        # 环境变量优先于 .env，缺失配置交给 validate 统一检查。
        self.model_id = os.getenv("LLM_MODEL_ID", values.get("LLM_MODEL_ID", ""))
        self.api_key = os.getenv("LLM_API_KEY", values.get("LLM_API_KEY", ""))
        self.base_url = os.getenv("LLM_BASE_URL", values.get("LLM_BASE_URL", ""))

    def validate(self) -> None:
        # 验证三个必填配置项，不输出 API Key。
        for name, value in (
            ("LLM_MODEL_ID", self.model_id),
            ("LLM_API_KEY", self.api_key),
            ("LLM_BASE_URL", self.base_url),
        ):
            if not value.strip():
                raise ValueError(f"{name} 不能为空")
