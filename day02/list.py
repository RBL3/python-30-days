# 列表和元组

list1 = [1, 2, 3, 4, 5]

# 列表元素可以是整数或字符串（Python 3.10+）
list2: list[int | str] = [1, 2, 3, 4, 5, "hello"]
print(list2)

### 使用下标访问元素
print(list2[0])
print(list2[0:2])

### append 方法 -> 向列表末尾添加一个元素
arr = []
arr.append(1)
arr.append(2)
arr.append(3)
print(arr)

### del 方法 -> 删除指定下标的元素
del arr[0]
print(arr)

### len 方法 -> 返回列表的长度
print(len(arr))

### 运算符对列表进行操作 -> 合并两个列表
plus_arr = [4, 5]
print(plus_arr + [6, 7])

plus_arr2 = [1, 2] * 2  # -> [1, 2, 1, 2]
print(plus_arr2)

### in 运算符 -> 判断元素是否在列表中
print(1 in plus_arr)  # False

### for 循环 -> 遍历列表中的每个元素
for i in plus_arr:
    print(i)

### 比较元素 -> 判断元素是否相等
print(plus_arr == plus_arr2)  # True
print(plus_arr is plus_arr2)  # False  # 列表是可变对象 指向的不是一个对象

### max and min 函数 -> 返回列表中的最大值和最小值
print(max(plus_arr))  # 5
print(min(plus_arr))  # 4

### list将元组转换为列表
print(list((1, 2, 3)))  # [1, 2, 3]


### count 方法 -> 返回元素在列表中出现的次数
count_arr = [1, 2, 2]
print(count_arr.count(2))  # 2

### extend 方法 -> 向列表末尾添加多个元素
count_arr.extend([4, 5])
print(count_arr)

### index 方法 -> 返回元素在列表中的索引
print(count_arr.index(4))  # 3

### insert 方法 -> 在指定位置插入一个元素
count_arr.insert(2, 6)
print(count_arr)

### remove 方法 -> 删除第一个匹配的元素
count_arr.remove(6)
print(count_arr)

### reverse 方法 -> 反转列表
count_arr.reverse()
print(count_arr)

### sort 方法 -> 对列表进行排序 sort会修改原数组
count_arr.sort(reverse=True)  # -> sort的参数 reverse=True 降序排序
str_arr = ["ab", "a", "abc"]
str_arr.sort(key=len)  # -> sort的参数 key=len 按元素长度排序 升序排序
print(str_arr)
