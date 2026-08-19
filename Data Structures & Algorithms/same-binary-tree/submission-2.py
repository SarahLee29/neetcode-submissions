# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        elif p is None and q is not None:
            return False
        elif p is not None and q is None:
            return False
        else:            
            l1 = self.traversal(p,[])
            print(l1)
            l2 = self.traversal(q,[])
            print(l2)
            return l1 == l2

    def traversal(self, node: TreeNode, l: List) -> List:
        if node is None:  
            l.append(-101)      
            return l
        l.append(node.val)
        self.traversal(node.left, l)
        self.traversal(node.right, l)
        return l
        

        