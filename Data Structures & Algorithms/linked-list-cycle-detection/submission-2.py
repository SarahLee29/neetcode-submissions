# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        visited = set()
        cur = head 
    
        while cur is not None:
            if cur in visited:
                return True 
            visited.add(cur)
            cur = cur.next
        return False


        