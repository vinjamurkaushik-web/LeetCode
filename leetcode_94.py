def inorderTraversal(self, root: TreeNode | None) -> list[int]:
    l = []

    def inorder(root):
        if root is None:
            return None

        left = inorder(root.left)

        l.append(root.val)

        right = inorder(root.right)

    inorder(root)
    return l
'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6

'''