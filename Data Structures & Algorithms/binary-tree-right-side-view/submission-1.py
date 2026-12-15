# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        #BFS
        l1 = deque()
        l1.append(root)
        result_set = []
        while l1:
            elems_list_len = len(l1)
            for elem in range(elems_list_len):
                elem_node = l1.popleft()
                if elem == elems_list_len - 1:
                    result_set.append(elem_node.val)
                #end if
                if elem_node.left:
                    l1.append(elem_node.left)
                if elem_node.right:
                    l1.append(elem_node.right)
                #end if
            #end for
        #end while
        return result_set
