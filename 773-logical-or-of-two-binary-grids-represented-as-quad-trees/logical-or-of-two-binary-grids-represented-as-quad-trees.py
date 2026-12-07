
class Solution:
    def intersect(self, quadTree1: 'Node', quadTree2: 'Node') -> 'Node':

        # If first tree is a leaf with value 1
        if quadTree1.isLeaf and quadTree1.val:
            return quadTree1

        # If second tree is a leaf with value 1
        if quadTree2.isLeaf and quadTree2.val:
            return quadTree2

        # If first tree is a leaf with value 0
        if quadTree1.isLeaf:
            return quadTree2

        # If second tree is a leaf with value 0
        if quadTree2.isLeaf:
            return quadTree1

        # Recursively combine all four children
        topLeft = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        topRight = self.intersect(quadTree1.topRight, quadTree2.topRight)
        bottomLeft = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        bottomRight = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)

        # If all four children are leaves with the same value,
        # combine them into one leaf node
        if (topLeft.isLeaf and topRight.isLeaf and
            bottomLeft.isLeaf and bottomRight.isLeaf and
            topLeft.val == topRight.val == bottomLeft.val == bottomRight.val):

            return Node(topLeft.val, True, None, None, None, None)

        return Node(
            False,
            False,
            topLeft,
            topRight,
            bottomLeft,
            bottomRight
        )
