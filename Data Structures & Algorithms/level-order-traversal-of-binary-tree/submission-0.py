# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #BFS -> queue
        from collections import deque
        if not root:
            return []
        if root.left is None and root.right is None:
            val = root.val
            return [[val]]
        ret_list = []
        #Create the queue
        queue = deque([root])
        while queue:
            temp_list = []
            node_count = len(queue)
            for _ in range(node_count):
                node = queue.popleft()
                temp_list.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                #end if
            #end for
            ret_list.append(temp_list)
        #end while
        return ret_list
