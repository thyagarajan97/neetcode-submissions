# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def height(root):
            nonlocal res
            if root is None:
                return 0
            lh = height(root.left) #left height
            rh = height(root.right) #right height
            res = max(res, rh+lh)
            #print(max_diameter)
            return 1+max(lh, rh)
        #end def
        height(root)
        return res