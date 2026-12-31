class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is not None:
            temp = root.right
            root.right = root.left
            root.left = temp
        else:
            return None
        
        left = self.invertTree(root.left)
        right = self.invertTree(root.right)

        return root


'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6

'''