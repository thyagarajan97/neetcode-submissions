# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_sum = 0
        def dfs(node):
            nonlocal max_sum
            if node is None:
                return 0
            #print(f'node: {node.val}')
            lt = dfs(node.left)
            rt = dfs(node.right)
            max_sum = max(max_sum, lt+rt)
            #1+lt+rt
            return 1+max(lt, rt)
        #end def
        dfs(root)
        return max_sum