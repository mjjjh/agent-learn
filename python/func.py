def flatten(data):
    result = []
    for item in data:
        if type(item) is list:
            result += flatten(item)
        else:
            result.append(item)
    return result


nested1 = [1, [2, 3], [[4], 5]]
print(flatten(nested1))  # [1, 2, 3, 4, 5]

nested2 = [[[1]], 2, [3, [4, [5]]]]
print(flatten(nested2))  # [1, 2, 3, 4, 5]

print(flatten([]))  # []
print(flatten([1, 2, 3]))  # [1, 2, 3]


# def to_linked_list(param):
#     if len(param) == 0:
#         return None
#     if len(param) == 1:
#         return {"value": param[0], "next": None}
#     linked_list = {}
#     linked_list["value"] = param[0]
#     linked_list["next"] = to_linked_list(param[1:])
#     return linked_list


# linked1 = to_linked_list((1, 2, 3))
# print(linked1)
# # {'value': 1, 'next': {'value': 2, 'next': {'value': 3, 'next': None}}}

# linked2 = to_linked_list([10, 20])
# print(linked2)
# # {'value': 10, 'next': {'value': 20, 'next': None}}

# print(to_linked_list([]))  # None


def merge_dicts(*dict_args):
    result = {}
    for d in dict_args:
        result |= d
        # result.update(d)
    return result


d1 = {"a": 1, "b": [1, 2]}
d2 = {"b": [3], "c": "hello"}
d3 = {"a": 10, "d": True}

print(d1 | d2)

# merged = merge_dicts(d1, d2, d3)
# print(merged)
# # {'a': 10, 'b': [3], 'c': 'hello', 'd': True}

# print(merge_dicts(d1))
# # {'a': 1, 'b': [1, 2]}


# print(merge_dicts())
# {}
# def f(x, lst=[]):
#     lst.append(x)
#     print(lst)
#     return lst


# f(1)  # [1]
# f(2)  # [1, 2]  同一个列表对象被反复使用

print(not [])
