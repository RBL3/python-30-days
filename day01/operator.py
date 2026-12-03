# ==、!=、>、<、>=、<= and、or、not 真值判断 == 与 is 的区别


def main():
    # 加法运算 +
    a = 10 + 5
    print(a)
    print(type(a))  # 输出 int

    # 比较运算：结果是布尔值 True 或 False
    print(10 == 5)  # False：是否相等
    print(10 != 5)  # True：是否不相等
    print(10 > 5)  # True：是否大于
    print(10 < 5)  # False：是否小于
    print(10 >= 10)  # True：是否大于或等于
    print(5 <= 5)  # True：是否小于或等于

    # 逻辑运算：and 要求两边都为真，or 要求至少一边为真，not 取反
    print(10 > 5 and 3 < 5)  # True
    print(10 > 5 and 3 > 5)  # False
    print(10 < 5 or 3 < 5)  # True
    print(10 < 5 or 3 > 5)  # False
    print(not (10 > 5))  # False

    # 真值判断：None、数值零、空字符串和空容器等为假
    print(bool(None))  # False
    print(bool(0))  # False
    print(bool(""))  # False
    print(bool([]))  # False
    print(bool({}))  # False
    print(bool(1))  # True
    print(bool("False"))  # True：非空字符串，即使内容是 "False"
    print(bool([0]))  # True：非空列表，即使元素是 0

    # and 返回第一个为假的操作数，否则返回最后一个操作数
    print("" and "Python")  # 空字符串：左边为假，不再计算右边
    print("Hello" and "Python")  # Python：左边为真，返回右边

    # or 返回第一个为真的操作数，否则返回最后一个操作数
    print("Hello" or "Python")  # Hello：左边为真，不再计算右边
    print("" or "Python")  # Python：左边为假，返回右边

    # == 比较值是否相等，is 比较是否为同一个对象
    first = [1, 2]
    second = [1, 2]
    same = first
    print(first == second)  # True：两个列表的内容相同
    print(first is second)  # False：两个列表是不同对象
    print(first is same)  # True：两个变量引用同一个列表

    # 判断 None 使用 is 或 is not，比较数值和字符串通常使用 ==
    value = None
    print(value is None)  # True
    print(value is not None)  # False


if __name__ == "__main__":
    main()
