### L1：基础题（共 5 题）

# 1. 定义 name、age、height、is_student 四个变量，分别使用合适的数据类型，并打印它们的类型。
name: str = "张三"
print(type(name))
print(type(name) is str)
age: int = 18
print(type(age))
height: float = 1.75
print(type(height))
is_student: bool = True
print(type(is_student))


# 2. 输入一个整数，输出它的平方、两倍和是否为偶数。
def count():
    a = int(input("请输入一个整数："))
    if type(a) is not int:
        print("请输入一个整数")
        return

    double = a * 2
    if double % 2 == 0:
        print("是偶数")
    else:
        print("是奇数")

    square = a**2
    if square % 2 == 0:
        print("是偶数")
    else:
        print("是奇数")


# count()


# 3. 输入一个字符串，去掉首尾空格后，输出字符数、大写形式，以及按空格拆分后的单词列表。
def string():
    a = input("请输入一个字符串：")
    b = a.strip()

    print(b.__len__())

    print(b.upper())

    print(b.split())


# string()


# 4. 使用 f-string 输出：我叫 XXX，今年 XX 岁。
name = "berlin"
age = 18
print(f"我叫 {name}，今年 {age} 岁。")
# 5. 定义两个内容相同但分别创建的字符串或列表，观察 == 和 is 的结果，并解释原因。不要依赖字符串驻留等实现细节作为判断依据。
str1 = "hello"
str2 = "hello"
print(str1 == str2)  # True
print(str1 is str2)  # True

# 列表是可变对象，所以 is 会返回 False
arr1 = [1, 2, 3]
arr2 = [1, 2, 3]
print(arr1 == arr2)  # True
print(arr1 is arr2)  # False

# == 比较两个对象值是否相等
# is 比较两个对象是否是同一个对象
# 判断 None 时使用 is None。


### L2：用户信息录入
# 编写程序，依次读取用户的姓名、年龄和城市，最后格式化输出：
# 用户 Berlin，年龄 30 岁，来自 Singapore。

# 要求：
# - 姓名和城市去除首尾空格。
# - 年龄转换为整数。
# - 根据年龄判断是否成年（18 岁及以上）。
# - 对空姓名、空城市给出提示。


# 今天暂时不要求掌握 try/except；遇到非法年龄输入，可以先提示用户输入合法整数。异常处理会在 Day 5 系统学习。
def user_info():
    while True:
        name = input("请输入姓名：").strip()
        if name == "":
            print("检查到未输入姓名")
            name = input("请输入姓名：")
            continue
        break
    while True:
        age = input("请输入年龄：").strip()
        if age == "":
            print("检查到未输入年龄")
            age = input("请输入年龄：")
            continue
        try:
            age_num = int(age)
            break
        except ValueError:
            print("年龄不合法")
            age = input("请输入年龄：")
            continue
    while True:
        city = input("请输入城市：").strip()
        if city == "":
            print("检查到未输入城市")
            city = input("请输入城市：")
            continue
        break

    print(f"用户 {name}，年龄 {age_num} 岁，来自 {city}。")
    return name, age_num, city


# user_info()


### L3：命令行用户信息管理
# 实现一个简单的命令行程序：
# 1. 输入姓名、年龄、城市。
# 2. 输出整理后的用户信息。
# 3. 根据年龄输出“成年”或“未成年”。
# 4. 如果姓名或城市为空，提示重新输入。
# 5. 允许用户选择是否再录入一位用户。


def add_user_info():
    name, age, city = user_info()
    # 根据年龄生成成年状态文案
    status = "成年" if int(age) >= 18 else "未成年"
    print(f"用户 {name}，年龄 {age} 岁，来自 {city}，{status}。")


def add_user():
    add_user_info()
    while True:
        choice = input("是否再录入一位用户？（y/n）：")
        if choice.lower().strip() == "y":
            add_user_info()
            continue
        if choice.lower().strip() == "n":
            print("录入录入完成")
            break
        print("输入错误，请重新输入")


add_user()
