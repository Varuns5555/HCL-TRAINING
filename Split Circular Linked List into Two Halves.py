
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def split(head):
    if head is None:
        return None, None

    if head.next == head:
        return head, None

    slow = head
    fast = head

    while fast.next != head and fast.next.next != head:
        slow = slow.next
        fast = fast.next.next

    if fast.next.next == head:
        fast = fast.next

    head2 = slow.next

    slow.next = head
    fast.next = head2

    return head, head2


def display(head):
    if head is None:
        return

    temp = head

    while True:
        print(temp.data, end=" ")
        temp = temp.next

        if temp == head:
            break

    print()


# Create circular linked list
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
head.next.next.next.next = Node(50)
head.next.next.next.next.next = head

first, second = split(head)

print("First Half:")
display(first)

print("Second Half:")
display(second)
