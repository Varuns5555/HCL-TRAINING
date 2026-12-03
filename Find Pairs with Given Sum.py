
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def find_pairs(head, target):

    if head is None:
        return

    left = head
    right = head

    # Move right to the last node
    while right.next:
        right = right.next

    while left != right and left.prev != right:

        total = left.data + right.data

        if total == target:
            print(left.data, right.data)

            left = left.next
            right = right.prev

        elif total < target:
            left = left.next

        else:
            right = right.prev


# Create doubly linked list
head = Node(1)

temp = head

for value in [2, 4, 5, 6, 8]:
    new_node = Node(value)
    temp.next = new_node
    new_node.prev = temp
    temp = new_node

target = 10

print("Pairs:")
find_pairs(head, target)

