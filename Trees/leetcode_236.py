class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        self.count = 0
        
        self.gapper = 1
        def preordering(root,p,q):
            if root is None:
                return None
            elif root == p or root == q:
                self.count +=1 
            elif self.count == 1:
                self.gapper +=1
            left = preordering(root.left,p,q)
            right = preordering(root.right,p,q)