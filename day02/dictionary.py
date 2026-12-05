## 字典
### 字典的定义

dict_1 = {"name": "berlin", "age": 18, "gender": "male"}
print(dict_1)
print(type(dict_1))  # <class 'dict'>

dict_2 = {"name": "berlin", "age": 18, "gender": "male"}

print(dict_1 == dict_2)  # True


## values
print(
    dict_2.values(), type(dict_2.values())
)  # -> dict_values(['berlin', 18, 'male']) <class 'dict_values'>

dict_2.pop("name")

print(dict_2)
