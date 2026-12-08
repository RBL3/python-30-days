# 题目 1：银行账户与账户流水（类、实例状态、封装）
# 在 day04/exercises.py 中实现：

# class BankAccount:
#     def __init__(self, owner: str, initial_balance: float = 0.0):
#         ...

#     def deposit(self, amount: float) -> float:
#         ...

#     def withdraw(self, amount: float) -> float:
#         ...

#     def get_statement(self) -> list[dict]:
#         ...

#     @property
#     def balance(self) -> float:
#         ...
# 要求：

# owner 必须是去除首尾空格后非空的字符串；initial_balance 不能为负数。
# 余额保存在实例内部，通过只读 property 暴露；外部不能通过给 account.balance 赋值修改余额。
# deposit 和 withdraw 的 amount 必须是大于 0 的数值；非法金额抛出 ValueError。
# 余额不足时 withdraw 抛出 ValueError，账户余额和流水都不能改变。
# 每次成功存款或取款后，记录一条流水，至少包含 type（deposit/withdraw）、amount、balance_after。
# get_statement 返回流水副本，调用方修改返回列表不能影响账户内部流水。
# 验收示例：创建余额 100 的账户，存入 50，再取出 30，余额应为 120，流水有两条；尝试取出 200 应失败且余额仍为 120

from copy import deepcopy
from dataclasses import dataclass
from typing import Literal, TypedDict


class Statement(TypedDict):
    type: Literal["deposit", "withdraw"]
    amount: float
    balance_after: float


class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        # 错误笔记 isinstance用于判断类型
        if not isinstance(owner, str) or owner.strip() == "":
            raise ValueError("账户持有人姓名不能为空")
        if initial_balance < 0:
            raise ValueError("初始金额不能为负数")
        self.owner = owner
        self.__balance = initial_balance
        self.__statement: list[Statement] = []

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self.__balance += amount
        self.__statement.append(
            {"type": "deposit", "amount": amount, "balance_after": self.__balance}
        )
        return self.__balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("取款金额必须大于 0")
        if amount > self.__balance:
            raise ValueError("余额不足")
        self.__balance -= amount
        self.__statement.append(
            {"type": "withdraw", "amount": amount, "balance_after": self.__balance}
        )
        return self.__balance

    def get_statement(self) -> list[Statement]:
        # 错误笔记deepcopy用于深拷贝
        return deepcopy(self.__statement)

    @property
    def balance(self) -> float:
        return self.__balance


my_wallet = BankAccount("Berlin", 100)
my_wallet.deposit(50)
my_wallet.withdraw(30)
print(my_wallet.balance)
print(my_wallet.get_statement())


# 题目 2：员工与开发工程师（继承、重写、super）
# 实现以下类：

# class Employee:
#     def __init__(self, name: str, base_salary: float):
#         ...

#     def calculate_salary(self) -> float:
#         ...

#     def describe(self) -> str:
#         ...

# class Developer(Employee):
#     def __init__(
#         self,
#         name: str,
#         base_salary: float,
#         language: str,
#         bonus: float = 0.0
#     ):
#         ...

#     def calculate_salary(self) -> float:
#         ...

#     def describe(self) -> str:
#         ...
# 要求：

# Employee 保存姓名和基础工资；姓名不能为空，基础工资不能为负。
# Employee.calculate_salary() 返回基础工资。
# Developer 继承 Employee，额外保存 language 和 bonus；language 不能为空，bonus 不能为负。
# Developer.calculate_salary() 返回基础工资加 bonus。
# Developer.__init__() 必须通过 super() 初始化父类部分。
# Developer.describe() 应复用父类 describe() 的信息，并补充开发语言；具体文案格式自行定义，但要稳定。
# 验收示例：Employee("Alex", 12000) 的工资为 12000；Developer("Lin", 15000, "Python", 2000) 的工资为 17000。两类的 describe() 都应包含姓名，开发工程师描述还应包含语言。


class Employee:
    def __init__(self, name: str, base_salary: float):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("姓名不能为空")
        if base_salary < 0:
            raise ValueError("基础工资不能为负数")
        self.name = name
        self._base_salary = base_salary

    def calculate_salary(self) -> float:
        return self._base_salary

    def describe(self) -> str:
        return f"{self.name} 的基础工资为 {self._base_salary}"


class Developer(Employee):
    def __init__(
        self, name: str, base_salary: float, language: str, bonus: float = 0.0
    ):
        if language.strip() == "":
            raise ValueError("开发语言不能为空")
        if bonus < 0:
            raise ValueError("奖金不能为负数")
        super().__init__(name, base_salary)
        self.language = language
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self._base_salary + self.bonus

    def describe(self) -> str:
        return f"{super().describe()} 开发语言为 {self.language} 奖金为 {self.bonus}"


zhang = Employee("Zhang", 12000)
print(zhang.describe())

lin = Developer("Lin", 15000, "Python", 2000)
print(lin.describe())


# 题目 3：商品模型与购物车（dataclass、类方法、静态方法）
# 使用 dataclasses.dataclass 实现：

# from dataclasses import dataclass

# @dataclass
# class Product:
#     name: str
#     price: float
#     stock: int

#     @classmethod
#     def from_dict(cls, data: dict) -> "Product":
#         ...

#     @staticmethod
#     def is_valid_price(price: float) -> bool:
#         ...

# class ShoppingCart:
#     def __init__(self):
#         ...

#     def add_product(self, product: Product, quantity: int = 1) -> None:
#         ...

#     def remove_product(self, product_name: str) -> None:
#         ...

#     def calculate_total(self) -> float:
#         ...

#     def get_items(self) -> list[dict]:
#         ...
# 要求：

# Product.name 不能为空；price 必须大于等于 0；stock 必须是非负整数。
# Product.is_valid_price(price) 返回价格是否合法的布尔值；Product.from_dict(data) 根据 name、price、stock 创建对象，缺少字段或字段不合法时抛出 ValueError。
# 购物车按商品名称记录商品和数量；添加数量必须是正整数，不能超过该商品库存。
# 同名商品再次添加时累加数量，但总数量不能超过库存；超出时抛出 ValueError，购物车保持原状。
# remove_product 删除指定商品；不存在时抛出 KeyError。
# calculate_total 返回所有商品的单价乘数量之和，保留两位小数；空购物车返回 0.0。
# get_items 返回购物车内容的副本，不能让调用方修改结果影响购物车内部数据。
# 验收示例：添加键盘（299 元，库存 10）数量 2、鼠标（99 元，库存 20）数量 1，总价应为 697.0；再添加键盘数量 9 应失败，购物车内容和总价保持不变


@dataclass
class Product:
    name: str
    price: float
    stock: int

    # 错误笔记 __post_init__ 可以拦截传参错误
    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("商品名称不能为空")

        if not Product.is_valid_price(self.price):
            raise ValueError("商品价格不能为负数")

        if (
            isinstance(self.stock, bool)
            or not isinstance(self.stock, int)
            or self.stock < 0
        ):
            raise ValueError("库存必须是非负整数")

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        if not isinstance(data, dict):
            raise TypeError("商品数据必须是字典")

        required_fields = {"name", "price", "stock"}

        if set(data.keys()) != required_fields:
            raise ValueError("商品数据字段不正确")

        try:
            return cls(**data)
        except (TypeError, KeyError) as exc:
            raise ValueError("商品数据格式错误") from exc

    @staticmethod
    def is_valid_price(price: float) -> bool:
        return price >= 0


product = Product("Keyboard", 299, 10)
product_2 = Product.from_dict({"name": "Mouse", "price": 99, "stock": 20})
print(product)
print(product_2)


class ShoppingCartItem(TypedDict):
    product: Product
    quantity: int


class ShoppingCart:
    def __init__(self):
        self.__products: dict[str, ShoppingCartItem] = {}

    def add_product(self, product: Product, quantity: int = 1) -> None:
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("添加数量必须大于正整数")
        target_product = self.__products.get(product.name, None)
        if target_product is None:
            if quantity > product.stock:
                raise ValueError(f"商品 {product.name} 库存不足")
            self.__products[product.name] = {"product": product, "quantity": quantity}
        else:
            if target_product["quantity"] + quantity > product.stock:
                raise ValueError(f"商品 {product.name} 库存不足")
            target_product["quantity"] += quantity

    def remove_product(self, product_name: str) -> None:
        if self.__products.get(product_name, None) is None:
            raise KeyError(f"商品 {product_name} 不存在")
        del self.__products[product_name]

    def calculate_total(self) -> float:
        total = 0.0
        for item in self.__products.values():
            total += item["product"].price * item["quantity"]
        return round(total, 2)

    def get_items(self) -> list[dict]:
        # 错误笔记
        return deepcopy(
            [
                {"product": item["product"], "quantity": item["quantity"]}
                for item in self.__products.values()
            ]
        )


my_cart = ShoppingCart()
my_cart.add_product(
    Product.from_dict({"name": "Keyboard", "price": 299, "stock": 10}), 2
)
my_cart.add_product(Product.from_dict({"name": "Mouse", "price": 99, "stock": 20}), 1)
print(my_cart.calculate_total())
print(my_cart.get_items())

# my_cart.add_product(
#     Product.from_dict({"name": "Keyboard", "price": 299, "stock": 10}), 9
# )
# print(my_cart.calculate_total())
# print(my_cart.get_items())
