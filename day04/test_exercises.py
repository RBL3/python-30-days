import ast
from pathlib import Path
import unittest


# 原文件有会抛异常的顶层演示代码，只加载导入语句和类定义，避免执行演示。
source_path = Path(__file__).with_name("exercises.py")
module = ast.parse(source_path.read_text(encoding="utf-8"))
module.body = [
    node
    for node in module.body
    if isinstance(node, (ast.Import, ast.ImportFrom, ast.ClassDef))
]
namespace = {"__name__": __name__}
exec(compile(module, str(source_path), "exec"), namespace)

# 获取原文件中的类，下面的测试直接调用其现有实现。
BankAccount = namespace["BankAccount"]
Employee = namespace["Employee"]
Developer = namespace["Developer"]
Product = namespace["Product"]
ShoppingCart = namespace["ShoppingCart"]


class TestBankAccount(unittest.TestCase):
    def test_deposit_and_withdraw(self):
        # 正常情况：assertEqual 检查方法返回值、余额和完整流水。
        account = BankAccount("Berlin", 100)
        self.assertEqual(account.deposit(50), 150)
        self.assertEqual(account.withdraw(30), 120)
        self.assertEqual(account.balance, 120)
        self.assertEqual(
            account.get_statement(),
            [
                {"type": "deposit", "amount": 50, "balance_after": 150},
                {"type": "withdraw", "amount": 30, "balance_after": 120},
            ],
        )

    def test_invalid_initial_values(self):
        # 异常情况：subTest 分别测试空白姓名和负数余额，assertRaises 检查异常类型。
        for owner, balance in [("   ", 0), ("Berlin", -1)]:
            with self.subTest(owner=owner, balance=balance):
                with self.assertRaises(ValueError):
                    BankAccount(owner, balance)

    def test_invalid_transaction_amount(self):
        # 边界/异常情况：存取款金额为零或负数时，余额和流水都不应改变。
        account = BankAccount("Berlin", 100)
        for method in (account.deposit, account.withdraw):
            for amount in (0, -1):
                with self.subTest(method=method.__name__, amount=amount):
                    with self.assertRaises(ValueError):
                        method(amount)
                    self.assertEqual(account.balance, 100)
                    self.assertEqual(account.get_statement(), [])

    def test_insufficient_balance(self):
        # 异常情况：余额不足时，不应改变已有余额和流水。
        account = BankAccount("Berlin", 100)
        account.deposit(20)
        statement = account.get_statement()
        with self.assertRaises(ValueError):
            account.withdraw(200)
        self.assertEqual(account.balance, 120)
        self.assertEqual(account.get_statement(), statement)

    def test_withdraw_entire_balance(self):
        # 边界情况：允许取出全部余额，剩余余额为零。
        account = BankAccount("Berlin", 100)
        self.assertEqual(account.withdraw(100), 0)
        self.assertEqual(account.balance, 0)

    def test_balance_is_read_only(self):
        # 封装要求：给只读属性赋值应抛出 AttributeError。
        account = BankAccount("Berlin", 100)
        with self.assertRaises(AttributeError):
            account.balance = 200
        self.assertEqual(account.balance, 100)


class TestEmployee(unittest.TestCase):
    def test_employee_salary_and_description(self):
        # 正常情况：检查基础工资，并用 assertIn 检查描述包含姓名。
        employee = Employee("Alex", 12000)
        self.assertEqual(employee.calculate_salary(), 12000)
        self.assertIn("Alex", employee.describe())

    def test_developer_salary_and_description(self):
        # 正常情况：期望基础工资加奖金；当前实现的私有属性访问问题会让此测试报错。
        developer = Developer("Lin", 15000, "Python", 2000)
        self.assertEqual(developer.calculate_salary(), 17000)
        self.assertIn("Lin", developer.describe())
        self.assertIn("Python", developer.describe())

    def test_negative_bonus(self):
        # 异常情况：开发工程师的奖金不能为负数。
        with self.assertRaises(ValueError):
            Developer("Lin", 15000, "Python", -1)


class TestProduct(unittest.TestCase):
    def test_from_dict(self):
        # 正常情况：dataclass 支持按字段比较两个实例。
        product = Product.from_dict({"name": "Mouse", "price": 99, "stock": 20})
        self.assertEqual(product, Product("Mouse", 99, 20))

    def test_price_boundary(self):
        # 边界情况：价格为零合法，负数非法。
        self.assertTrue(Product.is_valid_price(0))
        self.assertFalse(Product.is_valid_price(-1))

    def test_missing_field(self):
        # 异常情况：缺少 stock 字段时，应抛出 ValueError。
        with self.assertRaises(ValueError):
            Product.from_dict({"name": "Mouse", "price": 99})


class TestShoppingCart(unittest.TestCase):
    def test_add_products_and_total(self):
        # 正常情况：同名商品数量累加，总价按单价乘数量计算。
        cart = ShoppingCart()
        keyboard = Product("Keyboard", 299, 10)
        cart.add_product(keyboard)
        cart.add_product(keyboard)
        cart.add_product(Product("Mouse", 99, 20))
        self.assertEqual(cart.calculate_total(), 697.0)
        self.assertEqual(cart.get_items()["Keyboard"]["quantity"], 2)

    def test_empty_cart(self):
        # 边界情况：空购物车总价为 0.0。
        self.assertEqual(ShoppingCart().calculate_total(), 0.0)

    def test_exceed_stock(self):
        # 异常情况：累加数量超过库存时，已有数量和总价保持不变。
        cart = ShoppingCart()
        keyboard = Product("Keyboard", 299, 10)
        cart.add_product(keyboard, 2)
        with self.assertRaises(ValueError):
            cart.add_product(keyboard, 9)
        self.assertEqual(cart.get_items()["Keyboard"]["quantity"], 2)
        self.assertEqual(cart.calculate_total(), 598.0)

    def test_remove_product(self):
        # 正常情况：删除商品后，购物车总价归零。
        cart = ShoppingCart()
        cart.add_product(Product("Mouse", 99, 20))
        cart.remove_product("Mouse")
        self.assertEqual(cart.calculate_total(), 0.0)

    def test_remove_missing_product(self):
        # 异常情况：删除不存在的商品时，应抛出 KeyError。
        with self.assertRaises(KeyError):
            ShoppingCart().remove_product("Missing")


# 直接运行此测试文件时，由 unittest 自动收集并执行 test_ 开头的方法。
if __name__ == "__main__":
    unittest.main()
