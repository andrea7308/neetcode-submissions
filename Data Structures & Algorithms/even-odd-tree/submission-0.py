# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        dq = deque()
        dq.append(root)
        level = 0
        size = len(dq)
        prev = None

        while dq:
            curr = dq.popleft()

            if curr.left:
                dq.append(curr.left)
            
            if curr.right:
                dq.append(curr.right)

            if level % 2 == 0:
                if curr.val % 2 == 0:
                    return False
                if prev and prev.val >= curr.val:
                    return False
            else:
                if curr.val % 2 != 0:
                    return False
                if prev and prev.val <= curr.val:
                    return False

            size -= 1
            if size != 0:
                prev = curr
            else:
                level += 1
                prev = None
                size = len(dq)

        return True
            