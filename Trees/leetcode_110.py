class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.balance = 0
        self.flag = 0
        def balance(root):
            if self.flag == 0:
                if root is None:
                    return 0
                left = balance(root.left)
                right = balance(root.right)
                self.balance = left - right
                if self.balance< -1 or self.balance > 1:
                    self.flag = 1
                return 1 + max(left,right)
            else:
                return 5
        k = balance(root)
        if self.flag == 1:
            return False
        else:
            return True