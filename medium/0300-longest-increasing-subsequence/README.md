# Longest Increasing Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, return *the length of the longest **strictly increasing ******subsequence***.

 

Original
Python3
**Example 1:**

```
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.

```

**Example 2:**

```
Input: nums = [0,1,0,3,2,3]
Output: 4

```

**Example 3:**

```
Input: nums = [7,7,7,7,7,7,7]
Output: 1

```

 

**Constraints:**

- 1 <= nums.length <= 2500
- -104 <= nums[i] <= 104

 

**Follow up:** Can you come up with an algorithm that runs in `O(n log(n))` time complexity?

## Solution

**Language:** Python  
**Runtime:** 1338 ms (beats 17.52%)  
**Memory:** 19.6 MB (beats 11.60%)  
**Submitted:** 2027-01-02T04:45:53.564Z  

```py
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        if not nums:
            return 0
        n=len(nums)
        dp=[1]*n
        for i in range(1,n):
            for j in range(i):
                if nums[i]>nums[j]:
                    dp[i]=max(dp[i],dp[j]+1)
        return max(dp)
```

---

[View on LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/)