class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Strat:
        # Maintain an m*n grid for traversed nodes where items can either be 1 or 0 for visited and not visited respectively
        # Maintain an island counter, increment it the first time we hit a 1 on grid that we haven't visited
        # Use bfs to add continuous island spots to the visited grid

        visited_spots = [[0]*len(grid[0]) for _ in range(len(grid))]

        # Do bfs to visit all immediate 1's on grid and update visited_spots
        # starting_point is a list of two indices [i,j] where i = row and j = column
        def bfs(starting_point: List[int],) -> None:
            if grid[starting_point[0]][starting_point[1]] == "1":
                # Need to ensure that to_visit is always pointing to a "1" on grid
                to_visit = [starting_point]
                while len(to_visit) > 0:
                    i,j = to_visit.pop()
                    visited_spots[i][j] = 1
                    # Check top, bottom, left, and right of current node, make sure they are "1" on grid, then append them to to_visit
                    up, down, left, right = i-1, i+1, j-1, j+1
                    # Checking top:
                    if up >= 0:
                        if grid[up][j] == "1" and visited_spots[up][j]==0:
                            to_visit.append([up,j])
                    if down < len(grid):
                        if grid[down][j] == "1" and visited_spots[down][j]==0:
                            to_visit.append([down,j])
                    if left >= 0:
                        if grid[i][left] == "1" and visited_spots[i][left]==0:
                            to_visit.append([i,left])
                    if right < len(grid[0]):
                        if grid[i][right] == "1" and visited_spots[i][right]==0:
                            to_visit.append([i,right])

        unique_islands = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and visited_spots[row][col] == 0:
                    unique_islands += 1
                    bfs([row,col])
        return unique_islands
