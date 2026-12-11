class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count, ans = 0, None
        def in_order(node):
            nonlocal count, ans
            if not node or ans is not None:
                return
            in_order(node.left)
            count += 1
            if count == k:
                ans = node.val
                return
            in_order(node.right)
        in_order(root)
        return ans