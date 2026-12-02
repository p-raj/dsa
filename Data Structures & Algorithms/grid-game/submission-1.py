class Solution:
    def gridGame(self, grid: list[list[int]]) -> int:
        top_sum = sum(grid[0])
        bottom_sum = 0
        answer = float("inf")

        for d1 in range(len(grid[0])):
            # R1 clears the current top cell.
            top_sum -= grid[0][d1]

            # R2 chooses the more valuable surviving region.
            answer = min(answer, max(top_sum, bottom_sum))

            # This bottom cell becomes available if R1
            # moves down at a later column.
            bottom_sum += grid[1][d1]

        return answer