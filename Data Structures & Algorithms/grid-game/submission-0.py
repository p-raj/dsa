class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        # strt: upper-left cell
        # fnsh: lower-right cell
        # move: Right or Down
        # The first robot removes all points from every cell on its path
        # R1: minimmize the rewards for R2
        # R2: maximize the remaining reward
        rows = len(grid)
        cols = len(grid[0])
        memo = {}
        path = {}

        def Fn(i: int, j: int) -> int:
            if i >= rows:
                return 0
            if j >= cols:
                return 0
            key = (i, j)
            if key in memo:
                return memo[key]
            right = Fn(i, j+1)
            down = Fn(i+1, j)
            if right > down:
                path[key] = (i, j+1)
            else:
                path[key] = (i+1, j)
            memo[key] = max(right, down) + grid[i][j]
            return memo[key]

        Fn(0, 0)
        def update_grid(i: int, j: int):
            key = (i,j)
            if key not in path:
                return
            if i > rows or j > cols:
                return
            grid[i][j] = 0
            ni, nj = path[key]
            update_grid(ni, nj)
        update_grid(0,0)
        # from pprint import pp
        # pp(grid)
        memo = {}
        return Fn(0, 0)
        