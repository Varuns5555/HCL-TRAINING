
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def merge(list1, list2):
    dummy = Node(0)
    current = dummy

    while list1 and list2:

        if list1.data < list2.data:
            current.next = list1
            list1 = list1.next

        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    if list1:
        current.next = list1

    if list2:
        current.next = list2

    return dummy.next


def display(head):
    while head:
        print(head.data, end=" ")
        head = head.next
    print()


# First linked list
a = Node(1)
a.next = Node(3)
a.next.next = Node(5)

# Second linked list
b = Node(2)
b.next = Node(4)
b.next.next = Node(6)

result = merge(a, b)

display(result)
