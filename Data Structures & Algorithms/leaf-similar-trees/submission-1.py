# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        l1 = list()
        l2 = list()

        lh = [root1]
        while lh:
            node = lh.pop()
            if node.left:
                lh.append(node.left)
            if node.right:
                lh.append(node.right)
            if not node.left and not node.right:
                l1.append(node.val)
        
        lr = [root2]
        while lr:
            node = lr.pop()
            if node.left:
                lr.append(node.left)
            if node.right:
                lr.append(node.right)
            if not node.left and not node.right:
                l2.append(node.val)
        
        if len(l1) != len(l2):
            return False

        for l,r in zip(l1, l2):
            if l != r:
                return False

        return True