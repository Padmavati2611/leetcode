from collections import Counter

class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:

        values = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)

        count = Counter(values)
        max_freq = max(count.values())

        result = []

        for num, freq in count.items():
            if freq == max_freq:
                result.append(num)

        return result