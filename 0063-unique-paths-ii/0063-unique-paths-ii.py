class Solution:
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:
        memo={}
        if grid[-1][-1]==1 or grid[0][0]==1:
            return 0
        
        def path(a,b):
            if (a,b) in memo:
                return memo[(a,b)]
            if a >= len(grid) or b >= len(grid[0]): return 0
            if a == len(grid) - 1 and b == len(grid[0])-1: return 1

            ways=0
            if a+1<len(grid) and grid[a+1][b]==0:
                ways+=path(a+1,b)
            if b+1<len(grid[0]) and grid[a][b+1]==0:
                ways+=path(a,b+1)
            memo[(a,b)]=ways
            return ways
        return path(0,0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna