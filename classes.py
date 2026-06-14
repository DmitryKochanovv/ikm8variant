
class Node:
    def __init__(self,coefficient: int, degree:int):
        self.coefficient = coefficient
        self.degree = degree
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,coefficient: int, degree: int):
        new_node = Node(coefficient, degree)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def clear(self):
        self.head = None

    def __iter__(self):
        current = self.head
        while current:
            yield current
            current = current.next