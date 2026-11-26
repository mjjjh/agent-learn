# # 描述符类
# class MyDescriptor:
#     def __get__(self, instance, owner):
#         print("__get__ called")
#         pass

#     # def __set__(self, instance, value):
#     #     print("__set__ called")
#     #     pass

#     # def __delete__(self, instance):
#     #     print("__delete__ called")
#     #     pass


# class MyClass:
#     my_attr1 = MyDescriptor()  # 描述符、属性描述符、数据描述符
#     my_attr2 = MyDescriptor()  # 描述符、属性描述符、数据描述符


# ins = MyClass()
# # ins.my_attr1  # MyDescriptor.__get__(MyClass.my_attr, ins, MyClass)
# ins.my_attr1 = 10  # MyDescriptor.__set__(MyClass.my_attr, ins, 10)
# print(ins.my_attr1)
# del ins.my_attr1  # MyDescriptor.__delete__(MyClass.my_attr, ins)


# MyClass.my_attr2  # MyDescriptor.__get__(MyClass.my_attr, None, MyClass)
# MyClass.my_attr2 = 20  # 直接覆盖 my_attr2，my_attr2 不再是描述符了
# # del MyClass.my_attr2  # 直接删除 my_attr2 属性，my_attr2 不再存在

################  111111111111111111111111111111111111111111111
# class RadiusDescriptor:
#     def __get__(self, instance, owner):
#         return instance._radius

#     def __set__(self, instance, value):
#         if not isinstance(value, (int, float)):
#             raise TypeError("Radius must be a number")
#         if value < 0:
#             raise ValueError("Radius must be non-negative")
#         instance._radius = value

#     def __delete__(self, instance):
#         raise AttributeError("Radius cannot be deleted")


# class Circle:
#     radius = RadiusDescriptor()

#     def __init__(self, radius):
#         self.radius = radius


# one_circle = Circle(5)
# print(one_circle.radius)
# del one_circle.radius


####    22222222222222222222222222222222222222222222222222222
# class MyProperty:
#     def __init__(self, get_func=None, set_func=None, del_func=None):
#         self.get_func = get_func
#         self.set_func = set_func
#         self.del_func = del_func

#     def __set_name__(self, owner, name):
#         self.variable_name = name

#     def __get__(self, instance, owner):
#         if self.get_func is None:
#             raise AttributeError(f"{self.variable_name} cannot be deleted")
#         return self.get_func(instance)

#     def __set__(self, instance, value):
#         if self.set_func is None:
#             raise AttributeError(f"{self.variable_name} cannot be set")
#         self.set_func(instance, value)

#     def __delete__(self, instance):
#         if self.del_func is None:
#             raise AttributeError(f"{self.variable_name} cannot be deleted")
#         self.del_func(instance)


# def get_func(self):
#     return self._radius


# def set_func(self, value):
#     if not isinstance(value, (int, float)):
#         raise TypeError("Radius must be a number")
#     if value < 0:
#         raise ValueError("Radius must be non-negative")
#     self._radius = value


# class Circle:
#     radius = MyProperty(get_func, set_func)

#     def __init__(self, radius):
#         self.radius = radius


# one_circle = Circle(5)
# print(one_circle.radius)
# # del one_circle.radius


############# 333333333333333333333333333333
class MyProperty:

    def __init__(self, get_func=None, set_func=None, del_func=None):
        self.get_func = get_func
        self.set_func = set_func
        self.del_func = del_func

    def __set_name__(self, owner, name):
        self.variable_name = name

    def __get__(self, instance, owner):
        if self.get_func is None:
            raise AttributeError(f"{self.variable_name} cannot be deleted")
        return self.get_func(instance)

    def __set__(self, instance, value):
        if self.set_func is None:
            raise AttributeError(f"{self.variable_name} cannot be set")
        self.set_func(instance, value)

    def __delete__(self, instance):
        if self.del_func is None:
            raise AttributeError(f"{self.variable_name} cannot be deleted")
        self.del_func(instance)

    def setter(self, setter_func):
        self.set_func = setter_func
        return self

    def deleter(self, deleter_func):
        self.del_func = deleter_func
        return self


class Circle:

    @MyProperty
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Radius must be a number")
        if value < 0:
            raise ValueError("Radius must be non-negative")
        self._radius = value

    @MyProperty
    def area(self):
        return 3.14 * self._radius**2

    def __init__(self, radius):
        self.radius = radius


# one_circle = Circle(5)
# print(one_circle.radius)
# # del one_circle.radius
# print(one_circle.area)

# one_circle.radius = 10
# print(one_circle.area)


# MyProperty ---> property


"""
作业

"""
# 1

# class ImmutablePoint:
#     def __init__(self, x, y):
#         self._x = x
#         self._y = y

#     @property
#     def x(self):
#         return self._x

#     @property
#     def y(self):
#         return self._y


# p = ImmutablePoint(3, 4)
# print(p.x)  # 3
# print(p.y)  # 4

# p.x = 10  # AttributeError! 不能修改只读属性


# 2


# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius

#     @property
#     def celsius(self):
#         return self._celsius

#     @celsius.setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise ValueError("Temperature must be above absolute zero")
#         self._celsius = value

#     @property
#     def fahrenheit(self):
#         return self._celsius * 9 / 5 + 32

#     @property
#     def kelvin(self):
#         return self._celsius + 273.15


# t = Temperature(25)
# print(t.celsius)  # 25
# print(t.fahrenheit)  # 77.0（只读属性，自动计算）
# print(t.kelvin)  # 298.15（只读属性，自动计算）

# # t.celsius = -300    # ValueError! 温度不能低于绝对零度


# 3


# class AccessCounter:
#     _access_count = 0
#     _modify_count = 0

#     # 你的代码
#     def __init__(self, initial_value=10):
#         self.value = initial_value

#     def __get__(self, instance, owner):
#         if instance is None:
#             return self
#         AccessCounter._access_count += 1
#         return self.value

#     def __set__(self, instance, value):
#         AccessCounter._modify_count += 1
#         self.value = value

#     @classmethod
#     def get_access_count(cls):
#         return cls._access_count

#     @classmethod
#     def get_modify_count(cls):
#         return cls._modify_count


# class MyClass:
#     value = AccessCounter(10)  # 初始值为 10


# obj = MyClass()
# print(obj.value)  # 10
# print(obj.value)  # 10
# obj.value = 20
# print(obj.value)  # 20

# # 查看访问和修改次数
# print(AccessCounter.get_access_count())  # 3（被访问了 3 次）
# print(AccessCounter.get_modify_count())  # 1（被修改了 1 次）


# 42


class Descriptor:
    def __get__(self, instance, owner):
        print(f"__get__ called, instance={instance}, owner={owner}")
        return 42

    # def __set__(self, instance, value):
    #     print(f"__set__ called, instance={instance}, value={value}")


class A:
    x = Descriptor()


a = A()
print(a.x)  # get called
a.x = 100
print(a.x, a.__dict__)
a.__dict__["x"] = "instance"
print(a.x)
print(a.__dict__)
