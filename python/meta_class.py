# class Singleton(type):
#     singletonMap = {}

#     def __call__(self, *args, **kwargs):
#         if self not in self.singletonMap:
#             self.singletonMap[self] = super().__call__(*args, **kwargs)
#         print(self.singletonMap)
#         return self.singletonMap[self]


# class Part(metaclass=Singleton):

#     def __init__(self, name):
#         self.name = name


# class Part2(metaclass=Singleton):

#     def __init__(self, name):
#         self.name = name


# a = Part("Part")
# b = Part("11")
# c = Part2("Part2")
# d = Part2("Part2")


# print(id(a) == id(b))


class Track(type):
    rootClass = None
    trancks = {}

    def __new__(cls, name, bases, namespace):

        cls.trancks[name] = super().__new__(cls, name, bases, namespace)
        return cls.trancks[name]


class Log(type):

    def logger(func):
        def wrapper(*args, **kwargs):
            print(f"[Log] call {func.__name__}")
            return func(*args, **kwargs)

        return wrapper

    def __new__(cls, name, bases, namespace):
        for key, value in namespace.items():
            if not key.startswith("_") and callable(value):
                namespace[key] = cls.logger(value)
        return super().__new__(cls, name, bases, namespace)


class MergeMetaClass(Log, Track):
    pass


class Plugin(metaclass=(MergeMetaClass)):
    def add(self, a, b):
        return a + b

    pass


class TextPlugin(Plugin):
    pass


class ImagePlugin(Plugin):
    pass


a = Plugin()
a.add(1, 2)

print(Track.trancks)
