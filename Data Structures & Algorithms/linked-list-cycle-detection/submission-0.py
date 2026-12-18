# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head:
            return False

        mem = {}

        while head:
            if id(head) in mem:
                return True
            mem[id(head)] = head

            head = head.next
        
        return False
        