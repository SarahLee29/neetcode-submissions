# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        cur = head 
    
        while cur is not None:
            if cur.val > 1000:
                return True 
            cur.val = 1001
            cur = cur.next
        return False


        