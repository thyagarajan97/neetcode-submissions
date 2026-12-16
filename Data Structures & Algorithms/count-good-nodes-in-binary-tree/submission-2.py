# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, curr_max):
            if node is None:
                return 0
            ret_val = 0
            if node.val >= curr_max:
                ret_val = 1
            else:
                ret_val = 0
            #end if
            max_val = max(curr_max, node.val)
            #print(f'node.val: {node.val} ret_val: {ret_val}, curr_max: {max_val}')
            #left traversal
            lt = dfs(node.left, max_val)
            rt = dfs(node.right, max_val)
            return ret_val + lt + rt
        #end def
        return dfs(root, -float('inf'))
#end class
