import json
from pathlib import Path
from typing import cast

from .models import Task


def load_tasks(path: Path) -> list[Task]:
    """读取 JSON 任务列表，文件不存在时返回空列表。"""
    # 首次启动允许没有数据文件，格式错误则保留原因并明确报错。
    try:
        with path.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(f"任务文件 {path} 不是有效的 UTF-8 JSON：{error}") from error

    # 顶层必须为列表，记录必须包含全部任务字段且类型正确。
    if not isinstance(tasks, list):
        raise ValueError("任务文件顶层必须是 list")
    field_types = {
        "id": int,
        "title": str,
        "description": str,
        "completed": bool,
        "created_at": int,
    }
    task_ids: set[int] = set()
    for index, task in enumerate(tasks, start=1):
        if not isinstance(task, dict):
            raise ValueError(f"第 {index} 条任务必须是字典")
        for field, expected_type in field_types.items():
            if field not in task:
                raise ValueError(f"第 {index} 条任务缺少字段 {field}")
            # 精确判断类型，避免把 bool 当作整数 ID 或时间戳。
            if type(task[field]) is not expected_type:
                raise ValueError(f"第 {index} 条任务的 {field} 必须是 {expected_type.__name__}")

        # 拒绝空标题和重复 ID，保证加载后仍符合业务约束。
        if not task["title"].strip():
            raise ValueError(f"第 {index} 条任务的标题不能为空")
        if task["id"] in task_ids:
            raise ValueError(f"任务 ID {task['id']} 重复")
        task_ids.add(task["id"])
    return cast(list[Task], tasks)


def save_tasks(tasks: list[Task], path: Path) -> None:
    """将任务列表以 UTF-8 JSON 保存到文件。"""
    # 保存前创建数据目录，保留中文并使用两空格缩进。
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
