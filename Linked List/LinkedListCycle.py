# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        temp=head
        loop=head
        while loop and loop.next:
            temp=temp.next
            loop=loop.next.next
            if temp==loop:
                return True
        return False
        