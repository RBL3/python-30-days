from pathlib import Path

from .models import Task
from .service import complete_task, create_task, delete_task, get_task, update_task
from .storage import load_tasks, save_tasks


def show_task(task: Task) -> None:
    """展示任务全部字段。"""
    # 将完成状态转为易读文案，展示时保留时间戳原值。
    status = "未完成"
    if task["completed"]:
        status = "已完成"
    print(
        f"\nID：{task['id']}\n标题：{task['title']}\n"
        f"描述：{task['description']}\n状态：{status}\n"
        f"创建时间（毫秒时间戳）：{task['created_at']}"
    )


def main() -> None:
    """加载数据并运行循环菜单。"""
    # 数据路径相对于 task3，不随终端当前目录改变。
    path = Path(__file__).resolve().parent.parent / "data" / "tasks.json"
    try:
        tasks = load_tasks(path)
    except (ValueError, OSError) as error:
        print(f"读取失败：{error}")
        return

    # 每轮捕获输入及文件错误，错误提示后允许继续选择菜单。
    while True:
        try:
            print(
                "\n1. 添加任务\n2. 查看全部任务\n3. 查看单个任务\n"
                "4. 修改任务\n5. 标记任务完成\n6. 删除任务\n7. 退出程序"
            )
            choice = input("请选择（1-7）：").strip()
            if choice == "7":
                print("再见！")
                return
            if choice not in {"1", "2", "3", "4", "5", "6"}:
                raise ValueError("请输入 1-7 的菜单编号")

            # 查询仅展示数据，无需保存。
            if choice == "2":
                if not tasks:
                    print("暂无任务")
                for task in tasks:
                    show_task(task)
                continue
            if choice == "3":
                task_id = int(input("任务 ID："))
                show_task(get_task(tasks, task_id))
                continue

            # 在任务副本上修改，保存成功后再更新当前列表。
            pending_tasks = [task.copy() for task in tasks]
            if choice == "1":
                title = input("标题：")
                description = input("描述：")
                create_task(pending_tasks, title, description)
            else:
                task_id = int(input("任务 ID："))
                if choice == "4":
                    get_task(pending_tasks, task_id)
                    title = input("新标题（留空保留）：")
                    description = input("新描述（留空保留）：")
                    update_task(
                        pending_tasks,
                        task_id,
                        title=title or None,
                        description=description or None,
                    )
                elif choice == "5":
                    complete_task(pending_tasks, task_id)
                elif choice == "6":
                    delete_task(pending_tasks, task_id)

            # 所有写操作共用一次保存，成功后才提示成功。
            save_tasks(pending_tasks, path)
            tasks = pending_tasks
            print("操作成功，数据已保存")
        except (ValueError, OSError) as error:
            print(f"操作失败：{error}")
        except (EOFError, KeyboardInterrupt):
            # 终端结束输入或用户按 Ctrl+C 时正常退出。
            print("\n再见！")
            return
