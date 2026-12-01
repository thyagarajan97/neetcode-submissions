# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #Can use dfs/bfs for this
        #depth first search dfs -> stack
        #breadth first search bfs -> queue
        if not root:
            return 0
        from collections import deque
        temp_queue = deque([root])
        level = 0
        while temp_queue:
            # Number of nodes at the current level
            level_size = len(temp_queue)
            
            for _ in range(level_size):
                node = temp_queue.popleft()
                if node.left:
                    temp_queue.append(node.left)
                if node.right:
                    temp_queue.append(node.right)
                    
            # Increment depth after finishing a complete level
            level += 1
        #end while
        return level