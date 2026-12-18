# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #Using BFS
        queue = deque()
        queue.append(tuple([p, q]))
        while queue:
            left, right = queue.popleft()
            if left is None and right is None:
                #print('Because left and right is None')
                continue
            if left is None or right is None:
                #print('Because left or right is None')
                return False
            if left.val != right.val:
                #print('Because vals are not equal')
                return False
            queue.append(tuple([left.left, right.left]))
            queue.append(tuple([left.right, right.right]))
        #end while
        return True