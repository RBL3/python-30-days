from datetime import datetime
import json
from pathlib import Path
from typing import TypedDict


class Task(TypedDict):
    id: int
    title: str
    description: str
    completed: bool
    created_at: str


class TodoList:
    def __init__(self, path: Path):
        # 读取json文件
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("r", encoding="utf-8") as f:
                tasks = json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError):
            tasks = {}

        if not isinstance(tasks, dict):
            raise ValueError("不是字典")

        self.path = path
        self._tasks_map: dict[int, Task] = tasks

    def __write_memony(self) -> dict[int, Task]:
        try:
            with self.path.open("w", encoding="utf-8") as f:
                json.dump(self._tasks_map, f, ensure_ascii=False, indent=2)
        except (OSError, UnicodeEncodeError) as err:
            raise err

    def create_task(self, title: str, description: str = "") -> Task:
        """创建任务并返回新任务。"""
        task = {
            "id": max((task["id"] for task in self._tasks_map.values()), default=0) + 1,
            "title": title,
            "description": description,
            "completed": False,
            "created_at": int(datetime.now().timestamp() * 1000),
        }
        self._tasks_map[task["id"]] = task
        self.__write_memony()
        return task

    def get_task(self, task_id: int) -> Task:
        """根据任务 ID 获取任务。"""
        if self._tasks_map.get(task_id):
            return self._tasks_map[task_id]
        raise ValueError(f"任务 ID {task_id} 不存在")

    def update_task(self, task_id: int, title: str = "", description: str = "") -> Task:
        """根据任务 ID 更新任务。"""
        task = next(
            (task for task in self._tasks_map.values() if task["id"] == task_id), None
        )
        if title.strip():
            task["title"] = title
        if description.strip():
            task["description"] = description
        self.__write_memony()
        return task

    def complete_task(self, task_id: int) -> Task:
        """根据任务 ID 标记任务为已完成。"""
        task = next(
            (task for task in self._tasks_map.values() if task["id"] == task_id), None
        )
        if task is None:
            raise ValueError(f"任务 ID {task_id} 不存在")
        task["completed"] = True
        self.__write_memony()
        return task

    def delete_task(self, task_id: int) -> None:
        """根据任务 ID 删除任务。"""
        current_task = next(
            (task for task in self._tasks_map.values() if task["id"] == task_id), None
        )
        if current_task is None:
            raise ValueError(f"任务 ID {task_id} 不存在")
        del self._tasks_map[str(task_id)]
        self.__write_memony()
        return current_task

    def get_all_tasks(self) -> list[Task]:
        """获取所有任务。"""
        return list(self._tasks_map.values())


if __name__ == "__main__":
    todo_list = TodoList(Path("./data/todo.json"))
    # todo_list.create_task("学习 Python", "学习 Python 3")
    # todo_list.create_task("完成项目", "在 1 个月内完成")
    # print(todo_list.get_all_tasks())
    # print(todo_list.get_task(1))
    # todo_list.update_task(1, "学习 Python-3")
    # print(todo_list.get_all_tasks())
    # todo_list.complete_task(1)
    # print(todo_list.get_all_tasks())
    todo_list.delete_task(1)
    # print(todo_list.get_all_tasks())
    # todo_list.create_task("学习 Python", "学习 Python 3")
    # print(todo_list.get_all_tasks())
