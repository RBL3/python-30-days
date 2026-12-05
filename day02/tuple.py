## 元组

### 元组的定义
tuple_arr_one = (1,)  # -> 单元素元组 必须添加逗号
tuple_arr = (1, 2, 3, 4, 5)
print(tuple_arr_one)
print(type(tuple_arr))  # <class 'tuple'>

### 元组的遍历
for i in tuple_arr:
    print(i)

### 访问元组的元素
print(tuple_arr[0])
print(tuple_arr[0:2])

### 元组的修改 -> 不能修改元组中的元素 但是可以修改元组中的元素的引用
arr = [1, 2, 3]
tuple_to_arr = (arr[0], 4, 5)
print(tuple_to_arr)
arr.pop(0)
print(tuple_to_arr)
print(arr)

### 删除元组中的元素
# del tuple_to_arr
# print(tuple_to_arr)
