# L1：基础练习（建议 40～50 分钟）

# 创建一个包含 1～10 的列表，完成索引、切片、追加、插入、删除、排序和反转操作。
arr = [num + 1 for num in range(10)]
print(arr)

## 索引
print(arr[1])  # -> 2

## 切片
print(arr[1:3])  # -> [2, 3] 中间有两位 不取index位:后的数据

## 追加元素append [1 ~ 11]
arr.append(11)
print(arr)

## 插入 inset 在index序号位前面插入
arr.insert(3, 12)
print(arr)

## 删除
del arr[0]
arr.pop(1)
print(arr)

## 排序
arr.sort()  # 默认升序
print(arr)
arr.sort(reverse=True)  # 降序
print(arr)

### 关于排序的第二个参数
arr_str = [
    "beijing",
    "guangzhou",
    "shanghai",
]
arr_str.sort(key=len)
print(arr_str)

## 翻转
arr_str.reverse()
print(arr_str)

### 上述所有的操作都会改变原数组


# 给定一组数字，使用列表推导式生成所有偶数的平方。
the_number = [1, 2, 3, 5, 9, 12, 18, 7]
new_number = [x**2 for x in the_number if x % 2 == 0]
print(new_number)

# 统计一段文本中每个单词出现的次数，结果保存到 dict 中；大小写处理方式自行说明。
## 忽略大小写
str_1 = "berlin up niu Niu"
count = {}
for i in str_1:
    item = i.lower()
    if item.strip() == "":
        continue
    if count.get(item) != None:
        count[item] = count[item] + 1
    else:
        count[item] = 1
print(count)

## 未忽略大小写
str_2 = "berlin up niu Niu"
count_2 = {}
for item in str_2:
    if item.strip() == "":
        continue
    if count_2.get(item) != None:
        count_2[item] = count_2[item] + 1
    else:
        count_2[item] = 1
print(count_2)

# 给定两个列表，使用 set 找出交集、并集和仅存在于第一个列表中的元素。
list_1 = [1, 2]
list_2 = [2, 3]

list_set_1 = set(list_1)
list_set_2 = set(list_2)

## 交集
print(list_set_1 & list_set_2)

## 并集
print(list_set_1 | list_set_2)

## 仅存在于第一个列表中的元素
print(list_set_1 - list_set_2)

# 用 tuple 保存一个人的姓名、年龄和城市，并通过解包分别赋值给变量。
person = ("林悦", 24, "上海")
name, age, city = person

print(name)  # 林悦
print(age)  # 24
print(city)  # 上海

# 写代码验证列表赋值共享引用、copy 创建新列表的区别，并用输出解释结果。
# 1. 列表赋值：共享同一个列表对象（同一引用）
a = [1, 2, 3]
b = a

print("初始 a:", a, "id(a):", id(a))
print("初始 b:", b, "id(b):", id(b))
print("a 与 b 是否指向同一对象 (a is b):", a is b)

b.append(4)
print("修改 b 后 -> a:", a)
print("修改 b 后 -> b:", b)

print("-" * 40)

# 2. 使用 .copy()：创建新的外层列表对象
c = a.copy()

print("拷贝后 c:", c, "id(c):", id(c))
print("a 与 c 是否指向同一对象 (a is c):", a is c)

c.append(5)
print("修改 c 后 -> a:", a)
print("修改 c 后 -> c:", c)

# L2：综合练习——数据统计（建议 25～35 分钟）

# 给定一组学生成绩数据，例如：

scores = {"Alice": 88, "Bob": 72, "Cindy": 95, "David": 59, "Eva": 88}
# 输出所有学生及成绩。
scores_keys = scores.keys()
for name in scores_keys:
    print(f"姓名{name}  -> 分数{scores[name]}")
# 计算平均分、最高分、最低分。
## 平均分
scores_values = scores.values()
count = 0
for num in scores_values:
    count = count + num
print(f"平均分{count / len(scores_values)}")

## 最高分
print(max(scores_values))
## 最低分
print(min(scores_values))

# 筛选出成绩不低于 80 分的学生，生成一个新字典。
excellent = {name: scores[name] for name in scores if scores[name] >= 80}
print(excellent)
# 找出所有获得最高分的学生（最高分可能并列）。
scores_max = 0  # 设计一个最高分标准线
names = set()  # 名字存储栈
for item in scores_keys:
    if scores[item] > scores_max:
        names.clear()
        names.add(item)
        scores_max = scores[item]
    elif scores[item] == scores_max:
        names.add(item)
    continue

print(f"最高分人员{names} 分数{scores_max}")
# 统计及格人数和不及格人数。
unqualified = set()
## 60以下判断不合格 不包含60
for item in scores_keys:
    if scores[item] < 60:
        unqualified.add(item)

print(f"不合格人员{unqualified}")

# 将学生姓名提取为集合，并演示集合去重。
scores_v2 = {"Alice": 88, "Alice": 89, "Bob": 72, "Cindy": 95, "David": 59, "Eva": 88}
names_set = set(scores_v2.keys())
print(names_set)


# 要求：把统计逻辑封装为函数，函数接收字典并返回结果；不要只把所有代码堆在顶层。
def count_fn(data: dict[str, int]) -> None:
    keys = data.keys()
    # 统计优秀
    excellence = set()
    # 统计及格人数和不及格人数。
    unqualified = set()
    for name in keys:
        if data[name] > 80:
            excellence.add(name)
        elif data[name] < 60:
            unqualified.add(name)

    print(f"优秀人员{excellence} 不及格{unqualified}")


count_fn(scores)


# L3：项目练习——命令行通讯录管理程序（建议 50～60 分钟）

# 使用 dict 管理联系人，联系人姓名作为 key，联系人信息作为 value。每位联系人至少包含 phone 和 city 两个字段。
# 查询联系人：按姓名查询，存在时展示完整信息，不存在时提示。
# 删除联系人：删除前确认目标存在；不存在时给出提示。
# 展示全部联系人：没有联系人时显示空通讯录提示。
# 退出程序：使用 while 循环持续显示菜单，用户选择退出后结束。
# 建议的数据结构：

# contacts = {
#     "Berlin": {
#         "phone": "13800000000",
#         "city": "Shanghai"
#     }
# }
# 这只是结构示例，手机号请使用字符串，避免把它当作数值计算。
contacts: dict[str, dict[str, str]] = {}


def add_contact(book: dict[str, dict[str, str]]) -> None:
    name = input("请输入姓名: ").strip()
    if not name:
        print("姓名不能为空，添加失败。")
        return
    if name in book:
        print(f"联系人“{name}”已存在，如需更新请选择修改功能。")
        return

    phone = input("请输入手机号: ").strip()
    city = input("请输入城市: ").strip()

    book[name] = {
        "phone": phone,
        "city": city,
    }
    print(f"已添加联系人：{name}")


def find_contact(book: dict[str, dict[str, str]]) -> None:
    name = input("请输入要查询的姓名: ").strip()
    info = book.get(name)
    if info is None:
        print(f"未找到联系人“{name}”。")
        return

    print(f"姓名: {name} | 手机号: {info['phone']} | 城市: {info['city']}")


def edit_contact(book: dict[str, dict[str, str]]) -> None:
    name = input("请输入要修改的姓名: ").strip()
    info = book.get(name)
    if info is None:
        print(f"未找到联系人“{name}”，无法修改。")
        return

    # 直接按回车表示保留原值，避免误清空或覆盖其他字段
    new_phone = input(f"新手机号（当前: {info['phone']}，直接回车保留）: ").strip()
    new_city = input(f"新城市（当前: {info['city']}，直接回车保留）: ").strip()

    if new_phone:
        info["phone"] = new_phone
    if new_city:
        info["city"] = new_city

    print(f"已更新联系人“{name}”的信息。")


def delete_contact(book: dict[str, dict[str, str]]) -> None:
    name = input("请输入要删除的姓名: ").strip()
    if name not in book:
        print(f"未找到联系人“{name}”，无需删除。")
        return

    confirm = input(f"确认删除“{name}”吗？(y/n): ").strip().lower()
    if confirm == "y":
        del book[name]
        print(f"已删除联系人“{name}”。")
    else:
        print("已取消删除。")


def list_contacts(book: dict[str, dict[str, str]]) -> None:
    if not book:
        print("当前通讯录为空。")
        return

    print("\n--- 全部联系人 ---")
    for name, info in book.items():
        print(f"姓名: {name} | 手机号: {info['phone']} | 城市: {info['city']}")
    print("------------------")


def show_menu() -> None:
    print("\n=== 命令行通讯录 ===")
    print("1. 新增联系人")
    print("2. 查询联系人")
    print("3. 修改联系人")
    print("4. 删除联系人")
    print("5. 展示全部联系人")
    print("0. 退出")


def main() -> None:
    while True:
        show_menu()
        choice = input("请选择操作 (0-5): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            find_contact(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            list_contacts(contacts)
        elif choice == "0":
            print("已退出通讯录，再见！")
            break
        else:
            print("无效选项，请输入 0 到 5 之间的数字。")


if __name__ == "__main__":
    main()
