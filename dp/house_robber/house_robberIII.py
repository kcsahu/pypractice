# The thief has found himself a new place for his thievery again. There is only one entrance to this area, called root.
# Besides the root, each house has one and only one parent house. After a tour, the smart thief realized that all houses
# in this place form a binary tree. It will automatically contact the police if two directly-linked houses were broken
# into on the same night.
# <p>
# Given the root of the binary tree, return the maximum amount of money the thief can rob without alerting the police.
# <p>
# Input: root = [3,2,3,null,3,null,1]
# Output: 7
# Explanation: Maximum amount of money the thief can rob = 3 + 3 + 1 = 7.
from bt.tree_node import TreeNode


# Time: O(n), Space: O(h) for the recursion stack
def rob(root: TreeNode) -> int:
    # returns (best if this node is robbed, best if this node is skipped)
    def dfs(node: TreeNode) -> tuple[int, int]:
        if not node:
            return 0, 0
        left_robbed, left_skipped = dfs(node.left)
        right_robbed, right_skipped = dfs(node.right)

        robbed = node.val + left_skipped + right_skipped
        skipped = max(left_robbed, left_skipped) + max(right_robbed, right_skipped)
        return robbed, skipped

    return max(dfs(root))


if __name__ == "__main__":
    def node(val: int, left: TreeNode = None, right: TreeNode = None) -> TreeNode:
        n = TreeNode(val)
        n.left, n.right = left, right
        return n

    # [3,2,3,null,3,null,1]
    res = rob(node(3, node(2, None, node(3)), node(3, None, node(1))))
    print("House Robber-III result: ", res)
    assert res == 7

    # [3,4,5,1,3,null,1]
    res = rob(node(3, node(4, node(1), node(3)), node(5, None, node(1))))
    print("House Robber-III result: ", res)
    assert res == 9

    # two skipped levels in a row: 4 -> 1 -> 2 -> 3
    res = rob(node(4, node(1, node(2, node(3)))))
    print("House Robber-III result: ", res)
    assert res == 7

    assert rob(None) == 0
