# Longest Consecutive Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an unsorted array of integers `nums`, return *the length of the longest consecutive elements sequence.*

You must write an algorithm that runs in `O(n)` time.

 

Original
Python3
**Example 1:**

```
Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

```

**Example 2:**

```
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9

```

**Example 3:**

```
Input: nums = [1,0,1,2]
Output: 3

```

 

**Constraints:**

- 0 <= nums.length <= 105
- -109 <= nums[i] <= 109

## Solution

**Language:** Python  
**Runtime:** 46 ms (beats 86.53%)  
**Memory:** 36.5 MB (beats 53.68%)  
**Submitted:** 2026-12-09T04:53:00.492Z  

```py
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        maxi=0
        s=set(nums)
        for i in s:
            if i-1 not in s:
                l=1
                while i+l in s:
                    l+=1
                maxi=max(maxi,l)
        return maxi
```

---

[View on LeetCode](https://leetcode.com/problems/longest-consecutive-sequence/)