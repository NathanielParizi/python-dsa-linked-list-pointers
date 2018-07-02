class Node:
    """Represent a singly linked chain and reverse it by rewiring next pointers."""
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def reverse(head):
    previous = None
    while head is not None:
        following = head.next
        head.next = previous
        previous, head = head, following
    return previous
