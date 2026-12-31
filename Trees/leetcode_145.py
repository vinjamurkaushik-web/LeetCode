class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        l = []
        def postorder(root):
            if root is None:
                return None
            
                 
                
            left = postorder(root.left)
            
            right = postorder(root.right)
            l.append(root.val)
        return postorder(root)

           

'''
        10
       /  \
      7     8
     / \   / \
    3  5  2   6
     \
      6
       \
        7
       /
      5
'''