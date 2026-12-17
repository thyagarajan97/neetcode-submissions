"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        result_arr = []
        def dfs(node):
            if node is None:
                return None
            for child in node.children:
                dfs(child)
            result_arr.append(node.val)
        #end def
        dfs(root)
        return result_arr