# You are a professional robber planning to rob houses along a street. Each house has a certain amount of money
# stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the
# last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the
# police if two adjacent houses were broken into on the same night.
# <p>
# Given an integer array nums representing the amount of money of each house, return the maximum amount of money
# you can rob tonight without alerting the police.
# <p>
# Input: nums = [1,2,3,1]
# Output: 4
# Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
# Total amount you can rob = 1 + 3 = 4.


def rob(nums: list) -> int:
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    def rob_line(start: int, end: int) -> int:
        prev, best = 0, 0
        for i in range(start, end):
            prev, best = best, max(best, prev + nums[i])
        return best

    return max(rob_line(0, len(nums) - 1), rob_line(1, len(nums)))


if __name__ == "__main__":
    res = rob([10, 9, 3, 1, 7])
    print(res)
    assert res == 16
