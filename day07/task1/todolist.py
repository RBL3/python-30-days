from datetime import datetime
from typing import TypedDict


class Task(TypedDict):
    id: int
    title: str
    description: str
    completed: bool
    created_at: str


class TodoList:
    def __init__(self):
        self._tasks_map: dict[int, Task] = {}

    def create_task(self, title: str, description: str = "") -> Task:
        """创建任务并返回新任务。"""
        task = {
            "id": max(self._tasks_map.keys(), default=0) + 1,
            "title": title,
            "description": description,
            "completed": False,
            "created_at": int(datetime.now().timestamp() * 1000),
        }
        self._tasks_map[task["id"]] = task
        return task

    def get_task(self, task_id: int) -> Task:
        """根据任务 ID 获取任务。"""
        if self._tasks_map.get(task_id):
            return self._tasks_map[task_id]
        raise ValueError(f"任务 ID {task_id} 不存在")

    def update_task(self, task_id: int, title: str = "", description: str = "") -> Task:
        """根据任务 ID 更新任务。"""
        task = self.get_task(task_id)
        if title.strip():
            task["title"] = title
        if description.strip():
            task["description"] = description
        return task

    def complete_task(self, task_id: int) -> Task:
        """根据任务 ID 标记任务为已完成。"""
        task = self.get_task(task_id)
        task["completed"] = True
        return task

    def delete_task(self, task_id: int) -> None:
        """根据任务 ID 删除任务。"""
        return self._tasks_map.pop(task_id)

    def get_all_tasks(self) -> list[Task]:
        """获取所有任务。"""
        return list(self._tasks_map.values())


if __name__ == "__main__":
    todo_list = TodoList()
    todo_list.create_task("学习 Python", "学习 Python 3")
    todo_list.create_task("完成项目", "在 1 个月内完成")
    print(todo_list.get_all_tasks())
    print(todo_list.get_task(1))
    todo_list.update_task(1, "学习 Python-3")
    print(todo_list.get_all_tasks())
    todo_list.complete_task(1)
    print(todo_list.get_all_tasks())
    todo_list.delete_task(1)
    print(todo_list.get_all_tasks())
    todo_list.create_task("学习 Python", "学习 Python 3")
    print(todo_list.get_all_tasks())
