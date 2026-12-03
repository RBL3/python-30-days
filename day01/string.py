# 字符串类型是 str


def main():
    # 字符串类型是 str
    a = " Hello, Python! "
    print(type(a))
    print(a)

    print(a[0])  # 输出第一个字符
    print(a[1:5])  # 输出从索引1到索引4的字符
    print(a[5:])  # 输出从索引5开始的字符
    print(a.split(","))  # 输出字符串中的单词列表
    print(list(a))  # 输出字符串中的字符列表
    print(a.upper())  # 输出字符串中的大写字母
    print(a.lower())  # 输出字符串中的小写字母
    print(a.title())  # 输出字符串中的首字母大写
    print(a.strip(" Hello"))  # 输出字符串中的首尾空格 -> ", Python!"
    print(a.replace("Hello", "Hi"))  # 输出字符串中的首尾空格 -> " Hi, Python"
    print("".join([a, " day01"]))  # 输出字符串中的空格 -> "HelloPythonPython"
    print(a.removeprefix(" Hello"))  # 删除前缀


if __name__ == "__main__":
    main()
