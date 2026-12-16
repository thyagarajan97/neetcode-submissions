# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def dfs(node):
            if node is None:
                #print(f'No leaf nodes')
                return None
            #print(f'DFS({node.val})')
            if node.val == p.val or node.val == q.val:
                #print('Found P or q')
                return node
            # else:
            #     #print('Did not find p or q')
            #print(f'Calling left for {node.val}')
            left_val = dfs(node.left)
            #print(f'Calling right for {node.val}')
            right_val = dfs(node.right)
            if left_val and right_val:
                #print(f'Found-result: {node.val}')
                return node
            if (left_val):
                #print(f'Left-val is not none: {left_val}')
                return left_val
            if right_val:
                #print(f'Right-val is not none: {right_val}')
                return right_val
            #print(f'End of func: dfs({node.val})')
        return dfs(root)