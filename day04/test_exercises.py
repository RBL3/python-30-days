import unittest

from exercises import (
    BankAccount,
    Developer,
    Employee,
    Product,
    ShoppingCart,
)


class TestBankAccount(unittest.TestCase):
    """银行账户测试"""

    def setUp(self):
        self.account = BankAccount("Berlin", 100)

    def test_deposit_and_withdraw(self):
        self.assertEqual(self.account.deposit(50), 150)
        self.assertEqual(self.account.withdraw(30), 120)
        self.assertEqual(self.account.balance, 120)

        self.assertEqual(
            self.account.get_statement(),
            [
                {"type": "deposit", "amount": 50, "balance_after": 150},
                {"type": "withdraw", "amount": 30, "balance_after": 120},
            ],
        )

    def test_invalid_owner(self):
        for owner in ("", "   ", None, 123):
            with self.subTest(owner=owner):
                with self.assertRaises(ValueError):
                    BankAccount(owner, 100)

    def test_negative_initial_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("Berlin", -1)

    def test_invalid_transaction_amount(self):
        for amount in (0, -1):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.deposit(amount)

                with self.assertRaises(ValueError):
                    self.account.withdraw(amount)

        self.assertEqual(self.account.balance, 100)
        self.assertEqual(self.account.get_statement(), [])

    def test_insufficient_balance(self):
        self.account.deposit(20)
        statement_before = self.account.get_statement()

        with self.assertRaises(ValueError):
            self.account.withdraw(200)

        self.assertEqual(self.account.balance, 120)
        self.assertEqual(self.account.get_statement(), statement_before)

    def test_withdraw_entire_balance(self):
        self.assertEqual(self.account.withdraw(100), 0)
        self.assertEqual(self.account.balance, 0)

    def test_balance_is_read_only(self):
        with self.assertRaises(AttributeError):
            self.account.balance = 200

        self.assertEqual(self.account.balance, 100)

    def test_statement_is_independent_copy(self):
        statement = self.account.get_statement()
        self.account.deposit(50)

        self.assertEqual(statement, [])

        statement = self.account.get_statement()
        statement[0]["amount"] = 999

        self.assertEqual(
            self.account.get_statement()[0]["amount"],
            50,
        )


class TestEmployee(unittest.TestCase):
    """员工和继承测试"""

    def test_employee_salary(self):
        employee = Employee("Alex", 12000)

        self.assertEqual(employee.calculate_salary(), 12000)
        self.assertIn("Alex", employee.describe())

    def test_developer_salary(self):
        developer = Developer("Lin", 15000, "Python", 2000)

        self.assertEqual(developer.calculate_salary(), 17000)
        self.assertIn("Lin", developer.describe())
        self.assertIn("Python", developer.describe())

    def test_developer_default_bonus(self):
        developer = Developer("Lin", 15000, "Python")

        self.assertEqual(developer.calculate_salary(), 15000)

    def test_invalid_employee_name(self):
        for name in ("", "   ", None, 123):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    Employee(name, 12000)

    def test_negative_base_salary(self):
        with self.assertRaises(ValueError):
            Employee("Alex", -1)

    def test_invalid_developer_language(self):
        with self.assertRaises(ValueError):
            Developer("Lin", 15000, "", 2000)

    def test_negative_bonus(self):
        with self.assertRaises(ValueError):
            Developer("Lin", 15000, "Python", -1)


class TestProduct(unittest.TestCase):
    """商品模型测试"""

    def test_create_product(self):
        product = Product("Mouse", 99, 20)

        self.assertEqual(product.name, "Mouse")
        self.assertEqual(product.price, 99)
        self.assertEqual(product.stock, 20)

    def test_create_product_from_dict(self):
        data = {
            "name": "Mouse",
            "price": 99,
            "stock": 20,
        }

        product = Product.from_dict(data)

        self.assertEqual(product, Product("Mouse", 99, 20))

    def test_valid_price(self):
        self.assertTrue(Product.is_valid_price(0))
        self.assertTrue(Product.is_valid_price(99))
        self.assertFalse(Product.is_valid_price(-1))

    def test_invalid_product_name(self):
        for name in ("", "   ", None, 123):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    Product(name, 99, 20)

    def test_invalid_product_price(self):
        with self.assertRaises(ValueError):
            Product("Mouse", -1, 20)

    def test_invalid_product_stock(self):
        for stock in (-1, 1.5, "20", True):
            with self.subTest(stock=stock):
                with self.assertRaises(ValueError):
                    Product("Mouse", 99, stock)

    def test_missing_product_field(self):
        with self.assertRaises(ValueError):
            Product.from_dict(
                {
                    "name": "Mouse",
                    "price": 99,
                }
            )

    def test_invalid_product_data(self):
        with self.assertRaises(ValueError):
            Product.from_dict(
                {
                    "name": "Mouse",
                    "price": 99,
                    "stock": "20",
                }
            )


class TestShoppingCart(unittest.TestCase):
    """购物车测试"""

    def setUp(self):
        self.cart = ShoppingCart()
        self.keyboard = Product("Keyboard", 299, 10)
        self.mouse = Product("Mouse", 99, 20)

    def find_item(self, product_name):
        """根据商品名称从购物车列表中查找商品。"""
        return next(
            (
                item
                for item in self.cart.get_items()
                if item["product"].name == product_name
            ),
            None,
        )

    def test_add_products_and_calculate_total(self):
        self.cart.add_product(self.keyboard, 2)
        self.cart.add_product(self.mouse, 1)

        self.assertEqual(self.cart.calculate_total(), 697.0)
        self.assertEqual(self.find_item("Keyboard")["quantity"], 2)
        self.assertEqual(self.find_item("Mouse")["quantity"], 1)

    def test_add_same_product(self):
        self.cart.add_product(self.keyboard, 2)
        self.cart.add_product(self.keyboard, 3)

        self.assertEqual(self.find_item("Keyboard")["quantity"], 5)
        self.assertEqual(self.cart.calculate_total(), 1495.0)

    def test_empty_cart(self):
        self.assertEqual(self.cart.calculate_total(), 0.0)
        self.assertEqual(self.cart.get_items(), [])

    def test_invalid_quantity(self):
        for quantity in (0, -1, 1.5, True):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    self.cart.add_product(self.keyboard, quantity)

        self.assertEqual(self.cart.get_items(), [])

    def test_exceed_stock(self):
        self.cart.add_product(self.keyboard, 2)

        with self.assertRaises(ValueError):
            self.cart.add_product(self.keyboard, 9)

        self.assertEqual(self.find_item("Keyboard")["quantity"], 2)
        self.assertEqual(self.cart.calculate_total(), 598.0)

    def test_add_product_exceed_stock_initially(self):
        with self.assertRaises(ValueError):
            self.cart.add_product(self.keyboard, 11)

        self.assertEqual(self.cart.get_items(), [])

    def test_remove_product(self):
        self.cart.add_product(self.mouse, 2)
        self.cart.remove_product("Mouse")

        self.assertEqual(self.cart.calculate_total(), 0.0)
        self.assertEqual(self.cart.get_items(), [])

    def test_remove_missing_product(self):
        with self.assertRaises(KeyError):
            self.cart.remove_product("Missing")

    def test_get_items_is_independent_copy(self):
        self.cart.add_product(self.keyboard, 2)

        items = self.cart.get_items()
        items[0]["quantity"] = 999

        self.assertEqual(self.find_item("Keyboard")["quantity"], 2)


if __name__ == "__main__":
    unittest.main()
