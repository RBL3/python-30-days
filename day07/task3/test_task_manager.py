import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from task_manager.cli import main
from task_manager.service import (
    complete_task,
    create_task,
    delete_task,
    get_task,
    update_task,
)
from task_manager.storage import load_tasks, save_tasks


class TaskManagerTests(unittest.TestCase):
    def test_task_lifecycle(self):
        # 覆盖创建、查询、修改、完成和删除，保留创建时间。
        tasks = []
        task = create_task(tasks, " 学习 Python ", "复习模块")
        self.assertEqual(task["title"], "学习 Python")
        self.assertIs(type(task["created_at"]), int)
        self.assertFalse(task["completed"])
        self.assertIs(get_task(tasks, task["id"]), task)
        created_at = task["created_at"]
        update_task(tasks, task["id"], title="完成练习", description="")
        self.assertEqual(task["title"], "完成练习")
        self.assertEqual(task["description"], "")
        self.assertEqual(task["created_at"], created_at)
        complete_task(tasks, task["id"])
        self.assertTrue(task["completed"])
        self.assertTrue(delete_task(tasks, task["id"]))
        self.assertEqual(tasks, [])

    def test_id_after_delete(self):
        # 删除中间任务再创建，新 ID 不得与剩余任务冲突。
        tasks = []
        for title in ("任务一", "任务二", "任务三"):
            create_task(tasks, title)
        delete_task(tasks, 2)
        task = create_task(tasks, "任务四")
        self.assertEqual(task["id"], 4)
        self.assertEqual(len({task["id"] for task in tasks}), len(tasks))

    def test_invalid_operations(self):
        # 空标题和不存在的 ID 均明确报错，失败时保持任务原值。
        tasks = []
        with self.assertRaisesRegex(ValueError, "标题不能为空"):
            create_task(tasks, "  ")
        task = create_task(tasks, "原标题", "原描述")
        with self.assertRaises(ValueError):
            update_task(tasks, task["id"], " ", "新描述")
        self.assertEqual(task["description"], "原描述")
        update_task(tasks, task["id"])
        self.assertEqual(task["title"], "原标题")
        for operation in (get_task, update_task, complete_task, delete_task):
            with self.subTest(operation=operation.__name__):
                with self.assertRaisesRegex(ValueError, "不存在"):
                    operation(tasks, 99)

    def test_storage(self):
        # 临时数据置于 task3，验证首次读取、中文保存和往返完整性。
        with TemporaryDirectory(dir=Path(__file__).parent) as directory:
            path = Path(directory) / "data" / "tasks.json"
            self.assertEqual(load_tasks(path), [])
            tasks = []
            create_task(tasks, "学习 Python", "完成练习")
            save_tasks(tasks, path)
            self.assertEqual(load_tasks(path), tasks)
            text = path.read_text(encoding="utf-8")
            self.assertIn("学习 Python", text)
            self.assertIn('\n  {', text)

    def test_invalid_storage(self):
        # 覆盖损坏 JSON、顶层错误、缺字段、错类型、空标题和重复 ID。
        tasks = []
        task = create_task(tasks, "任务")
        invalid_data = [
            {},
            [1],
            [{"id": 1}],
            [{**task, "id": True}],
            [{**task, "completed": "false"}],
            [{**task, "created_at": "2026-12-10"}],
            [{**task, "title": " "}],
            [task, task],
        ]
        with TemporaryDirectory(dir=Path(__file__).parent) as directory:
            path = Path(directory) / "tasks.json"
            path.write_text("{", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "不是有效"):
                load_tasks(path)
            for data in invalid_data:
                with self.subTest(data=data):
                    path.write_text(json.dumps(data), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load_tasks(path)

    def test_cli_continues_after_invalid_input(self):
        # 错误选项、错误 ID、空标题后仍可添加并查看任务。
        inputs = ["x", "3", "abc", "1", " ", "", "1", "学习", "练习", "2", "7"]
        output = io.StringIO()
        with (
            patch("builtins.input", side_effect=inputs),
            patch("task_manager.cli.load_tasks", return_value=[]),
            patch("task_manager.cli.save_tasks") as save,
            redirect_stdout(output),
        ):
            main()
        self.assertEqual(output.getvalue().count("操作失败"), 3)
        self.assertIn("标题：学习", output.getvalue())
        self.assertIn("再见", output.getvalue())
        save.assert_called_once()
        self.assertEqual(save.call_args.args[0][0]["title"], "学习")


# 直接运行测试文件时才启动 unittest，导入时不执行测试。
if __name__ == "__main__":
    unittest.main()
