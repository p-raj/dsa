from copy import deepcopy

DBG = True
from pprint import pp


class Solution:
    def gridGame(self, grid: list[list[int]]) -> int:
        # bruteforce
        cr1 = 0  # col: r1 moves down
        cr2 = 0  # col: r2 moves down
        cols = len(grid[0])
        # simulate all the places where r1 can move down
        # in that loop simulate all the places where r2 can move down
        # min_ = float("inf")
        # for d1 in range(cols):
        #     simulation = deepcopy(grid)
        #     # this simulates that d1 has moved down
        #     simulation[0][: d1 + 1] = [0] * (d1 + 1)
        #     simulation[1][d1:] = [0] * (cols - d1)
        #     DBG and pp(simulation)
        #     # now its d2 turn
        #     max_ = float("-inf")
        #     for d2 in range(cols):
        #         max_ = max(max_, sum(simulation[1][d2:]) + sum(simulation[0][: d2 + 1]))
        #     min_ = min(min_, max_)
        # return min_

        # Approach 2: bruteforce
        min_ = float("inf")

        # prefix_1 = []
        # sm_ = 0
        # for cnum in grid[0]:
        #     sm_ += cnum
        #     prefix_1.append(sm_)

        # sm_ = 0
        # prefix_2 = []
        # for cnum in grid[1]:
        #     sm_ += cnum
        #     prefix_2.append(sm_)
        top_sum = sum(grid[0])
        bottom_sum = 0
        max_ = float("-inf")
        for d1 in range(cols):
            # wherever d1 moves down
            # all column after d1 in the row above
            # all column before d1 in the row below
            # only those have values, rest are zeroed
            # now its d2 turn
            # max_ = float("-inf")
            # for d2 in range(cols):
            #     sm_ = 0
            #     if d2 < d1:
            #         # Which bottom-row cells can R2 collect?
            #         sm_ = sum(grid[1][d2:d1])
            #     elif d2 > d1:
            #         # Which top-row cells can R2 collect?
            #         sm_ = sum(grid[0][d1+1:d2+1])
            #     else:
            #         # Both robots follow the same path.
            #         sm_ = 0
            #     max_ = max(max_, sm_)
            # max_ = max(
            #     sum(grid[0][d1 + 1 :]),
            #     sum(grid[1][:d1]),
            # )
            # max_ = max(
            #     prefix_1[-1]-prefix_1[d1],
            #     prefix_2[d1 - 1] if d1 > 0 else 0
            # )
            top_sum -= grid[0][d1]
            bottom_sum += grid[1][d1-1] if d1 > 0 else 0
            max_ = max(
                top_sum,
                bottom_sum
            )
            min_ = min(min_, max_)
        return min_


# grid = [[2, 5, 4], [1, 5, 1]]
# Solution().gridGame(grid)
