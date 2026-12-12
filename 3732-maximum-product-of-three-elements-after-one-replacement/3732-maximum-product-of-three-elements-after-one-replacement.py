class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()

        return max(
            10**5 * nums[-1] * nums[-2],
            10**5 * nums[0] * nums[1],
            -(10**5) * nums[0] * nums[-1],
            -(10**5) * nums[0] * nums[1],
            -(10**5) * nums[-1] * nums[-2]
        )
