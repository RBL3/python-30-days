# 命令行任务管理器

使用 Python 标准库，实现添加、查看全部、查看单个、修改、完成、删除和退出七项菜单。

## 启动

在 `day07/task3` 目录运行：

```sh
uv run python -m task_manager
```

也可以从仓库根目录运行：

```sh
uv run python -m day07.task3.task_manager
```

输入菜单编号后按提示操作。修改时标题或描述留空表示保留原值；只包含空格的标题会报错。错误选项、错误 ID、空标题或不存在的任务会提示错误，然后继续显示菜单。

每次新增、修改、完成或删除成功后，立即保存到本目录的 `data/tasks.json`。读取失败会提示并退出，修复文件后再启动。

## 文件职责

| 文件 | 职责 |
| --- | --- |
| `task_manager/models.py` | 任务字段类型 |
| `task_manager/service.py` | 任务增删改查与完成 |
| `task_manager/storage.py` | JSON 读写与数据校验 |
| `task_manager/cli.py` | 输入、菜单、展示与保存调用 |
| `task_manager/__main__.py` | 程序入口 |

模块导入时不会启动菜单或读写数据。业务函数在任务不存在时抛出 `ValueError`；`update_task` 的字段参数为 `None` 时保留原值。

## 数据格式

JSON 顶层为列表，初始文件为 `[]`。每条任务包含：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `id` | int | 现有最大 ID 加一，与现有任务不冲突 |
| `title` | str | 非空任务标题 |
| `description` | str | 任务描述，可为空 |
| `completed` | bool | 是否完成 |
| `created_at` | int | 创建时的毫秒时间戳 |

读取时校验字段、类型、非空标题与 ID 唯一性；JSON 格式错误会明确报错。保存使用 UTF-8、`ensure_ascii=False` 和 `indent=2`。

## 测试

在 `day07/task3` 目录运行：

```sh
uv run python -m unittest test_task_manager -v
```

测试覆盖任务生命周期、删除后创建 ID 不冲突、非法操作、JSON 往返与非法数据、错误输入后继续交互。CLI 测试不修改真实任务文件；存储测试的临时文件在 task3 内创建并自动清理。
