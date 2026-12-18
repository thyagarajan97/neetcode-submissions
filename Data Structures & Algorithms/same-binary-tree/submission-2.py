# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #Using Recursion
        def dfs(left_node, right_node):
            if left_node is None and right_node is None:
                return True
            if left_node is None or right_node is None:
                return False
            if left_node.val != right_node.val:
                return False
            return dfs(left_node.left, right_node.left) and dfs(left_node.right, right_node.right)
        #end def
        return dfs(p, q)