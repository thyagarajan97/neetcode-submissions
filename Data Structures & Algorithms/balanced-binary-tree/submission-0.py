# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True
        def traversal(root):
            nonlocal balanced
            if root is None:
                return 0
            lh = traversal(root.left)
            rh = traversal(root.right)
            if abs(lh - rh) > 1:
                balanced = False
            return 1 + max(lh, rh)
        #end def
        traversal(root)
        return balanced