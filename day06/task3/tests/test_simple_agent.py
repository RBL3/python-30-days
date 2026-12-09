import unittest

from simple_agent.agent.executor import AgentExecutor
from simple_agent.config import Settings
from simple_agent.llm.client import LLMClient
from simple_agent.utils.logger import get_logger


class SimpleAgentTests(unittest.TestCase):
    def test_task_and_validation(self) -> None:
        # 验证配置加载及客户端、执行器之间的正常调用。
        settings = Settings()
        settings.validate()
        client = LLMClient(settings)
        executor = AgentExecutor(client)
        self.assertEqual(executor.run("测试任务"), "模拟模型回复：测试任务")

        # 空提示词和空任务都应被拒绝。
        with self.assertRaises(ValueError):
            client.generate("")
        with self.assertRaises(ValueError):
            executor.run("   ")

        # 缺少必填配置时，validate 应抛出对应错误。
        settings.api_key = ""
        with self.assertRaisesRegex(ValueError, "LLM_API_KEY"):
            settings.validate()

    def test_logger_reuse(self) -> None:
        # 重复获取同名 Logger，不增加 Handler，也不向父级传播。
        logger = get_logger("simple_agent.test")
        handler_count = len(logger.handlers)
        self.assertIs(get_logger("simple_agent.test"), logger)
        self.assertEqual(handler_count, 1)
        self.assertEqual(len(logger.handlers), handler_count)
        self.assertFalse(logger.propagate)


# 允许直接执行测试文件，也支持 unittest discover。
if __name__ == "__main__":
    unittest.main()
