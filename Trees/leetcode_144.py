class Solution:
    
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        l = []
        if root is not None:
            l.append(root.val)
        else:
            return None
        def preorder(self,root):
            if root is not None:
                l.append(root.val)
            else:
                return []

            left = preorder(root.left)
            right = preorder(root.right)

            return l
        return preorder(root)

        

        
'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6

'''