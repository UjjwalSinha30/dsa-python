class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def merge_lists(l1, l2):
    dummy = Node(0) # temporary node
    tail = dummy
    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    if l1:
        tail.next = l1 
    else:
        tail.next = l2
    return dummy.next




# delete nth node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
def remove_nth_from_end(head, n):
    dummy = Node(0)
    dummy.next = None
    
    slow = dummy
    fast = dummy
    
    # move fast n steps ahead
    for _ in range(n):
        fast = fast.next
    # move both until fast reaches end
    while fast.next:
        slow = slow.next
        fast = fast.next
    # delete node
    slow.next = slow.next.next

    return dummy.next        