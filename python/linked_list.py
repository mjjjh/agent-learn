class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, data=None):
        self.head = None
        self.end = self.head
        self.size = 0
        # 有值时
        if data:
            # 值是可迭代对象
            if (
                isinstance(data, list)
                or isinstance(data, tuple)
                or isinstance(data, set)
            ):
                for item in data:
                    self.append(item)

            # 值不是可迭代对象
            else:
                self.append(data)

    def traverse(self, callback):
        current = self.head
        while current:
            callback(current)
            current = current.next

    def to_list(self):
        result = []
        self.traverse(lambda node: result.append(node.value))
        return result

    def __str__(self):
        return "->".join(map(str, self.to_list()))

    def append(self, value):
        if self.head is None:
            self.head = Node(value)
            self.end = self.head
        else:
            self.end.next = Node(value)
            self.end = self.end.next
        self.size += 1

    def prepend(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert(self, index, value):
        new_node = Node(value)
        if index <= 0:
            self.prepend(value)
            return
        if index >= self.size:
            self.append(value)
            return
        i = 0
        current = self.head
        while i < index - 1:
            current = current.next
            i += 1
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def delete_by_value(self, value):
        if self.head.value == value:
            self.head = self.head.next
            self.size -= 1
            return
        current = self.head
        while current.next:
            if current.next.value == value:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        return False

    def delete_by_index(self, index):
        if index <= 0:
            temp = self.head
            self.head = self.head.next
            self.size -= 1
            return temp
        if index >= self.size:
            return
        i = 0
        current = self.head
        while i < index - 1:
            current = current.next
            i += 1
        temp = current.next
        current.next = current.next.next
        self.size -= 1
        return temp

    def find(self, value):
        current = self.head
        i = 0
        while current:
            if current.value == value:
                return i
            current = current.next
            i += 1
        return None

    def get(self, index):
        if index <= 0:
            return self.head.value
        if index >= self.size:
            return None
        i = 0
        current = self.head
        while i < index:
            current = current.next
            i += 1
        return current.value

    def get_length(self):
        return self.size

    def is_empty(self):
        return self.size == 0


# 1. 测试从列表初始化
ll = LinkedList([1, 2, 3])
print("初始化链表:", ll)  # 1 -> 2 -> 3

# 2. 测试 append
ll.append(4)
print("append(4)后:", ll)  # 1 -> 2 -> 3 -> 4

# 3. 测试 prepend
ll.prepend(0)
print("prepend(0)后:", ll)  # 0 -> 1 -> 2 -> 3 -> 4

# 4. 测试 insert
ll.insert(2, 99)
print("insert(2, 99)后:", ll)  # 0 -> 1 -> 99 -> 2 -> 3 -> 4

# 5. 测试 get
print("get(0):", ll.get(0))  # 0
print("get(3):", ll.get(3))  # 2
print("get(100):", ll.get(100))  # None

# 6. 测试 find
print("find(99):", ll.find(99))  # 2
print("find(100):", ll.find(100))  # -1

# 7. 测试 get_length
print("长度:", ll.get_length())  # 6

# 8. 测试 is_empty
print("是否为空:", ll.is_empty())  # False

# 9. 测试 to_list
print("转列表:", ll.to_list())  # [0, 1, 99, 2, 3, 4]

# 10. 测试 traverse
result = []
ll.traverse(lambda node: result.append(node.value))
print("遍历结果:", result)  # [(0, 0), (1, 1), (2, 99), (3, 2), (4, 3), (5, 4)]

# 11. 测试 delete_by_value
success = ll.delete_by_value(99)
print("delete_by_value(99):", success, ll)  # True, 0 -> 1 -> 2 -> 3 -> 4

# 12. 测试 delete_by_index
deleted = ll.delete_by_index(0)
print("delete_by_index(0):", deleted, ll)  # 0, 1 -> 2 -> 3 -> 4

# 13. 测试空链表
empty = LinkedList((1, 2, 3, 3))
empty.append("李四")
print("空链表:", empty)  # (空字符串)
print("空链表长度:", empty.get_length())  # 0
print("空链表是否为空:", empty.is_empty())  # True
