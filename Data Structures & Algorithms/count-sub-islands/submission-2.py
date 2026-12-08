DBG = False
from pprint import pp
class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        # connected components

        rows = len(grid1)
        cols = len(grid1[0])

        cc = []
        visited = set()

        def dfs(start, cc: list):
            stack = [start]
            while stack:
                node = stack.pop()
                if node in visited:
                    continue
                cc.append(node)
                visited.add(node)
                # look right
                if node[0] < rows - 1:
                    nxt = (node[0]+1, node[1])
                    if nxt not in visited and grid2[nxt[0]][nxt[1]]:
                        stack.append(nxt)
                # look left
                if node[0] > 0:
                    nxt = (node[0]-1, node[1])
                    if nxt not in visited and grid2[nxt[0]][nxt[1]]:
                        stack.append(nxt)
                # look down
                if node[1] < cols - 1:
                    nxt = (node[0], node[1]+1)
                    if nxt not in visited and grid2[nxt[0]][nxt[1]]:
                        stack.append(nxt)
                # look up
                if node[1] > 0:
                    nxt = (node[0], node[1]-1)
                    if nxt not in visited and grid2[nxt[0]][nxt[1]]:
                        stack.append(nxt)

        for row in range(rows):
            for col in range(cols):
                start = (row, col)
                if start in visited:
                    continue
                if grid2[row][col]:
                    _cc = []
                    dfs(start, _cc)
                    cc.append(_cc)
        DBG and pp(grid1)
        DBG and pp(grid2)
        DBG and pp(cc)
        count = 0
        for comp in cc:
            no_water = True
            for pt in comp:
                if grid1[pt[0]][pt[1]] == 0:
                    no_water = False
                    break
            if no_water:
                count += 1
        return count
