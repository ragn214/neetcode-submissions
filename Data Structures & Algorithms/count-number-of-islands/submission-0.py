# import numpy as np

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0
        
        def bfs(r,c):
            q = collections.deque()
            visit.add((r,c))
            q.append((r,c))

            while q:
                row, col = q.popleft()
                directions = [[1,0], [-1,0], [0,1], [0,-1]]

                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if ((r) in range(rows) and
                        (c) in range(cols) and
                        grid[r][c] == "1" and
                        (r, c) not in visit):
                        q.append((r, c))
                        visit.add((r, c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visit:
                    bfs(r,c)
                    islands += 1

        return islands



########################

        # islands = [[0 for _ in range(np.size(grid,1))] for _ in range(np.size(grid,0))]
        # print(islands)
        # for i, row in enumerate(grid):
        #     for j, land in enumerate(row):
        #         north
        #         east
        #         south
        #         west
        # return 0


        ##########################
    #     islands = 0
    #     print(len(grid))
    #     print(len(grid[0]))
    #     for i, row in enumerate(grid):
    #         for j, land in enumerate(row):
    #             if land == 1:
    #                 grid = self.DFS(grid, i, j)
    #                 islands += 1

    #     return islands

    # # depth first search of all land in the grid connected to initial land at row_index and col_index
    # # sets the land to 0 once it has been fully explored
    # def DFS(self, grid: List[List[str]], row_index: int, col_index: int):
    #     location = [row_index,col_index]
        
    #     while 
    #     # go north if possible
    #     if row_index > 0:
    #         if 
    #     # go east if possible
    #     elif col_index < len(grid[0])-1:
    #         ...
    #     # go south if possible
    #     elif row_index < len(grid)-1:
    #         ...
    #     # go west if possible
    #     elif col_index > 0:
    #         ...
    #     # else go back one, to continue the dfs
    #     else:
    #         # set land to 0
    #         grid[row_index][col_index] = 0
    #         # go back one

    #         return grid




