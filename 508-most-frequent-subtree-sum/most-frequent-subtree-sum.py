from collections import Counter


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        freq = Counter()

        def subtree_sum(node: TreeNode | None) -> int:
            if not node:
                return 0
            total = node.val + subtree_sum(node.left) + subtree_sum(node.right)
            freq[total] += 1
            return total

        subtree_sum(root)
        max_freq = max(freq.values())
        return [s for s, count in freq.items() if count == max_freq]