# Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a `triangle` array, return *the minimum path sum from top to bottom*.

For each step, you may move to an adjacent number of the row below. More formally, if you are on index `i` on the current row, you may move to either index `i` or index `i + 1` on the next row.

 

Original
Python3
**Example 1:**

```
Input: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
Output: 11
Explanation: The triangle looks like:
   2
  3 4
 6 5 7
4 1 8 3
The minimum path sum from top to bottom is 2 + 3 + 5 + 1 = 11 (underlined above).

```

**Example 2:**

```
Input: triangle = [[-10]]
Output: -10

```

 

**Constraints:**

- 1 <= triangle.length <= 200
- triangle[0].length == 1
- triangle[i].length == triangle[i - 1].length + 1
- -104 <= triangle[i][j] <= 104

 

**Follow up:** Could you do this using only `O(n)` extra space, where `n` is the total number of rows in the triangle?

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 76.50%)  
**Memory:** 19.7 MB (beats 96.14%)  
**Submitted:** 2026-12-19T05:59:43.686Z  

```py
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        for i in range(1,n):
            triangle[i][0]+=triangle[i-1][0]
            triangle[i][i]+=triangle[i-1][i-1]
            for j in range(1,i):
                triangle[i][j]+=min(triangle[i-1][j],triangle[i-1][j-1])
        return min(triangle[-1])
```

---

[View on LeetCode](https://leetcode.com/problems/triangle/)