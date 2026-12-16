# Summary Ranges

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a **sorted unique** integer array `nums`.

A **range** `[a,b]` is the set of all integers from `a` to `b` (inclusive).

Return *the **smallest sorted** list of ranges that **cover all the numbers in the array exactly***. That is, each element of `nums` is covered by exactly one of the ranges, and there is no integer `x` such that `x` is in one of the ranges but not in `nums`.

Each range `[a,b]` in the list should be output as:

- "a->b" if a != b
- "a" if a == b

 

Original
Python3
**Example 1:**

```
Input: nums = [0,1,2,4,5,7]
Output: ["0->2","4->5","7"]
Explanation: The ranges are:
[0,2] --> "0->2"
[4,5] --> "4->5"
[7,7] --> "7"

```

**Example 2:**

```
Input: nums = [0,2,3,4,6,8,9]
Output: ["0","2->4","6","8->9"]
Explanation: The ranges are:
[0,0] --> "0"
[2,4] --> "2->4"
[6,6] --> "6"
[8,9] --> "8->9"

```

 

**Constraints:**

- 0 <= nums.length <= 20
- -231 <= nums[i] <= 231 - 1
- All the values of nums are unique.
- nums is sorted in ascending order.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19 MB (beats 84.20%)  
**Submitted:** 2026-12-16T05:12:39.643Z  

```py
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ans=[]
        if not nums:
            return []
        st=nums[0]
        for i in range(1,len(nums)+1):
            if i==len(nums) or nums[i] !=nums[i-1]+1:
                if st==nums[i-1]:
                    ans.append(str(st))
                else:
                    ans.append(f"{st}->{nums[i-1]}")
                if i<len(nums):
                    st=nums[i]
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/summary-ranges/)