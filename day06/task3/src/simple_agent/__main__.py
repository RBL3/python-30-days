from .agent.executor import AgentExecutor
from .config import Settings
from .llm.client import LLMClient
from .utils.logger import get_logger


def main() -> None:
    # 加载配置并验证，再组装客户端和任务执行器。
    settings = Settings()
    settings.validate()
    llm_client = LLMClient(settings)
    executor = AgentExecutor(llm_client)

    # 执行示例任务，输出回复，不打印敏感配置。
    logger = get_logger("simple_agent")
    result = executor.run("介绍一下 Python 的模块和包")
    logger.info(result)


# 通过 python -m simple_agent 启动时执行入口。
if __name__ == "__main__":
    main()
