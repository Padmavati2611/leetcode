
class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:

        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root

        queue = [root]
        current_depth = 1

        while queue:
            if current_depth == depth - 1:
                for node in queue:
                    old_left = node.left
                    old_right = node.right

                    node.left = TreeNode(val)
                    node.right = TreeNode(val)

                    node.left.left = old_left
                    node.right.right = old_right

                break

            next_queue = []

            for node in queue:
                if node.left:
                    next_queue.append(node.left)

                if node.right:
                    next_queue.append(node.right)

            queue = next_queue
            current_depth += 1

        return root
