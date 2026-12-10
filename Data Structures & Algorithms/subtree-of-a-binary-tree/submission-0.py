# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def traverse(root) -> str:
            #Pre-order traversal
            if root is None:
                return "None"
            ret_str = f'{root.val} -> {traverse(root.left)} -> {traverse(root.right)}'
            return ret_str
        #end def
        root_tree = traverse(root)
        print(root_tree)

        subRoot_tree = traverse(subRoot)
        print(subRoot_tree)
        return subRoot_tree in root_tree