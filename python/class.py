# class one:
#     __slots__ = ["__name", "age", "sex"]

#     def __init__(self, name, age, sex):
#         self.__name = name
#         self.age = age
#         self.sex = sex

#     # @property
#     def get_name(self):
#         return self.__name

#     def set_name(self, name):
#         self.__name = name

#     @staticmethod
#     def hello():
#         print("hello world")


# a = one("张三", 18, "男")
# print(a.age)
# print(a.sex)
# # print(a._one__name)
# # print(a.__name)
# # a.oo = 100
# print(a.get_name)
# a.set_name("李四")
# print(a.get_name)
# one.hello()
# a.hello()


# class two(one):
#     def __init__(self, name, age, sex):
#         super().__init__(name, age, sex)
#         self.__name = name

#     def get_name(self):
#         return f"{self.__name}-----------"


# c = two("王五", 18, "男")
# print(c.get_name())


# print(two.__weakref__)


class Base:
    count = 0

    def __init__(self):
        self.count += 1
        Base.count += 1

    @classmethod
    def get_count(cls):
        return cls.count


# a = Base()
# b = Base()
# c = Base()
# print(a.count)
# print(b.count)
# print(c.count)

# print(Base.count)


class Base2:
    pass


class Middle(Base, Base2):
    def __init__(self):
        print(super().__class__)


a = Middle()
print(isinstance(a, Base))
print(isinstance(a, Base2))
# a = Middle()
# b = Middle()


# c = Middle.__base__()
# print(type(c))


class Base(object):
    def __init__(self):
        print("enter Base")
        print("leave Base")


class A(Base):
    def __init__(self):
        print("enter A")
        super().__init__()
        print("leave A")


class B(Base):
    def __init__(self):
        print("enter B")
        super().__init__()
        print("leave B")


class C(A, B):
    def __init__(self):
        print("enter C")
        super().__init__()
        print("leave C")


print(C.__base__.__base__.__base__)

# c = C()
# # MRO: C A B Base
# # super 指向顺序: C A B Base
# """
# enter C
# enter A
# enter B
# enter Base
# leave Base
# leave B
# leave A
# leave C
# """

# print(c.__dict__)


class Animal:
    kingdom = "Animalia"

    def __init__(self, name):
        self.name = name


class Dog(Animal):
    count = 0

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        Dog.count += 1

    def bark(self):
        return f"{self.name} says Woof!"


dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

# print(type(dog1))  # Dog class
# print(type(Dog))  # type
# print(isinstance(dog1, Animal))  # True
# print(isinstance(dog1, (int, Dog)))  # True
# print(issubclass(Dog, object))  # True
# print(dog1.__class__.__name__)  # Dog
# print(Dog.__base__.__name__)  # Animal
# print(hasattr(dog1, "kingdom"))  # True
# print(getattr(dog1, "age"))  # 3
# print(getattr(dog2, "color", "brown"))  # brown
# setattr(dog1, "color", "golden")
# print(dog1.color)  # golden
# print("bark" in dir(dog1))  # True
# print(vars(dog2))  # {'name': 'Max', 'age': 5}
# delattr(dog1, "color")
# print(hasattr(dog1, "color"))  # False
# print(Dog.count)  # 2
