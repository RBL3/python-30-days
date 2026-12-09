from imaplib import ParseFlags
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
        # json_file.touch(exist_ok=True)

    with json_file.open("w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def load_config(path: Path) -> dict[str, Any]:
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


# 题目 2：CSV 订单数据分析器
# 读取 CSV 订单文件，校验每一行数据，并生成销售统计结果。

# from pathlib import Path
# from typing import Any

# def analyze_orders(path: Path) -> dict[str, Any]:
#     ...
# CSV 文件字段固定为：order_id, product, quantity, unit_price。

# 具体要求：

# quantity 必须是大于 0 的整数；unit_price 必须是大于等于 0 的数字。
# 订单金额 = quantity × unit_price。
# 返回字典必须包含 order_count、total_quantity、total_amount、product_amounts、invalid_rows。
# product_amounts 按商品名称汇总金额；金额保留两位小数。
# invalid_rows 保存无效数据的行号（从 CSV 标题下一行开始，第一条数据行记为 2）及原因，不能让一条坏数据导致其他合法行全部无法统计。
# 文件不存在时抛出 FileNotFoundError；缺少必要字段时抛出 ValueError。
# 空 CSV（只有标题、没有数据）应返回计数为 0、金额为 0.0、空商品汇总和空无效行列表。
# 验收数据：

# order_id,product,quantity,unit_price
# A001,Keyboard,2,199.5
# A002,Mouse,3,50
# A003,Keyboard,1,199.5
# A004,Monitor,0,800
# A005,Mouse,2,invalid
# 预期合法订单数为 3，总数量为 6，总金额为 748.5；Keyboard 汇总 598.5，Mouse 汇总 150.0；无效行应对应第 5、6 行。


def analyze_orders(path: Path) -> dict[str, Any]:
    # 初始化无效行列表
    invalid_rows = []
    # 初始化订单数
    order_count = 0
    # 初始化总数量
    total_quantity = 0
    # 初始化总金额
    total_amount = 0.0
    # 初始化商品汇总
    product_amounts = {}
    try:
        with path.open("r", encoding="utf-8") as f:
            lines = f.readlines()

    except FileNotFoundError:
        raise FileNotFoundError("文件不存在")

    # 取到第一行，作为标题字段
    first_line = lines.pop(0)
    title_fields = first_line.strip().split(",")

    for idx, line in enumerate(lines):
        line = line.strip()
        fields = line.split(",")
        if not isinstance(fields, list):
            raise ValueError("数据格式错误")

        row = {}
        for index, key in enumerate(title_fields):
            # 检查字段是否存在
            try:
                value = fields[index]
            except IndexError:
                pass
            else:
                row[key] = value

        if "order_id" not in row:
            raise ValueError(f"数据格式错误，缺少order_id字段, 行号: {idx + 2}")

        if "product" not in row:
            raise ValueError(f"数据格式错误，缺少product字段, 行号: {idx + 2}")

        if "quantity" not in row:
            raise ValueError(f"数据格式错误，缺少quantity字段, 行号: {idx + 2}")

        if "unit_price" not in row:
            raise ValueError(f"数据格式错误，缺少unit_price字段, 行号: {idx + 2}")

        # quantity 必须是大于 0 的整数
        try:
            quantity = int(row["quantity"])
        except ValueError:
            invalid_rows.append(idx + 2)
            continue
        else:
            if not isinstance(quantity, int) or quantity <= 0:
                invalid_rows.append(idx + 2)
                continue

        # unit_price 必须是大于等于 0 的数字
        try:
            unit_price = float(row["unit_price"])
        except ValueError:
            invalid_rows.append(idx + 2)
            continue
        else:
            if not isinstance(unit_price, (int, float)) or unit_price <= 0:
                invalid_rows.append(idx + 2)
                continue

        # 剩下的数据都是合法的数据
        order_count += 1
        total_quantity += quantity
        total_amount += quantity * unit_price

        # 汇总商品金额
        product_name = row["product"]
        if product_name not in product_amounts:
            product_amounts[product_name] = 0.0
        product_amounts[product_name] += quantity * unit_price

    else:
        return {
            "order_count": order_count,
            "total_quantity": total_quantity,
            "total_amount": total_amount,
            "invalid_rows": invalid_rows,
            "product_amounts": {
                product_name: round(amount, 2)
                for product_name, amount in product_amounts.items()
            },
        }


# 题目 3：文本日志分析与异常报告工具
# 实现一个文本日志分析函数，统计日志级别，并对无法读取的文件给出清晰异常。

# from pathlib import Path

# def analyze_log(path: Path) -> dict[str, int]:
#     ...
# 日志格式：每行格式为 [级别] 日志内容，级别只统计 INFO、WARNING、ERROR。

# 具体要求：

# 逐行读取文件，不要求一次性把整个文件读入内存。
# 忽略空行；只统计格式正确且级别属于上述三种的行。
# 返回固定结构，例如 {"INFO": 2, "WARNING": 1, "ERROR": 3}；即使某种级别没有出现，也必须返回 0。
# 文件不存在时保留并抛出 FileNotFoundError；发生其他文件读取错误时，抛出自定义的 LogReadError，并使用异常链保留原始原因。
# 自定义异常 LogReadError 继承自 Exception。
# 验收示例：

# [INFO] application started
# [WARNING] disk usage high
# [ERROR] request failed
# [INFO] user logged in
# this line is invalid
# [DEBUG] debug message
# 预期结果：{"INFO": 2, "WARNING": 1, "ERROR": 1}。


class LogReadError(Exception):
    pass


def analyze_log(path: Path) -> dict[str, int]:
    logs = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
    }
    try:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("[INFO]"):
                    # info_count += 1
                    logs["INFO"] += 1
                elif line.startswith("[WARNING]"):
                    logs["WARNING"] += 1
                elif line.startswith("[ERROR]"):
                    logs["ERROR"] += 1
                else:
                    pass

    except FileNotFoundError:
        raise FileNotFoundError("文件不存在")
    except (OSError, UnicodeDecodeError) as err:
        raise LogReadError(path) from err

    return logs


if __name__ == "__main__":
    # 第一题测试 start
    # map = {"name": "1"}
    # save_config({}, "./data1/config.json")
    # try:
    #     j = load_config(Path("./data/config.json"))
    #     print(j)
    # except ValueError as err:
    #     print("配置文件错误：", err)

    #     # 查看异常类型
    #     print("异常类型：", type(err).__name__)

    #     # 查看显式异常原因
    #     print("cause：", err.__cause__)

    #     # 查看隐式异常上下文
    #     print("context：", repr(err.__context__))

    #     # 是否抑制上下文展示
    #     print("suppress_context：", err.__suppress_context__)
    # 第一题测试 end

    # 第二题测试 start
    # res = analyze_orders(Path("./data/orders.csv"))
    # print(res)
    # 第二题测试 end
    # 第三题测试 start
    res = analyze_log(Path("./data/app.log"))
    print(res)
    # 第三题测试 end
