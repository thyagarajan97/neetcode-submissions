# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #Using BFS
        if not root:
            return root
        temp_queue = deque([root])
        while temp_queue:
            queue_len = len(temp_queue)
            for _ in range(queue_len):
                node = temp_queue.popleft()
                #Swapping the 2 nodes
                node.left, node.right = node.right, node.left
                if node.left:
                    temp_queue.append(node.left)
                if node.right:
                    temp_queue.append(node.right)
                #end if
            #end for
        #end while
        return root