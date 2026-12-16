# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root, left_val, right_val):
            #Try for every-combination
            if root is None:
                return True
            #print(f'dfs: {root.val}')
            if (left_val>=root.val) or (right_val <= root.val):
                return False
            lt = dfs(root.left, left_val, root.val)
            rt = dfs(root.right, root.val, right_val)
            #print(lt)
            #print(rt)
            return lt and rt
        #end def
        return dfs(root, float("-inf"), float("inf"))