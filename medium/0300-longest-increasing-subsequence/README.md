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
**Runtime:** 3 ms (beats 90.77%)  
**Memory:** 19.8 MB (beats 9.55%)  
**Submitted:** 2027-01-02T04:52:16.864Z  

```py
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        arr=[]
        for i in nums:
            idx= bisect_left(arr,i)
            if idx==len(arr):
                arr.append(i)
            else:
                arr[idx]=i
        return len(arr)
```

---

[View on LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/)