# LEGB
# x = 1


# def func_a():
#     x = 2

#     def func_b():
#         print(x)  # ?

#     func_b()
#     print(x)  # ?


# func_a()
# print(x)  # ?


# count = 0


# def outer():
#     count = 10

#     def inner():
#         global count
#         count += 1
#         print(count)  # ?

#     inner()
#     print(count)  # ?


# outer()
# print(count)  # ?


# call_count = 0


# def process_data(data):
#     result = sum(data)
#     # 处理完成后递增计数器
#     global call_count
#     call_count += 1
#     return result


# print(process_data([1, 2, 3]))
# print(process_data([4, 5, 6]))
# print(f"总共调用了 {call_count} 次")

# n = 10


# def make_multiplier(n):
#     def multiplier(x):
#         return x * n

#     return multiplier


# double = make_multiplier(2)
# print(double(3))  # 6
# print(double(4))  # 8


def create_account(init_balance):
    def deposit(amount):
        nonlocal init_balance
        init_balance += amount
        return f"存款成功，当前余额为 {init_balance}"

    def withdraw(amount):
        nonlocal init_balance
        if amount > init_balance:
            return "余额不足"
        else:
            init_balance -= amount
            return f"取款成功，当前余额为 {init_balance}"

    return deposit, withdraw


deposit, withdraw = create_account(100)
print(deposit(50))  # 150
print(withdraw(30))  # 120
print(withdraw(200))  # 余额不足


deposit, withdraw = create_account(120)
print(deposit(50))  # 150
print(withdraw(30))  # 120
print(withdraw(200))  # 余额不足
