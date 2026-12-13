# 题目 3 实现方案

仅在 `day07/task3` 新增文件，使用 Python 标准库，不安装依赖。

## 改动点与文件

| 文件 | 内容 |
| --- | --- |
| `task_manager/__init__.py` | 标记普通包，不执行交互或文件读写。 |
| `task_manager/models.py` | 用 `TypedDict` 定义任务字段；沿用前两题的毫秒整数时间戳，`created_at` 注解为 `int`。 |
| `task_manager/service.py` | 实现创建、查询、修改、完成、删除与查看全部任务；标题不能为空，ID 使用现有最大值加一，任务不存在时抛出明确异常。 |
| `task_manager/storage.py` | 用 `Path` 和 UTF-8 读写 JSON 列表；文件不存在返回空列表，格式错误明确报错；校验必需字段、字段类型、非空标题和 ID 唯一性；保存使用 `ensure_ascii=False`、`indent=2`。 |
| `task_manager/cli.py` | 实现七项循环菜单；非法选项、非法 ID、空标题和不存在的任务提示后继续；新增、修改、完成、删除后立即保存，再提示成功。 |
| `task_manager/__main__.py` | 通过入口守卫调用 CLI。 |
| `data/tasks.json` | 初始内容为 `[]`，数据路径固定相对于 task3 目录。 |
| `test_task_manager.py` | 使用内置 `unittest` 覆盖任务增删改查、删除后创建 ID 不冲突、持久化、非法数据与错误输入后继续操作。 |
| `README.md` | 说明模块职责、数据格式、修改时留空保留原值，以及启动和测试命令。 |

## 实现约定

- 采用题目要求的任务列表存储格式；前两题使用字典存储，不直接导入，以免沿用不符合题意的存储和校验逻辑。
- 每段逻辑添加中文注释，不增加配置项或额外功能。
- 修改时标题或描述留空表示保留原值。
- 数据加载失败时明确提示并退出，避免把损坏文件当作空列表覆盖。
- 不修改 `task1`、`task2` 或 `exercises.py`。

## 验证与交付

- 完成后静态检查需求、导入副作用与改动范围；按用户约定不自动运行程序或测试。
- 启动：在 `day07/task3` 执行 `uv run python -m task_manager`。
- 测试：在 `day07/task3` 执行 `uv run python -m unittest test_task_manager -v`。
- 编码完成后调用 `pr` 技能，生成包含改动摘要及文件、合并风险、影响范围的摘要，不提交或推送 Git。
