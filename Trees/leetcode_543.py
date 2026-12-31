class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maximum = 0
        def maxdepth(root):
            if root is None:
                return 0
            left = maxdepth(root.left)
            right = maxdepth(root.right)
            if self.maximum < left + right:
                self.maximum = left + right
            return 1+max(left,right)
        maxdepth(root)
        return self.maximum

# Remember that self.maximum means the variable is non local, meaning it can be accesses everywhere, By keeping only maximum, it throws an error
'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6
     \  \
      6  9
       \  \
        7  8
       /
      5
'''