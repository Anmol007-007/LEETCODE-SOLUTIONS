# Max Points on a Line

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an array of `points` where `points[i] = [xi, yi]` represents a point on the **X-Y** plane, return *the maximum number of points that lie on the same straight line*.

 

Original
Python3
**Example 1:**

```
Input: points = [[1,1],[2,2],[3,3]]
Output: 3

```

**Example 2:**

```
Input: points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
Output: 4

```

 

**Constraints:**

- 1 <= points.length <= 300
- points[i].length == 2
- -104 <= xi, yi <= 104
- All the points are unique.

## Solution

**Language:** Python  
**Runtime:** 24 ms (beats 70.77%)  
**Memory:** 19.2 MB (beats 57.12%)  
**Submitted:** 2026-12-29T05:52:19.445Z  

```py
class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        if len(points)<=2:
            return len(points)
        ans=1
        def find_slope(p1,p2):
            x1,y1=p1
            x2,y2=p2
            if x1-x2==0:
                return inf
            return (y1-y2)/(x1-x2)

        for i,p1 in enumerate(points):
            slopes=defaultdict(int)
            for j,p2 in enumerate(points[i+1:]):
                slope=find_slope(p1,p2)
                slopes[slope]+=1
                ans=max(ans,slopes[slope])
        return ans+1
        
```

---

[View on LeetCode](https://leetcode.com/problems/max-points-on-a-line/)