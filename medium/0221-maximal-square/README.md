# Maximal Square

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an `m x n` binary `matrix` filled with `0`'s and `1`'s, *find the largest square containing only* `1`'s *and return its area*.

 

Original
Python3
**Example 1:**

```
Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
Output: 4

```

**Example 2:**

```
Input: matrix = [["0","1"],["1","0"]]
Output: 1

```

**Example 3:**

```
Input: matrix = [["0"]]
Output: 0

```

 

**Constraints:**

- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 300
- matrix[i][j] is '0' or '1'.

## Solution

**Language:** Python  
**Runtime:** 69 ms (beats 83.04%)  
**Memory:** 33 MB (beats 74.76%)  
**Submitted:** 2026-12-27T04:24:14.549Z  

```py
class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        m,n=len(matrix),len(matrix[0])
        dp=[0]*(n+1)
        ans=0
        for i in range(m):
            prev=0
            for j in range(n):
                temp=dp[j+1]
                if matrix[i][j]=='1':
                    dp[j+1]=min(dp[j],dp[j+1],prev)+1
                    ans=max(ans,dp[j+1])
                else:
                    dp[j+1]=0
                prev=temp
        return ans*ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
```

---

[View on LeetCode](https://leetcode.com/problems/maximal-square/)