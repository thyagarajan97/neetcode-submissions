# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #A in-order traversal makes the array return in sorted order left -> root -> right
        cur_count = 1
        ret_val = None
        def dfs(node):
            nonlocal cur_count
            nonlocal ret_val
            if node is None:
                return 0
            lt = dfs(node.left)
            if cur_count == k:
                ret_val = node.val
            #end if
            cur_count+=1 #In-order
            if cur_count == k:
                ret_val = node.val
            #end if
            rt = dfs(node.right)
            if cur_count == k:
                ret_val = node.val
            #end if
            return lt + rt
        #end dfs
        dfs(root)
        return ret_val