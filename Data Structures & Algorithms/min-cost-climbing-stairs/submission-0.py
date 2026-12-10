class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}

        def Fn(step: int) -> int:
            best = float("inf")
            if step >= len(cost):
                return 0
            if step in memo:
                return memo[step]

            best = min(best, Fn(step + 1), Fn(step + 2)) + cost[step]
            memo[step] = best
            return memo[step]

        return min(Fn(0), Fn(1))
