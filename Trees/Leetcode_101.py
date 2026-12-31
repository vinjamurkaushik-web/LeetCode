class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        def mirror(left_sub,right_sub):
            if left_sub is None and right_sub is None:
                return True
            elif left_sub is None or right_sub is None:
                return False
            elif left_sub.val != right_sub.val:
                return False
            double = mirror(left_sub.left, right_sub.right)
            crisscross = mirror(left_sub.right,right_sub.left)

            return double and crisscross

        return mirror(root.left,root.right)


'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6

'''