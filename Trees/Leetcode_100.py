class Solution:
    
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        elif p is None or q is None:
            return False
        elif p.val != q.val:
            return False
        
        left_check = self.isSameTree(p.left,q.left)
        right_check = self.isSameTree(p.right,q.right)
        return left_check and right_check