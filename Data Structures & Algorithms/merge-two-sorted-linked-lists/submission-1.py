# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
       
        nodes = None
        head = None

        if not list1:
            return list2
        if not list2:
            return list1 
            
        while list1 and list2:

            curr_node = None

            if list1.val >= list2.val:
                curr_node = list2
                list2 = list2.next
            else:
                curr_node = list1
                list1 = list1.next
            
            if curr_node:
                if nodes is None:
                    nodes = curr_node
                    head = curr_node
                else:
                    nodes.next = curr_node
                    nodes = curr_node
                
        nodes.next = list1 or list2

        # while list1 or list2:

        #     curr_node = None

        #     if list1 and list2:
        #         if list1.val >= list2.val:
        #             curr_node = list2
        #             list2 = list2.next
        #         else:
        #             curr_node = list1
        #             list1 = list1.next


        #     elif list1 and not list2:
        #         curr_node = list1
        #         list1 = list1.next
        #     else:
        #         curr_node = list2
        #         list2 = list2.next
            
        #     if curr_node:
        #         if nodes is None:
        #             nodes = curr_node
        #             head = curr_node
        #         else:
        #             nodes.next = curr_node
        #             nodes = curr_node

        return head