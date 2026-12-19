# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = root.val
        def dfs(node):
            nonlocal max_sum
            if node is None:
                return 0
            #print(f'node: {node.val}, max_sum: {max_sum}')
            lt = max(0, dfs(node.left))
            rt = max(0, dfs(node.right))
            #print(f'lt: {lt}, rt: {rt}')
            #1+lt+rt
            max_sum = max(max_sum, node.val+lt+rt)
            return node.val + max(lt, rt)
        #end def
        dfs(root)
        return max_sum