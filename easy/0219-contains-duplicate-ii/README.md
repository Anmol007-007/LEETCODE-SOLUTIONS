# Contains Duplicate II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums` and an integer `k`, return `true` *if there are two **distinct indices** *`i`* and *`j`* in the array such that *`nums[i] == nums[j]`* and *`abs(i - j) <= k`.

 

Original
Python3
**Example 1:**

```
Input: nums = [1,2,3,1], k = 3
Output: true

```

**Example 2:**

```
Input: nums = [1,0,1,1], k = 1
Output: true

```

**Example 3:**

```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false

```

 

**Constraints:**

- 1 <= nums.length <= 105
- -109 <= nums[i] <= 109
- 0 <= k <= 105

## Solution

**Language:** Python  
**Runtime:** 54 ms (beats 63.33%)  
**Memory:** 39.3 MB (beats 25.38%)  
**Submitted:** 2026-12-11T04:09:24.843Z  

```py
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        arr={}
        for i in range(len(nums)):
            if nums[i] in arr and abs(i-arr[nums[i]])<=k:
                return True
            arr[nums[i]]=i
        return False
```

---

[View on LeetCode](https://leetcode.com/problems/contains-duplicate-ii/)