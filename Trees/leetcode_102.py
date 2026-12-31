'''from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        results = []
        queue = deque()
        results.append(root.val)
        def checker(left,right):
            if left is None and right is None:
                return []
            elif left is None:
                results.append(right.val)
                queue.append(right)
            elif right is None:
                results.append(left.val)
                queue.append(left)
            else:
                s = []
                s.append(left.val)
                s.append(right.val)
                results.append(s)
                queue.append(left)
                queue.append(right)
            if len(queue) > 0:
                s = queue.popleft()
                checker(s.left,s.right)
            return results

        return checker(root.left,root.right)'''

'''
      1
     / \
    2   3
   / \   \
  4   5    7

   
   
   
   
   '''

from collections import deque

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []

        results = []
        queue = deque([root])

        def checker():
            if len(queue) == 0:
                return

            s = []
            level_size = len(queue)

            for i in range(level_size):
                node = queue.popleft()
                s.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            results.append(s)
            checker()

        checker()
        return results