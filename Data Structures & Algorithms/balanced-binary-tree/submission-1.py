# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        return self.traversal(root)[0]
        
           

    def traversal(self, n):      
        if not n:
            return [True, 0]
    
        left = self.traversal(n.left)        
        right = self.traversal(n.right)
        isBalanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1
        height = 1 + max(left[1], right[1])
        return [isBalanced, height]
            
    

