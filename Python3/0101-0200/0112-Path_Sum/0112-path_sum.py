# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:

        if root == None:
            return False
        if root.left == None and root.right == None and root.val == targetSum:
            return True

        c_val = root.val

        left = self.hasPathSum(root.left,targetSum-c_val)
        right = self.hasPathSum(root.right,targetSum-c_val)

        if left == True or right == True:
            return True
        else:
            return False