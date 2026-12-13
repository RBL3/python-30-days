from datetime import datetime

from .models import Task


def create_task(tasks: list[Task], title: str, description: str = "") -> Task:
    """创建任务并返回新任务。"""
    # 去掉标题两端空格，拒绝空标题。
    title = title.strip()
    if not title:
        raise ValueError("标题不能为空")

    # 使用现有最大 ID 加一，避免删除任务后与现有 ID 冲突。
    task: Task = {
        "id": max((task["id"] for task in tasks), default=0) + 1,
        "title": title,
        "description": description,
        "completed": False,
        "created_at": int(datetime.now().timestamp() * 1000),
    }
    tasks.append(task)
    return task


def get_task(tasks: list[Task], task_id: int) -> Task:
    """根据 ID 查询任务，不存在时抛出异常。"""
    # 按 ID 查找，统一处理不存在的任务。
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"任务 ID {task_id} 不存在")


def update_task(
    tasks: list[Task],
    task_id: int,
    title: str | None = None,
    description: str | None = None,
) -> Task:
    """修改任务，None 表示保留原值。"""
    # 先查询并校验标题，再修改字段，避免错误输入造成部分修改。
    task = get_task(tasks, task_id)
    if title is not None:
        title = title.strip()
        if not title:
            raise ValueError("标题不能为空")
        task["title"] = title
    if description is not None:
        task["description"] = description
    return task


def complete_task(tasks: list[Task], task_id: int) -> Task:
    """将任务标记为已完成。"""
    # 复用查询逻辑，更新完成状态。
    task = get_task(tasks, task_id)
    task["completed"] = True
    return task


def delete_task(tasks: list[Task], task_id: int) -> bool:
    """删除任务，成功返回 True，不存在时抛出异常。"""
    # 先确认任务存在，再从列表移除。
    task = get_task(tasks, task_id)
    tasks.remove(task)
    return True
