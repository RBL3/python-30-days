## set 集合

### 创建set
# a = set("aabbccdd")
# print(a)

# arr = [True, 2, 3]
# b = set(arr)
# print(b)
# print(type(b), type({"a", "b"}))


## 推导与表达式
# 取出 0~9 中的偶数并平方
print(range(10))
squares_even = [x * x for x in range(10) if x % 2 == 0]
# 结果: [0, 4, 16, 36, 64]
arr = [x for x in range(10)]
print(arr)


words = ["apple", "banana", "cherry"]
lengths = {w: len(w) for w in words}
# 结果: {'apple': 5, 'banana': 6, 'cherry': 6}

nums = [1, 2, 2, 3, 4, 4]
unique_double = {n * 2 for n in nums}
# 结果: {2, 4, 6, 8}

### 比较 list、dict、set 与 tuple、str、int 的可变性
### list dict set -> 可变
### str int tuple -> 不可变
