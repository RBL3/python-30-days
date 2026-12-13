# 题目 1：命令行任务管理器——核心业务

# 请实现一个任务管理器，支持创建、查询、更新和删除任务。

# 建议的数据结构：
# {
# "id": 1,
# "title": "学习 Python",
# "description": "完成第一周复习",
# "completed": false,
# "created_at": "2026-12-09T10:00:00"
# }

# 至少实现以下函数（函数名和参数可以在合理范围内调整，但请保持职责清晰）：

# def create_task(tasks: list[dict], title: str, description: str = "") -> dict:
# """创建任务并返回新任务。"""

# def get_task(tasks: list[dict], task_id: int) -> dict | None:
# """根据 ID 查询任务。"""

# def update_task(tasks: list[dict], task_id: int, title: str | None = None,
# description: str | None = None) -> dict:
# """更新任务信息。"""

# def complete_task(tasks: list[dict], task_id: int) -> dict:
# """将任务标记为已完成。"""

# def delete_task(tasks: list[dict], task_id: int) -> bool:
# """删除任务，返回是否删除成功。"""

# 要求：
# - 标题不能为空或只包含空格。
# - 任务 ID 必须唯一，删除任务后新建任务也不能与已有 ID 冲突。
# - 查询不到任务时，应有明确的处理方式。
# - 不要把所有功能写在一个函数中。

# 题目 2：JSON 持久化与数据校验

# 为题目 1 增加数据持久化能力，关闭程序后再次启动仍能读取之前的任务。

# 至少实现：

# def save_tasks(tasks: list[dict], path: Path) -> None:
# """将任务列表保存为 JSON 文件。"""

# def load_tasks(path: Path) -> list[dict]:
# """从 JSON 文件读取任务列表。"""

# 要求：
# - 使用 pathlib.Path 管理文件路径。
# - 使用 UTF-8 编码。
# - JSON 文件不存在时，按合理方式初始化空任务列表。
# - JSON 格式错误时，不要静默忽略；应抛出清晰异常。
# - 读取后校验顶层数据类型必须为 list。
# - 校验每条任务记录至少包含 id、title、description、completed、created_at。
# - 保存时使用 ensure_ascii=False 和 indent=2。

# 题目 3：模块化命令行交互

# 将前两题整合为一个可运行的命令行程序。

# 建议项目结构：

# day07/
# task_manager/
# __init__.py
# models.py
# service.py
# storage.py
# cli.py
# __main__.py
# data/
# tasks.json
# README.md

# 模块职责：
# - models.py：任务数据结构或模型。
# - service.py：创建、查询、更新、完成、删除等业务逻辑。
# - storage.py：JSON 文件读写和数据校验。
# - cli.py：接收用户输入、展示菜单、调用业务逻辑。
# - __main__.py：程序入口。

# 命令行至少支持：
# 1. 添加任务
# 2. 查看全部任务
# 3. 查看单个任务
# 4. 修改任务
# 5. 标记任务完成
# 6. 删除任务
# 7. 退出程序

# 要求：
# - 用户输入不合法时，程序应提示错误并允许继续操作，不能因为一次错误输入直接崩溃。
# - 每次新增、修改、完成或删除成功后，及时保存数据。
# - 使用 if __name__ == "__main__" 或包的 __main__.py 设计清晰入口。
# - 不要在模块导入时执行交互逻辑或产生不必要的副作用。
