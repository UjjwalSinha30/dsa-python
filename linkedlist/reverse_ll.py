class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def reverse_ll(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr 
        curr = next_node
    return prev     
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

new_head = reverse_ll(head)
curr = new_head
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next
print("NULL")