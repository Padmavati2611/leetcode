
class Solution:
    def maxDepth(self, root: 'Node') -> int:

        # If tree is empty
        if root is None:
            return 0

        # Find maximum depth among all children
        max_child_depth = 0

        for child in root.children:
            max_child_depth = max(max_child_depth, self.maxDepth(child))

        # Add 1 for the current root node
        return 1 + max_child_depth
