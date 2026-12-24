# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            # null<-0 prev  head=1 2 3
            # head = 0
            next = head.next # 1 
            head.next = prev 
            prev = head
            head = next

        return prev