# 题目 1：用户管理系统模块化改造
# 目录：
# day06/task1/
# main.py
# user/__init__.py
# user/models.py
# user/repository.py
# user/service.py

# models.py：
# 定义 User(user_id: int, username: str, email: str)。

# repository.py 实现：
# - add(self, user: User) -> None
# - get_by_id(self, user_id: int) -> User | None
# - get_all(self) -> list[User]
# - delete(self, user_id: int) -> bool

# 要求：使用内存列表保存用户；ID 不能重复；删除不存在的用户返回 False；查询不存在的用户返回 None。

# service.py 实现：
# - create_user(self, username: str, email: str) -> User
# - get_user(self, user_id: int) -> User | None
# - list_users(self) -> list[User]
# - delete_user(self, user_id: int) -> bool

# 要求：用户名不能为空、邮箱必须包含 @、用户名不能重复；Service 不得直接操作 Repository 内部列表。

# main.py 提供 main() 作为程序入口，只负责组装和调用业务对象，不直接实现业务逻辑。验收：能够创建、查询、列出和删除用户。

# 题目 2：LLM 配置管理模块
# 目录：
# day06/task2/
# main.py
# config.py
# client.py
# .env

# config.py 定义 Settings：
# - 从 .env 读取 LLM_MODEL_ID、LLM_API_KEY、LLM_BASE_URL。
# - validate(self) -> None：三个配置项均不能为空，缺少时抛出 ValueError。

# client.py 定义 LLMClient：
# - __init__(self, settings: Settings)
# - get_config(self) -> dict

# 要求：通过依赖注入获取 Settings；Client 不得自行加载 .env；get_config() 返回模型名称和接口地址，不得返回 API Key。

# main.py 负责加载配置、验证配置、初始化 LLMClient，并输出模型名称和接口地址。本题不要求真正请求 LLM API。

# .env 示例：
# LLM_MODEL_ID=gemini-2.5-flash
# LLM_API_KEY=your_api_key
# LLM_BASE_URL=https://www.google.com/url?q=https://example.com/v1&source=gmail&ust=1796884777423000&sa=E


# 题目 3：Agent 项目结构设计（综合验收）
# 目录：
# day06/task3/
# pyproject.toml
# .env
# .gitignore
# src/simple_agent/
# __init__.py
# __main__.py
# config.py
# llm/__init__.py
# llm/client.py
# agent/__init__.py
# agent/executor.py
# utils/__init__.py
# utils/logger.py

# 实现要求：
# 1. config.py：Settings 从 .env 读取模型名称、API Key、Base URL，并验证配置完整性。
# 2. llm/client.py：LLMClient(settings: Settings)，实现 generate(self, prompt: str) -> str；prompt 不能为空，模拟返回“模拟模型回复：{prompt}”，不调用真实 API。
# 3. agent/executor.py：AgentExecutor(llm_client: LLMClient)，实现 run(self, task: str) -> str；task 不能为空，调用 LLMClient.generate() 并返回结果。
# 4. utils/logger.py：实现 get_logger(name: str)，使用标准库 logging 返回指定名称的 Logger，避免重复添加 Handler。
# 5. __main__.py：实现 main()，依次初始化 Settings、验证配置、初始化 LLMClient 和 AgentExecutor、执行任务并输出结果。

# 必须能够在 day06/task3 目录下通过以下命令启动：
# uv run python -m simple_agent

# 如果采用 src 布局，必须正确配置 pyproject.toml，使包能够被 Python 找到。
