## 任务五：条件判断和输入（约 20 分钟）
# 学习 input()、if/elif/else，以及输入值的类型转换。
# 注意：input() 返回字符串，需要时再转换为 int 或 float。


def main():
    # 输入一个整数
    a = int(input("请输入一个整数："))
    print(a)
    print(type(a))  # 输出 int


if __name__ == "__main__":
    main()
