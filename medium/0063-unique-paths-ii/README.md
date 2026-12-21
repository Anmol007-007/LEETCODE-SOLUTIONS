# Unique Paths II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an `m x n` integer array `grid`. There is a robot initially located at the **top-left corner** (i.e., `grid[0][0]`). The robot tries to move to the **bottom-right corner** (i.e., `grid[m - 1][n - 1]`). The robot can only move either down or right at any point in time.

An obstacle and space are marked as `1` or `0` respectively in `grid`. A path that the robot takes cannot include **any** square that is an obstacle.

Return *the number of possible unique paths that the robot can take to reach the bottom-right corner*.

The testcases are generated so that the answer will be less than or equal to `2 * 109`.

 

Original
Python3
**Example 1:**

```
Input: obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
Output: 2
Explanation: There is one obstacle in the middle of the 3x3 grid above.
There are two ways to reach the bottom-right corner:
1. Right -> Right -> Down -> Down
2. Down -> Down -> Right -> Right

```

**Example 2:**

```
Input: obstacleGrid = [[0,1],[0,0]]
Output: 1

```

 

**Constraints:**

- m == obstacleGrid.length
- n == obstacleGrid[i].length
- 1 <= m, n <= 100
- obstacleGrid[i][j] is 0 or 1.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 40.39%)  
**Memory:** 19.6 MB (beats 6.81%)  
**Submitted:** 2026-12-21T04:57:19.994Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/unique-paths-ii/)