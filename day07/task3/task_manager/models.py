from typing import TypedDict


# 定义任务的固定字段，时间采用毫秒整数时间戳。
class Task(TypedDict):
    id: int
    title: str
    description: str
    completed: bool
    created_at: int
