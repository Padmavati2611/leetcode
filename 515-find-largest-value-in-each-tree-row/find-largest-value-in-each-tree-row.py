
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        queue = [root]
        result = []

        while queue:
            level_max = float('-inf')
            size = len(queue)

            for _ in range(size):
                node = queue.pop(0)

                level_max = max(level_max, node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level_max)

        return result
