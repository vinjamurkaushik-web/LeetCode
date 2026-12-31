'''class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        if root.left is None and root.right is None:
            return True
        elif root.val > root.left.val and root.val < root.right.val:
            self.left_check = root.left.val
            self.right_check = root.right.val
        elif root.val < root.left.val or root.val > root.right.val:
            return False
        elif root.val> root.left.val and root.right is None:
            self.left_check = root.left.val
        elif root.val< root.right.val and root.left is None:
            self.right_check = root.right.val
        else:
            return False
        def BST(left,right):
            if left is None and right is None:
                return True
            elif left.val < self.left_check and right.val > self.right_check:
                self.left_check = left.val
                self.right_check = right.val
            elif left is None and right is not None:
                if right.val > self.right_check:
                    self.right_check = right.val
                else:
                    return False
            elif left is not None and right is None:
                if left.val < self.left_check:
                    self.left_check = left.val
                else:
                    return False
            else:
                return False

            leftie = BST(left.left,right.right)
            rightie = BST(left.right,right.left)

            return leftie and rightie
        return BST(root.left.left,root.right.right)
'''

'''
        10
       /  \
      5    15
     / \   / \
    3   7 12  20
'''

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        self.left_check = float('-inf')
        self.right_check = float('inf')
        self.star1 = root.val
        self.star2 = root.val
        def BST(left,right):
            if left is None and right is None:
                return True
            elif left is None:
                self.right_check = right.val
                leftie = BST(left,right.right)
                rightie = BST(left,right.left)
            elif right is None:
                self.left_check = left.val
                leftie = BST(left.left,right)
                rightie = BST(left.right,right)
            elif left is not None and right is not None:
                if left.val < self.star1 and right.val > self.star2:
                    self.star1 = left.val
                    self.star2 = right.val

                else:
                    return False
            
            leftie = BST(left.left,right.right)
            rightie = BST(left.right,right.left)
            return leftie and rightie


        return BST(root.left,root.right)
