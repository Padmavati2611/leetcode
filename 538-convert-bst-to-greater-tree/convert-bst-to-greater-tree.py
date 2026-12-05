
class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        total = 0

        def reverse_inorder(node):
            nonlocal total

            if node is None:
                return

            # Visit right subtree first
            reverse_inorder(node.right)

            # Update current node
            total += node.val
            node.val = total

            # Visit left subtree
            reverse_inorder(node.left)

        reverse_inorder(root)

        return root
