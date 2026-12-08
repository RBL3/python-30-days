import json
from pathlib import Path
from typing import Any

# 题目 1：JSON 用户配置管理器
# 实现一个能够将用户配置保存到 JSON 文件、并在程序启动时读取配置的模块。

# from pathlib import Path
# from typing import Any

# def save_config(config: dict[str, Any], path: Path) -> None:
#     ...

# def load_config(path: Path) -> dict[str, Any]:
#     ...
# 具体要求：

# save_config：如果父目录不存在，自动创建；使用 UTF-8 编码写入 JSON；中文不能被转成 \u 转义形式；缩进为 2 格。
# load_config：读取 JSON 并返回字典。
# 文件不存在时抛出 FileNotFoundError；JSON 格式损坏时抛出 ValueError，并保留原始异常作为异常原因（使用 raise ... from ...）。
# JSON 顶层不是字典时抛出 ValueError。
# 不得通过返回空字典来静默掩盖文件缺失或格式错误。
# 验收示例：

# config = {"username": "小明", "theme": "dark", "retry": 3}
# save_config(config, Path("data/config.json"))
# assert load_config(Path("data/config.json")) == config
# 还要测试：文件不存在、空文件、损坏的 JSON、JSON 顶层为列表。


def save_config(config: dict[str, Any], path: Path) -> None:
    json_file = Path(path)

    print(config)
    # 先判断config的类型
    if not isinstance(config, dict):
        raise TypeError("传入的数据非字典")

    # 检测文件是否存在
    if not json_file.exists():
        print("文件不存在, 我将创建")
        json_file.parent.mkdir(parents=True, exist_ok=True)
        json_file.touch(exist_ok=True)

    try:
        with json_file.open("w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)

    except json.JSONDecodeError:
        raise ValueError("json不合法")


def load_config(path: str) -> dict[str, Any]:
    print("读取配置")

    json_file = Path(path)

    if not json_file.exists():
        raise FileNotFoundError("文件不存在")

    try:
        with json_file.open("r", encoding="utf-8") as f:
            conf = json.load(f)
            if not isinstance(conf, dict):
                raise ValueError("不是字典")

            return conf
    except json.JSONDecodeError as err:
        raise ValueError("格式错误") from err
    except UnicodeDecodeError:
        raise ValueError("文件错误")
    except OSError:
        raise ValueError("文件错误")


if __name__ == "__main__":
    # map = {"name": "1"}
    # save_config({}, "./data/config.json")
    try:
        j = load_config("./data/config_error_fmt.json")
        print(j)
    except ValueError as err:
        print("配置文件错误：", err)

        # 查看异常类型
        print("异常类型：", type(err).__name__)

        # 查看显式异常原因
        print("cause：", err.__cause__)

        # 查看隐式异常上下文
        print("context：", repr(err.__context__))

        # 是否抑制上下文展示
        print("suppress_context：", err.__suppress_context__)
