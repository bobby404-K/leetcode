class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        suffix_cost = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            suffix_cost[i] = suffix_cost[i + 1] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for r in range(1, n + 1):
            for p in range(r):
                extra = 0 if p == 0 else k * suffix_cost[p]

                current = (
                    dp[p]
                    + prefix_nums[r] * (prefix_cost[r] - prefix_cost[p])
                    + extra
                )

                dp[r] = min(dp[r], current)

        return dp[n] + k * prefix_cost[n]
