from collections.abc import Callable
from typing import TypedDict

# 实现一个成绩分析模块。输入是“学生姓名 → 分数”的字典，输出是一个包含统计结果的字典。不得只使用 print 展示结果，统计函数必须 return 结果。

# 请实现以下函数，函数名和参数保持一致：

# def get_passed_students(scores: dict[str, int], pass_line: int = 60) -> dict[str, int]:
#     ...

# def analyze_scores(scores: dict[str, int], pass_line: int = 60) -> dict:
#     ...
# 具体要求：

# get_passed_students：返回所有分数大于或等于 pass_line 的学生及其分数；不得修改传入的原字典。
# analyze_scores：返回以下字段：student_count、average、max_score、min_score、passed_students、failed_count、top_students。
# top_students 必须包含所有并列最高分的学生姓名，不能只返回一个。
# 平均分保留两位小数。
# 当传入空字典时，返回 student_count=0、average=0、max_score=None、min_score=None、passed_students={}、failed_count=0、top_students=[]。
# 默认及格线为 60；调用方可以通过位置参数或关键字参数修改及格线。
# 验收数据：

# scores = {
#     "Alice": 88,
#     "Bob": 72,
#     "Cindy": 95,
#     "David": 59,
#     "Eva": 95
# }

# result = analyze_scores(scores)
# 应满足：学生人数为 5，平均分为 81.8，最高分为 95，最低分为 59，及格人数为 4，最高分学生为 Cindy 和 Eva。再调用 analyze_scores(scores, pass_line=80)，检查及格学生筛选结果是否变化。


def get_passed_students(scores: dict[str, int], pass_line: int = 60) -> dict[str, int]:
    passed_students = {}
    for name, score in scores.items():
        if score >= pass_line:
            passed_students[name] = score
    return passed_students


def analyze_scores(scores: dict[str, int], pass_line: int = 60) -> dict:
    passed_students = get_passed_students(scores, pass_line)
    student_count = len(scores)
    average = sum(scores.values()) / student_count if student_count > 0 else 0
    max_score = max(scores.values()) if student_count > 0 else None
    min_score = min(scores.values()) if student_count > 0 else None
    failed_count = student_count - len(passed_students)
    top_students = [
        name for name, score in passed_students.items() if score == max_score
    ]
    return {
        "student_count": student_count,
        "average": round(average, 2),
        "max_score": max_score,
        "min_score": min_score,
        "passed_students": passed_students,
        "failed_count": failed_count,
        "top_students": top_students,
    }


# 题目 2：订单金额计算器（*args、**kwargs、默认参数）

# 实现一个可接收任意数量商品价格、并接收可选订单配置的计算器。商品价格通过 *prices 传入，订单配置通过 **options 传入。

# 请实现以下函数：

# def calculate_order(*prices: float, **options: float) -> dict[str, float]:
#     ...
# 允许的配置项只有：

# discount：折扣率，默认 0.0，范围为 0.0～1.0。例如 0.2 表示打八折。
# tax_rate：税率，默认 0.0，不能小于 0.0。
# 计算规则必须按以下顺序执行：

# subtotal = 所有商品价格之和。
# discount_amount = subtotal × discount。
# taxable_amount = subtotal - discount_amount。
# tax_amount = taxable_amount × tax_rate。
# total = taxable_amount + tax_amount。
# 具体要求：

# 返回字典，必须包含 subtotal、discount_amount、taxable_amount、tax_amount、total 五个字段，所有金额四舍五入保留两位小数。
# 不传商品价格时，所有金额均为 0.0。
# 价格不能为负数；discount 必须在 0～1 之间；tax_rate 不能为负数。
# 出现未知配置项时，抛出 ValueError，并在错误信息中说明未知配置项名称。
# 非法输入也必须抛出 ValueError，不能静默忽略。
# 不能修改调用方传入的任何数据（本题参数均为数值）。
# 验收样例：

# calculate_order(100, 50, discount=0.2, tax_rate=0.1)

# # 应返回：
# {
#     "subtotal": 150.0,
#     "discount_amount": 30.0,
#     "taxable_amount": 120.0,
#     "tax_amount": 12.0,
#     "total": 132.0
# }
# 再自行验证默认配置、零商品、多个商品、非法折扣率、负价格、未知配置项等情况。


def calculate_order(*prices: float, **options: float) -> dict[str, float]:
    print(prices)
    print(options)

    subtotal = sum(prices)
    discount = options.get("discount", 0.0)
    tax_rate = options.get("tax_rate", 0.0)
    discount_amount = subtotal * discount
    taxable_amount = subtotal - discount_amount
    tax_amount = taxable_amount * tax_rate
    total = taxable_amount + tax_amount
    return {
        "subtotal": round(subtotal, 2),
        "discount_amount": round(discount_amount, 2),
        "taxable_amount": round(taxable_amount, 2),
        "tax_amount": round(tax_amount, 2),
        "total": round(total, 2),
    }


# 传入两个商品价格，折扣率 20%，税率 10%
result = calculate_order(100.0, 50.0, discount=0.2, tax_rate=0.1)
print(result)

# 预期结果：
# {
#     "subtotal": 150.0,
#     "discount_amount": 30.0,
#     "taxable_amount": 120.0,
#     "tax_amount": 12.0,
#     "total": 132.0
# }


# 题目 3：商品价格策略管理器（闭包、lambda、函数作为参数）

# 实现一个简单的商品价格策略模块。系统可以创建不同折扣策略，并使用指定字段对商品列表排序。

# 请实现以下函数，签名保持一致：

# from collections.abc import Callable

# def make_discount(rate: float) -> Callable[[float], float]:
#     ...

# def apply_discount(
#     products: list[dict[str, str | float]],
#     discount_fn: Callable[[float], float]
# ) -> list[dict[str, str | float]]:
#     ...

# def sort_products(
#     products: list[dict[str, str | float]],
#     key: str = "price",
#     reverse: bool = False
# ) -> list[dict[str, str | float]]:
#     ...
# 商品数据格式固定为：

# products = [
#     {"name": "Keyboard", "price": 299.0, "stock": 10},
#     {"name": "Mouse", "price": 99.0, "stock": 30},
#     {"name": "Monitor", "price": 1299.0, "stock": 5}
# ]
# 具体要求：

# make_discount(rate)：检查折扣率必须在 0～1 之间；返回一个内部函数。内部函数接收原价并返回打折后的价格，结果保留两位小数。内部函数必须使用外层函数的 rate，形成闭包。
# apply_discount(products, discount_fn)：把传入的折扣函数应用到每个商品的 price；返回新的商品列表，不得修改原列表及其中的商品字典。
# sort_products(products, key, reverse)：只允许按 name、price、stock 排序；使用 lambda 提供排序键；返回新列表，不得改变原列表顺序。
# 排序字段不在允许列表中时，抛出 ValueError。
# 折扣策略不能写死在 apply_discount 中；调用方可以传入不同的折扣函数。
# 验收样例：

# discount_20 = make_discount(0.2)
# discount_50 = make_discount(0.5)

# discount_20(100)  # 80.0
# discount_50(100)  # 50.0

# discounted = apply_discount(products, discount_20)
# sorted_products = sort_products(products, key="price", reverse=True)
# 检查点：原始 products 的价格和顺序不能发生变化；discount_20 和 discount_50 必须能独立保存各自的折扣率。


def make_discount(rate: float) -> Callable[[float], float]:
    def discount_fn(price: float) -> float:
        return round(price * (1 - rate), 2)

    return discount_fn


class Product(TypedDict):
    name: str
    price: float
    stock: int


def apply_discount(
    products: list[Product], discount_fn: Callable[[float], float]
) -> list[Product]:
    price: list[Product] = []
    for product in products:
        price.append(
            {
                **product,
                "price": discount_fn(product["price"]),
            }
        )
    return price


# 调试数据
products = [
    {"name": "Keyboard", "price": 299.0, "stock": 10},
    {"name": "Mouse", "price": 99.0, "stock": 30},
    {"name": "Monitor", "price": 1299.0, "stock": 5},
]

products.extend

# def discount_fn(price: float) -> float:
#     return round(price * (1 - 0.75), 2)


# print(apply_discount(products, discount_fn))


def sort_products(
    products: list[Product], key: str = "price", reverse: bool = False
) -> list[Product]:
    # 只允许按商品名称、价格或库存排序
    if key not in ("name", "price", "stock"):
        raise ValueError(f"不支持的排序字段：{key}")

    # 返回排序后的新列表，保留原列表顺序
    return sorted(
        products,
        key=lambda x: x[key],
        reverse=reverse,
    )
